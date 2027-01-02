#!/usr/bin/env python3
"""Build a self-contained public static site from explicitly catalogued works."""
import argparse
import hashlib
import html
import json
import re
import shutil
from pathlib import Path
from markdown_it import MarkdownIt
from concept_catalog import load_concepts, render_concepts
from work_assessments import load_assessments, assessment_panel

REPO = "https://github.com/sguzman/noetica"
STAGES = {"proposal", "outline", "working-draft", "under-review", "revised",
          "mature", "superseded", "withdrawn"}
MD = MarkdownIt("commonmark", {"html": False, "linkify": False}).enable("table")

def esc(value):
    return html.escape(str(value), quote=True)

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

def require(condition, message):
    if not condition:
        raise ValueError(message)

def inside(root, name):
    path = (root / name).resolve()
    require(path.is_relative_to(root.resolve()), f"Path escapes package: {name}")
    return path

def blob_sha(path):
    data = path.read_bytes()
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()

def check_editorial_text(path):
    # Normalize CRLF before checking for conversion artifacts.
    data = path.read_bytes().replace(b"\r\n", b"\n")
    require(bool(data.strip()) and data.strip().splitlines()[0].strip() not in {b"undefined", b"null"},
            f"Empty or placeholder editable body: {path}")
    bad = re.search(rb"[\x00-\x08\x0b-\x1f]", data)
    if bad:
        raise ValueError(f"Unexpected control byte {bad.group()[0]} at offset {bad.start()}: {path}")

