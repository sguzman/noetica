#!/usr/bin/env python3
"""Check built page coverage, internal local links, draft labels and safe HTML handling."""
import argparse
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
from build import records, MD, require
from concept_catalog import load_concepts
from work_assessments import load_assessments

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []
    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in {"href","src"} and value:
                self.urls.append(value)

def check(root, site):
    works, queue = records(root)
    assessments = load_assessments(root, works)
    for name in ("index.html","library/index.html","research/index.html","editorial/index.html","editorial/work-assessments.json",".nojekyll"):
        require((site/name).is_file(), f"Missing output {name}")
    for w in works:
        page = site/"articles"/w["slug"]/"index.html"
        require(page.exists() == (w["stage"]!="withdrawn"), f"Incorrect inclusion: {w['id']}")
        if page.exists():
            content = page.read_text()
            provenance = "Original Noetica research" if w["source"].get("kind") == "native" else "Pinned legacy source"
            require(w["id"] in content and "Epistemic status:" in content and provenance in content, "Missing provenance/assessment")
            require(("Work-level assessment ·" in content) == (w["id"] in assessments), "Assessment display mismatch")
            if w["source"].get("kind") == "native":
                require("Evidence and limitations ledger" in content and "Inherited revision history" not in content,
                        "Incorrect native research panels")
    concepts, _ = load_concepts(root)
    for name in ("concepts/index.html", "concepts/domains/index.html", "concepts/hygiene/index.html", "concepts/graph.json", "concepts/corollaries/index.html", "concepts/coverage/index.html"):
        require((site/name).is_file(), f"Missing concept output {name}")
    graph = json.loads((site / "concepts/graph.json").read_text(encoding="utf-8"))
    audit = json.loads((root / "concepts/relationship-audit.json").read_text(encoding="utf-8"))
    require(graph.get("specialization_cycles") == audit["cycles"], "Graph specialization audit mismatch")
    corollaries = json.loads((root / "concepts/corollaries.json").read_text(encoding="utf-8"))["corollaries"]
    require(graph.get("conditional_corollaries") == corollaries, "Graph corollary mismatch")
    coverage = graph.get("development_coverage", {})
    require(set(coverage) == {"defined", "context-available", "label-only"}, "Missing coverage groups")
    require(sorted(cid for group in coverage.values() for cid in group) == sorted(c["id"] for c in concepts), "Coverage must partition concept IDs")
    hygiene = (site / "concepts/hygiene/index.html").read_text(encoding="utf-8")
    require('id="specialization-cycles"' in hygiene, "Missing specialization cycle view")
    for concept in concepts:
        require((site/"concepts"/concept["id"]/"index.html").is_file(), f"Missing concept page {concept['id']}")
    queue_page = (site/"research/index.html").read_text()
    require(all(q["id"] in queue_page for q in queue), "Queue entry missing")
    require("<script>" not in MD.render("<script>alert(1)</script>"), "Unsafe raw HTML")
    require('href="javascript:' not in MD.render("[x](javascript:alert(1))"), "Unsafe markdown URI")
    for path in site.rglob("*.html"):
        p=Page();p.feed(path.read_text(encoding="utf-8"))
        for url in p.urls:
            parts=urlsplit(url)
            if parts.scheme or parts.netloc or not parts.path:
                continue
            require(not parts.path.startswith("/"), f"Root-relative link in {path}: {url}")
            target=(path.parent/unquote(parts.path)).resolve()
            require(target.is_relative_to(site.resolve()) and target.exists(), f"Broken link in {path}: {url}")
    print("PASS: source integrity, catalog, queue, concepts, page coverage, local links, Markdown safety")

if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,required=True)
    p.add_argument("--site",type=Path,required=True)
    a=p.parse_args()
    check(a.root.resolve(),a.site.resolve())
