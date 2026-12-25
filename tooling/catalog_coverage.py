"""Classify public catalog records by available development context."""


def coverage_groups(concepts):
    """Group IDs without inferring definitions from names alone."""
    incoming = {c["id"]: 0 for c in concepts}
    for c in concepts:
        for edge in c.get("relations", []):
            incoming[edge["target"]] += 1
    groups = {"defined": [], "context-available": [], "label-only": []}
    for c in concepts:
        if c.get("gloss"):
            group = "defined"
        elif (c.get("domains") or c.get("source_type") or c.get("relations")
              or incoming[c["id"]]):
            group = "context-available"
        else:
            group = "label-only"
        groups[group].append(c["id"])
    return {name: sorted(ids) for name, ids in groups.items()}