def records(root):
    catalog = load(root / "articles/catalog.json")
    queue = load(root / "research/queue.json")
    require(catalog["schema_version"] == queue["schema_version"] == 1, "Unsupported schema")
    ids, slugs, native_queue = set(), set(), {}
    for work in catalog["works"]:
        for key in ("id", "slug", "title", "stage", "epistemic_status", "revision",
                    "body", "review", "next_action", "rights", "source"):
            require(key in work and bool(work[key]), f"Missing {key}")
        slug = work["slug"]
        require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug), f"Invalid slug {slug}")
        require(re.fullmatch(r"ART-\d{4,}", work["id"]), "Invalid article ID")
        require(work["id"] not in ids and slug not in slugs, "Duplicate work")
        ids.add(work["id"]); slugs.add(slug)
        require(work["stage"] in STAGES, f"Unknown stage: {work['stage']}")
        pkg = root / "articles" / slug
        require(load(pkg / "work.json") == work, f"Catalog/package drift: {slug}")
        require(work["body"] in {"legacy/main.md", "current/main.md"}, "Invalid body path")
        require(inside(pkg, work["body"]).is_file(), f"Missing body: {slug}")
        if work["body"] == "current/main.md":
            check_editorial_text(inside(pkg, work["body"]))
            require(work.get("revision_history") == "current/CHANGELOG.md", "Missing editable revision history")
            history = inside(pkg, work["revision_history"])
            require(history.is_file() and bool(history.read_text(encoding="utf-8").strip()),
                    "Missing or empty editable changelog")
        else:
            require("revision_history" not in work, "Legacy body cannot declare editable history")
        source = work["source"]
        if source.get("kind") == "native":
            require(set(source) == {"kind", "queue_id"}, "Unexpected native provenance fields")
            qid = source["queue_id"]
            require(re.fullmatch(r"RQ-\d{4,}", qid) and qid not in native_queue, "Invalid or duplicate native research ID")
            require(work["body"] == "current/main.md", "Native work requires current body")
            require(work.get("type") == "living-article", "Unsupported native work type")
            require(work.get("stage") not in {"proposal", "outline"}, "Native article not ready for publication")
            require(re.fullmatch(r"\d{4}-\d{2}-\d{2}", work.get("created", "")), "Missing native creation date")
            require("imported" not in work and not (pkg / "legacy").exists() and not (pkg / "alternates").exists(),
                    "Native work cannot claim inherited source material")
            require(work.get("evidence") == "current/EVIDENCE.md", "Missing native evidence ledger")
            evidence = inside(pkg, work["evidence"])
            require(evidence.is_file() and bool(evidence.read_text(encoding="utf-8").strip()), "Empty native evidence ledger")
            require(bool(inside(pkg, work["body"]).read_text(encoding="utf-8").strip()), "Empty native body")
            native_queue[qid] = work["id"]
            continue
        require("kind" not in source, "Unknown source kind")
        require(source["repository"] in {"sguzman/ai-research-reports", "sguzman/articles"}, "Unapproved source")
        require(re.fullmatch(r"[0-9a-f]{40}", source["commit"]), "Unpinned source")
        treatises = source["repository"] == "sguzman/articles"
        if treatises:
            require(source["commit"] == "c264c26cdfbeb55fbaa230ab47a3875710cee183", "Unapproved Treatises snapshot")
            require(source["path"] == f"data/done/{slug}", "Unexpected Treatises source path")
            require(source.get("history") == "absent-at-pinned-source", "Unexpected Treatises history")
            require(not source.get("alternates"), "Treatises alternates require separate validation")
        else:
            require(source["path"] == f"data/md/{slug}", "Unexpected source path")
        names = set()
        for f in source["files"]:
            name = f["name"]
            allowed_names = {"main.md", "article.yaml", "CHANGELOG.md"}
            if treatises:
                allowed_names.update({f"{slug}.org", "index.tex"})
            require(name in allowed_names, "Unexpected immutable text filename")
            require(name not in names, "Duplicate source filename")
            if treatises:
                allowed = {"main.md": {f"{slug}.md", f"output/{slug}.md"}, "article.yaml": {"articles.yaml"},
                       f"{slug}.org": {f"{slug}.org"}, "index.tex": {"src/index.tex"}}
                require(f.get("source_name") in allowed.get(name, set()), "Invalid Treatises source filename")
            else:
                require("source_name" not in f, "Unexpected legacy source filename mapping")
            names.add(name)
            path = inside(pkg / "legacy", name)
            require(path.is_file() and blob_sha(path) == f["git_blob_sha"],
                    f"Immutable source mismatch: {slug}/{name}")
        require({"main.md", "article.yaml"} <= names, "Incomplete legacy package")
        history_status = source.get("history", "present")
        require(history_status in {"present", "absent-at-pinned-source"}, "Invalid legacy history status")
        require(("CHANGELOG.md" in names) == (history_status == "present"), "Legacy history manifest mismatch")
        if history_status == "absent-at-pinned-source":
            require(not inside(pkg / "legacy", "CHANGELOG.md").exists(), "Fabricated legacy changelog")
            require(work["body"] == "current/main.md", "Missing editorial revision for history-less legacy package")
        for asset in source.get("excluded_assets", []):
            name = asset["name"]
            require(re.fullmatch(r"(?:(?:assets/media|media/media)/[A-Za-z0-9_.-]+|[A-Za-z0-9_-]+\.(?:png|jpe?g|webp|gif|svg|tiff?|bmp|avif))", name, re.I),
                    "Invalid excluded asset path")
            require(name not in names, "Duplicate or conflicting asset disposition")
            names.add(name)
            require(re.fullmatch(r"[0-9a-f]{40}", asset["git_blob_sha"]), "Invalid excluded asset hash")
            require(type(asset["size_bytes"]) is int and asset["size_bytes"] > 0, "Invalid excluded asset size")
            require(asset["disposition"] == "source-only-unverified-rights" and bool(asset["reason"]),
                    "Invalid excluded asset disposition")
            require(not inside(pkg / "legacy", name).exists(), "Excluded asset unexpectedly present")
            require(name not in inside(pkg, work["body"]).read_text(encoding="utf-8"),
                    "Body references excluded asset")
        alt_slugs = set()
        for alt in source.get("alternates", []):
            alt_slug = alt["slug"]
            require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", alt_slug), "Invalid alternate slug")
            require(alt_slug != slug and alt_slug not in alt_slugs, "Duplicate alternate source")
            alt_slugs.add(alt_slug)
            require(alt["repository"] == source["repository"] and alt["commit"] == source["commit"],
                    "Unapproved alternate source")
            require(alt["path"] == f"data/md/{alt_slug}" and alt["relationship"] == "alternate-conversion",
                    "Invalid alternate provenance")
            require(alt["history"] == "absent-at-pinned-source" and bool(alt["review"]), "Invalid alternate history")
            alt_names = [f["name"] for f in alt["files"]]
            require(sorted(alt_names) == ["article.yaml", "main.md"], "Invalid alternate text manifest")
            for f in alt["files"]:
                path = inside(pkg / "alternates" / alt_slug, f["name"])
                require(path.is_file() and blob_sha(path) == f["git_blob_sha"], "Alternate source mismatch")
            require(not inside(pkg / "alternates" / alt_slug, "CHANGELOG.md").exists(), "Fabricated alternate history")
    qids = set()
    for item in queue["items"]:
        require(re.fullmatch(r"RQ-\d{4,}", item["id"]) and item["id"] not in qids, "Invalid or duplicate queue ID")
        qids.add(item["id"])
        require(item["status"] in {"candidate","queued","investigating","drafting","review","paused","complete","rejected"}, "Invalid queue state")
        for key in ("title","next_action","epistemic_status"):
            require(bool(item.get(key)), f"Missing queue field {key}")
        if item["id"] in native_queue:
            require(item["status"] in {"drafting", "review", "complete"}, "Native research not active")
            require(item.get("work_id") == native_queue[item["id"]], "Native queue/work mismatch")
        elif "work_id" in item:
            require(item["work_id"] not in native_queue.values(), "Incorrect native queue link")
    require(set(native_queue) <= qids, "Missing native research queue entry")
    return catalog["works"], sorted(queue["items"], key=lambda x: (x["priority"], x["id"]))

