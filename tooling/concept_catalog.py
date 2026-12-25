"""Canonical concept registry and derived browsing and review views."""
import json
import re
from collections import defaultdict
from pathlib import Path

if __package__:
    from .audit_relationships import specialization_cycles
    from .concept_corollaries import load_corollaries
    from .catalog_coverage import coverage_groups
else:
    from audit_relationships import specialization_cycles
    from concept_corollaries import load_corollaries
    from catalog_coverage import coverage_groups

KINDS = {"likely-duplicate", "compressed-expression", "near-equivalent", "process-and-state",
         "specialization", "process-and-result", "failure-mode", "contrast", "distinction",
         "corollary", "related", "distinct-uses"}

def load_concepts(root):
    data = json.loads((root / "concepts/registry.json").read_text(encoding="utf-8"))
    reviews = json.loads((root / "concepts/reviews.json").read_text(encoding="utf-8"))
    if data["schema_version"] != 1 or reviews["schema_version"] != 1:
        raise ValueError("Unsupported concept schema")
    concepts = data["concepts"]
    ids = {c["id"] for c in concepts}
    if len(ids) != len(concepts):
        raise ValueError("Duplicate concept ID")
    for c in concepts:
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", c["id"]) or not c["term"]:
            raise ValueError("Invalid concept identity")
        if c["materialization"] != "registry-only" or not isinstance(c["domains"], list):
            raise ValueError("Invalid concept state")
        if c.get("gloss") and (c.get("definition_status") != "provisional" or not c.get("scope_note")):
            raise ValueError("Incomplete concept definition")
        for edge in c["relations"] + c.get("local_relations", []):
            if not edge["type"] or edge["target"] not in ids or edge["target"] == c["id"]:
                raise ValueError("Invalid concept relation")
        for edge in c.get("local_relations", []):
            if not edge.get("reason"):
                raise ValueError("Local relation needs a rationale")
    for r in reviews["decisions"]:
        if r["a"] not in ids or r["b"] not in ids or r["a"] == r["b"] or r["kind"] not in KINDS:
            raise ValueError("Invalid concept review")
    return concepts, reviews["decisions"]

def tokens(term):
    stop = {"the", "of", "a", "an", "and", "to", "as", "for", "in", "on", "with", "by", "from"}
    words = re.findall(r"[a-z0-9]+", term.lower())
    def stem(w):
        if len(w) > 7:
            return re.sub(r"(ization|isation|ations|ation|ments|ment|ities|ity|ing|ness|isms|ism|ers|ed|s)$", "", w)
        return re.sub(r"s$", "", w) if len(w) > 4 else w
    return {stem(w) for w in words if w not in stop}

def hygiene_candidates(concepts, decisions):
    reviewed = {tuple(sorted((r["a"], r["b"]))) for r in decisions}
    candidates = {}
    structural = {"overlaps-with", "confused-with", "alias-of", "refines", "refined-by",
                  "specializes", "generalizes", "supersedes", "compressed-by", "compressed-form-of"}
    for c in concepts:
        for edge in c["relations"]:
            pair = tuple(sorted((c["id"], edge["target"])))
            if pair not in reviewed and edge["type"] in structural:
                candidates.setdefault(pair, set()).add("Source relation " + edge["type"])
    terms = [(c["id"], tokens(c["term"])) for c in concepts]
    for i, (a, left) in enumerate(terms):
        for b, right in terms[i+1:]:
            shared = len(left & right)
            if not shared:
                continue
            score = shared / len(left | right)
            close = shared == min(len(left), len(right)) and max(len(left), len(right)) <= min(len(left), len(right)) + 1
            pair = tuple(sorted((a, b)))
            if pair not in reviewed and (close or (score >= 0.6 and shared >= 2)):
                candidates.setdefault(pair, set()).add("Similar wording")
    return sorted(((a, b, sorted(reasons)) for (a, b), reasons in candidates.items()),
                  key=lambda x: (not any(r.startswith("Source") for r in x[2]), x[0], x[1]))

