"""Report cycles in the catalog's strict specialization claims.

Source claims are preserved. A cycle is a review signal, not proof of equivalence.
"""
import argparse
import json
from pathlib import Path


def specialization_cycles(concepts, reviews):
    """Return strongly connected groups of two or more concepts."""
    arcs = {}
    for concept in concepts:
        for field, origin in (("relations", "source"), ("local_relations", "local")):
            for edge in concept.get(field, []):
                kind = edge["type"]
                if kind not in {"specializes", "generalizes"}:
                    continue
                a, b = concept["id"], edge["target"]
                if kind == "generalizes":
                    a, b = b, a
                arcs.setdefault((a, b), []).append({
                    "origin": origin, "subject": concept["id"], "type": kind,
                    "target": edge["target"],
                })
    adjacency = {c["id"]: set() for c in concepts}
    for a, b in arcs:
        adjacency[a].add(b)
    # Iterative Kosaraju traversal avoids recursion limits for large catalogs.
    seen, order = set(), []
    for root in sorted(adjacency):
        if root in seen:
            continue
        seen.add(root)
        stack = [(root, iter(sorted(adjacency[root])))]
        while stack:
            v, children = stack[-1]
            w = next(children, None)
            if w is None:
                order.append(v)
                stack.pop()
            elif w not in seen:
                seen.add(w)
                stack.append((w, iter(sorted(adjacency[w]))))
    reverse = {v: set() for v in adjacency}
    for a, targets in adjacency.items():
        for b in targets:
            reverse[b].add(a)
    seen, groups = set(), []
    for root in reversed(order):
        if root in seen:
            continue
        group, stack = [], [root]
        seen.add(root)
        while stack:
            v = stack.pop()
            group.append(v)
            for w in sorted(reverse[v]):
                if w not in seen:
                    seen.add(w)
                    stack.append(w)
        if len(group) > 1 or (root, root) in arcs:
            groups.append(sorted(group))
    result = []
    for group in sorted(groups):
        members = set(group)
        result.append({
            "members": group,
            "arcs": [
                {"narrower": a, "broader": b, "claims": sorted(claims, key=lambda x: (x["origin"], x["subject"], x["type"], x["target"]))}
                for (a, b), claims in sorted(arcs.items()) if a in members and b in members
            ],
            "review_pairs": [
                {"a": r["a"], "b": r["b"], "kind": r["kind"]}
                for r in sorted(reviews, key=lambda x: (x["a"], x["b"]))
                if r["a"] in members and r["b"] in members
            ],
        })
    return result


def report(root):
    registry = json.loads((root / "concepts/registry.json").read_text(encoding="utf-8"))
    reviews = json.loads((root / "concepts/reviews.json").read_text(encoding="utf-8"))
    return {"schema_version": 1, "interpretation": "Cycles flag potentially conflicting specialization claims; they do not establish equivalence.",
            "cycles": specialization_cycles(registry["concepts"], reviews["decisions"])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--check", action="store_true", help="Compare with the committed audit report")
    args = parser.parse_args()
    output = json.dumps(report(args.root), indent=2, ensure_ascii=False) + "\n"
    if args.check:
        path = args.root / "concepts/relationship-audit.json"
        if path.read_text(encoding="utf-8") != output:
            raise SystemExit("Relationship audit is stale. Regenerate with tooling/audit_relationships.py.")
    else:
        print(output, end="")


if __name__ == "__main__":
    main()