def layout(title, body, prefix="", description="A living intellectual portfolio"):
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} · Noetica</title><meta name="description" content="{esc(description)}">
<link rel="stylesheet" href="{prefix}assets/site.css"><script src="{prefix}assets/search.js" defer></script></head>
<body><a class="skip" href="#main">Skip to content</a><header class="masthead"><a class="wordmark" href="{prefix}index.html">Noetica</a><nav aria-label="Main navigation"><a href="{prefix}library/index.html">Library</a><a href="{prefix}concepts/index.html">Concepts</a><a href="{prefix}research/index.html">Research queue</a><a href="{prefix}editorial/index.html">Editorial standards</a></nav></header>
<main id="main">{body}</main><footer>Open intellectual workshop · <a href="{REPO}">Source and revision history</a><p>Publication does not imply validation or peer review.</p></footer></body></html>
'''

def write(out, path, content):
    target = inside(out, path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")

def work_card(w, prefix=""):
    return f'''<article class="entry" data-search="{esc(' '.join([w['id'], w['title'], w['stage'], w['epistemic_status']]))}">
<div class="eyebrow">{esc(w['id'])} · {esc(w['stage'].replace('-', ' '))}</div>
<h2><a href="{prefix}articles/{esc(w['slug'])}/index.html">{esc(w['title'])}</a></h2>
<p class="muted">Revision {esc(w['revision'])} · {esc(w['epistemic_status'].replace('-', ' '))}</p></article>'''

def queue_card(q):
    return f'''<article class="entry" data-search="{esc(' '.join([q['id'],q['title'],q['status']]))}">