def render_concepts(root, out, write, layout, esc):
    concepts, decisions = load_concepts(root)
    by_id = {c["id"]: c for c in concepts}
    coverage = coverage_groups(concepts)
    corollaries = load_corollaries(root, set(by_id))
    corollary_links = defaultdict(list)
    for item in corollaries:
        for cid in item["concepts"]:
            corollary_links[cid].append(item)
    incoming = defaultdict(list)
    review_links = defaultdict(list)
    domains = defaultdict(list)
    for c in concepts:
        for edge in c["relations"]:
            incoming[edge["target"]].append((c["id"], edge["type"], "source"))
        for edge in c.get("local_relations", []):
            incoming[edge["target"]].append((c["id"], edge["type"], "local review"))
        for domain in c["domains"]:
            domains[domain].append(c["id"])
    for r in decisions:
        review_links[r["a"]].append(r)
        review_links[r["b"]].append(r)
    def link(cid, prefix):
        return f'<a href="{prefix}concepts/{esc(cid)}/index.html">{esc(by_id[cid]["term"])}</a>'
    def card(c, prefix):
        search = esc(" ".join([c["id"], c["term"], c.get("gloss", ""), *c["domains"]]))
        gloss = f'<p>{esc(c["gloss"])}</p>' if c.get("gloss") else ""
        return f'<article class="entry" data-search="{search}"><h2>{link(c["id"], prefix)}</h2>{gloss}<p class="muted">{esc(c["id"])}</p></article>'
    search = '<label class="search">Filter concepts<input id="filter" type="search" autocomplete="off" placeholder="Search…"></label><p id="result-count" aria-live="polite"></p>'
    intro = f'<h1>Concepts</h1><p>{len(concepts)} registered concepts. Browse their relationships and review possible overlaps.</p><p><a href="domains/index.html">Browse domains</a> · <a href="hygiene/index.html">Concept review</a> · <a href="corollaries/index.html">Conditional corollaries</a> · <a href="coverage/index.html">Development coverage</a></p>'
    write(out, "concepts/index.html", layout("Concepts", intro + search + "".join(card(c, "../") for c in sorted(concepts, key=lambda c: c["term"].casefold())), "../"))
    domain_html = '<h1>Concept domains</h1><p>Domains include normalized source labels and provisional local classifications.</p>'
    for domain, members in sorted(domains.items()):
        domain_html += f'<section><h2>{esc(domain)}</h2><ul>' + "".join(f'<li>{link(cid, "../../")}</li>' for cid in sorted(members, key=lambda x: by_id[x]["term"].casefold())) + '</ul></section>'
    write(out, "concepts/domains/index.html", layout("Concept domains", domain_html, "../../"))
    candidates = hygiene_candidates(concepts, decisions)
    cycles = specialization_cycles(concepts, decisions)
    cycle_members = {cid for cycle in cycles for cid in cycle["members"]}
    cycle_html = '<h2 id="specialization-cycles">Specialization cycles</h2><p>Cycles flag conflicting strict specialization claims. They do not establish equivalence.</p>'
    for cycle in cycles:
        cycle_html += '<article class="entry"><h3>' + ' · '.join(link(cid, "../../") for cid in cycle["members"]) + '</h3><ul>'
        for arc in cycle["arcs"]:
            origins = ", ".join(sorted({claim["origin"] for claim in arc["claims"]}))
            cycle_html += f'<li>{link(arc["narrower"], "../../")} specializes {link(arc["broader"], "../../")} <span class="muted">({esc(origins)})</span></li>'
        cycle_html += '</ul>'
        if cycle["review_pairs"]:
            cycle_html += '<p>Existing provisional reviews</p><ul>'
            for review in cycle["review_pairs"]:
                cycle_html += f'<li>{link(review["a"], "../../")} · {link(review["b"], "../../")} · {esc(review["kind"])}</li>'
            cycle_html += '</ul>'
        cycle_html += '</article>'
    if not cycles:
        cycle_html += '<p>No strict specialization cycles detected.</p>'
    reviewed_html = '<h2>Reviewed relationships</h2><p>These judgments remain provisional.</p>'
    for r in decisions:
        reviewed_html += f'<article class="entry"><h3>{link(r["a"], "../../")} · {link(r["b"], "../../")}</h3><p>{esc(r["kind"].replace("-", " "))} · {esc(r["reason"])}</p></article>'
    pending_html = '<h2>Awaiting review</h2><p>Suggestions come from source relationships or similar wording. Each needs a semantic review before a merge or new claim.</p>'
    for a, b, reasons in candidates:
        pending_html += f'<article class="entry" data-search="{esc(by_id[a]["term"] + " " + by_id[b]["term"])}"><h3>{link(a, "../../")} · {link(b, "../../")}</h3><p class="muted">{esc(", ".join(reasons))}</p></article>'
    write(out, "concepts/hygiene/index.html", layout("Concept review", f'<h1>Concept review</h1><p>{len(decisions)} provisional decisions and {len(candidates)} suggested pairs.</p>' + cycle_html + reviewed_html + pending_html, "../../"))
    coverage_html = '<h1>Development coverage</h1><p>Definitions are provisional. Label-only records need additional authorized context before their meanings can be assessed.</p>'
    labels = {"defined": "Provisional definitions", "context-available": "Public context available", "label-only": "Label only"}
    for group, members in coverage.items():
        coverage_html += f'<section><h2>{esc(labels[group])} · {len(members)}</h2><ul>'
        coverage_html += ''.join(f'<li>{link(cid, "../../")}</li>' for cid in members) + '</ul></section>'
    write(out, "concepts/coverage/index.html", layout("Development coverage", coverage_html, "../../"))
    cor_html = '<h1>Conditional corollaries</h1><p>Local arguments whose conclusions depend on the stated assumptions. They do not establish that the assumptions hold in practice.</p>'
    for item in corollaries:
        cor_html += f'<article class="entry" id="{esc(item["id"])}"><h2>{esc(item["conclusion"])}</h2><p>Concepts: ' + ' · '.join(link(cid, "../../") for cid in item["concepts"]) + '</p><h3>Assumptions</h3><ul>'
        cor_html += ''.join(f'<li>{esc(a)}</li>' for a in item["assumptions"])
        cor_html += f'</ul><p><strong>Derivation</strong> {esc(item["derivation"])}</p></article>'
    write(out, "concepts/corollaries/index.html", layout("Conditional corollaries", cor_html, "../../"))
    for c in concepts:
        cid = c["id"]
        out_edges = "".join(f'<li>{esc(e["type"])} → {link(e["target"], "../../")}</li>' for e in c["relations"])
        out_edges += "".join(f'<li>{esc(e["type"])} → {link(e["target"], "../../")} <span class="muted">Local review. {esc(e["reason"])}</span></li>' for e in c.get("local_relations", []))
        in_edges = "".join(f'<li>{link(a, "../../")} → {esc(t)} <span class="muted">({esc(basis)})</span></li>' for a, t, basis in incoming[cid])
        review_html = "".join(f'<li>{link(r["a"], "../../")} · {link(r["b"], "../../")} · {esc(r["kind"])}. {esc(r["reason"])}</li>' for r in review_links[cid])
        domain_text = ", ".join(esc(d) for d in c["domains"]) or "Unclassified"
        body = f'<div class="eyebrow"><a href="../index.html">Concepts</a></div><h1>{esc(c["term"])}</h1><p>Registered concept · {esc(cid)}</p><p>Domains: {domain_text}</p><p class="muted">Source materialization: {esc(c["source_materialization"])}. Source relations await independent review.</p>'
        if c.get("domain_basis") == "local-provisional":
            body += '<p class="muted">Domain placement is provisional.</p>'
        if c.get("gloss"):
            body += f'<h2>Definition</h2><p>{esc(c["gloss"])}</p><p><strong>Scope</strong> {esc(c["scope_note"])}</p>'
            if c.get("example"):
                body += f'<p><strong>Example</strong> {esc(c["example"])}</p>'
            body += '<p class="muted">Provisional local definition.</p>'
        if c.get("source_type"):
            body += f'<p>Source type: {esc(c["source_type"])}</p>'
        body += '<h2>Outgoing relations</h2>' + (f'<ul>{out_edges}</ul>' if out_edges else '<p>No recorded outgoing relations.</p>')
        body += '<h2>Incoming relations</h2>' + (f'<ul>{in_edges}</ul>' if in_edges else '<p>No recorded incoming relations.</p>')
        if corollary_links[cid]:
            body += '<h2>Conditional corollaries</h2><ul>' + ''.join(
                f'<li><a href="../corollaries/index.html#{esc(item["id"])}">{esc(item["conclusion"])}</a></li>'
                for item in corollary_links[cid]) + '</ul>'
        if cid in cycle_members:
            body += '<p><a href="../hygiene/index.html#specialization-cycles">This concept appears in a specialization cycle</a>.</p>'
        if review_html:
            body += f'<h2>Provisional review</h2><ul>{review_html}</ul>'
        write(out, f"concepts/{cid}/index.html", layout(c["term"], body, "../../"))
    graph = {"nodes": [{"id": c["id"], "term": c["term"], "domains": c["domains"], **({"gloss": c["gloss"]} if c.get("gloss") else {})} for c in concepts],
             "edges": [{"source": c["id"], "basis": "source", **e} for c in concepts for e in c["relations"]]
                      + [{"source": c["id"], "basis": "local-review", **e} for c in concepts for e in c.get("local_relations", [])],
             "provisional_reviews": decisions, "specialization_cycles": cycles, "conditional_corollaries": corollaries, "development_coverage": coverage}
    write(out, "concepts/graph.json", json.dumps(graph, ensure_ascii=False, indent=2) + "\n")