<div class="eyebrow">{esc(q['id'])} · {esc(q['status'])}</div><h2>{esc(q['title'])}</h2>
<p>{esc(q.get('question',''))}</p><p class="muted">{esc(q['epistemic_status'])}</p>
<p><strong>Next investigation:</strong> {esc(q['next_action'])}</p></article>'''

def render_article(root, out, w, assessment=None):
    pkg = root / "articles" / w["slug"]
    raw = inside(pkg, w["body"]).read_text(encoding="utf-8")
    # The page supplies the H1; strip only a matching source H1 at the start.
    raw = re.sub(r"^# " + re.escape(w["title"]) + r"\s*\n", "", raw, count=1)
    body = MD.render(raw)
    src = w["source"]
    if src.get("kind") == "native":
        revisions = MD.render(inside(pkg, w["revision_history"]).read_text(encoding="utf-8"))
        evidence = MD.render(inside(pkg, w["evidence"]).read_text(encoding="utf-8"))
        history_url = f"{REPO}/commits/main/articles/{w['slug']}"
        content = f'''<div class="eyebrow"><a href="../../library/index.html">Library</a> / {esc(w['id'])}</div>
<article><h1>{esc(w['title'])}</h1><div class="status-panel"><strong>{esc(w['stage'].replace('-', ' ').title())} · v{esc(w['revision'])}</strong>
<p>Epistemic status: {esc(w['epistemic_status'].replace('-', ' '))}. Created {esc(w['created'])}.</p>
<p>Original Noetica research · <a href="../../research/index.html">{esc(src['queue_id'])}</a></p>
<p>{esc(w['review'])}</p><p>{esc(w['rights'])}</p>
<p><a href="{esc(history_url)}">Noetica revision history</a></p></div>
<div class="prose">{body}</div>{assessment_panel(assessment)}<section class="review"><h2>Research and review agenda</h2><p>{esc(w['next_action'])}</p>
<details><summary>Evidence and limitations ledger</summary><div class="prose">{evidence}</div></details>
<details open><summary>Noetica editorial revision history</summary><div class="prose">{revisions}</div></details></section></article>'''
        write(out, f"articles/{w['slug']}/index.html", layout(w["title"], content, "../../"))
        return
    source_url = f"https://github.com/{src['repository']}/tree/{src['commit']}/{src['path']}"
    history_url = f"{REPO}/commits/main/articles/{w['slug']}"
    alternate_links = "".join(
        f'<p>Alternate conversion: <a href="https://github.com/{esc(a["repository"])}/tree/{esc(a["commit"])}/{esc(a["path"])}">{esc(a["slug"])}</a> · {esc(a["review"])}</p>'
        for a in src.get("alternates", []))
    source_format_links = "".join(
        f'<p>Original {"Org-mode" if f["source_name"].endswith(".org") else "LaTeX"} source: <a href="https://github.com/{esc(src["repository"])}/blob/{esc(src["commit"])}/{esc(src["path"])}/{esc(f["source_name"])}">{esc(f["source_name"])}</a></p>'
        for f in src["files"] if f.get("source_name", "").endswith((".org", ".tex")))
    if src.get("history", "present") == "present":
        changes = MD.render((pkg / "legacy/CHANGELOG.md").read_text(encoding="utf-8"))
    else:
        changes = "<p>No inherited changelog exists in the pinned source package.</p>"
    if w["body"] == "current/main.md":
        revisions = MD.render(inside(pkg, w["revision_history"]).read_text(encoding="utf-8"))
        revision_note = "<p>Current text: editable Noetica revision. Original source preserved separately.</p>"
        revision_panel = f'<details open><summary>Noetica editorial revision history</summary><div class="prose">{revisions}</div></details>'
    else:
        revision_note = "<p>Current text: unchanged legacy source.</p>"
        revision_panel = ""
    excluded = src.get("excluded_assets", [])
    asset_note = (f"<p>{len(excluded)} inherited illustration(s) retained in the pinned source only; provenance unresolved.</p>"
                  if excluded else "")
    content = f'''<div class="eyebrow"><a href="../../library/index.html">Library</a> / {esc(w['id'])}</div>
<article><h1>{esc(w['title'])}</h1><div class="status-panel"><strong>{esc(w['stage'].replace('-', ' ').title())} · v{esc(w['revision'])}</strong>
<p>Epistemic status: {esc(w['epistemic_status'].replace('-', ' '))}. Imported {esc(w['imported'])}.</p>
<p>{esc(w['review'])}</p><p>{esc(w['rights'])}</p>{asset_note}{revision_note}{alternate_links}{source_format_links}
<p><a href="{esc(source_url)}">Pinned legacy source</a> · <a href="{esc(history_url)}">Noetica revision history</a></p></div>
<div class="prose">{body}</div>{assessment_panel(assessment)}<section class="review"><h2>Research and review agenda</h2><p>{esc(w['next_action'])}</p>
<p>Available source checks appear in the article. Full claim-level assessment remains incomplete.</p>
{revision_panel}<details><summary>Inherited revision history</summary><div class="prose">{changes}</div></details></section></article>'''
    write(out, f"articles/{w['slug']}/index.html", layout(w["title"], content, "../../"))

def build(root, out):
    works, queue = records(root)
    concepts, _ = load_concepts(root)
    assessments = load_assessments(root, works)
    public = [w for w in works if w["stage"] != "withdrawn"]
    require(not out.exists() or (out.is_dir() and not any(out.iterdir())), "Output must be a new or empty directory")
    out.mkdir(parents=True, exist_ok=True)
    for name in ("site.css", "search.js"):
        write(out, f"assets/{name}", (root / "site" / name).read_text(encoding="utf-8"))
    write(out, ".nojekyll", "")
    first = next((q for q in queue if q["status"] in {"investigating", "drafting", "review", "queued"}), None)
    front = f'''<div class="eyebrow">An open intellectual workshop</div><h1 class="hero">Ideas in<br>development.</h1>
<p class="lead">A living portfolio of concepts, arguments, research and scholarship. Uncertainty, revisions and corrections are part of the published record.</p>
<div class="metrics"><div><strong>{len(public)}</strong><span>Living works</span></div><div><strong>{len(concepts)}</strong><span>Concepts</span></div><div><strong>{len(queue)}</strong><span>Research proposals</span></div></div>
<section><div class="section-head"><h2>Library</h2><a href="library/index.html">Browse all works</a></div>{''.join(work_card(w) for w in public[:6])}</section>
<section><div class="section-head"><h2>Concept catalog</h2><a href="concepts/index.html">Browse concepts</a></div><p>Explore terms, their relationships and open questions about overlap.</p></section>
<section><div class="section-head"><h2>Research desk</h2><a href="research/index.html">Full queue</a></div>{queue_card(first) if first else '<p>No queued work.</p>'}</section>'''
    write(out, "index.html", layout("Home", front))
    search = '<label class="search">Filter by title, ID or status<input id="filter" type="search" autocomplete="off" placeholder="Search…"></label><p id="result-count" aria-live="polite"></p>'
    write(out, "library/index.html", layout("Library", f'<div class="eyebrow">Living documents</div><h1>Library</h1><p>Current public works, including provisional drafts.</p>{search}'+''.join(work_card(w,"../") for w in public), "../"))
    write(out, "research/index.html", layout("Research queue", f'<div class="eyebrow">Open questions and future work</div><h1>Research queue</h1><p>Proposals are not findings. Priorities and next actions remain visible.</p>{search}'+''.join(queue_card(q) for q in queue), "../"))
    editorial = '<h1>Editorial standards</h1>'
    for name in ("CONSTITUTION.md","REGISTER.md","EPISTEMIC.md"):
        editorial += '<section class="prose">'+MD.render((root/"editorial"/name).read_text(encoding="utf-8"))+'</section>'
    write(out, "editorial/work-assessments.json", (root / "editorial/work-assessments.json").read_text(encoding="utf-8"))
    write(out, "editorial/index.html", layout("Editorial standards", editorial, "../"))
    for w in public:
        render_article(root,out,w,assessments.get(w['id']))
    render_concepts(root, out, write, layout, esc)
    print(f"Built {len(public)} article pages, {len(queue)} research items and {len(concepts)} concepts.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    build(args.root.resolve(), args.out.resolve())
