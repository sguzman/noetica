"""Conditional local corollaries for the public concept catalog."""
import json
import re


def validate_corollaries(data, concept_ids):
    if data.get("schema_version") != 1 or not isinstance(data.get("corollaries"), list):
        raise ValueError("Invalid corollary schema")
    seen = set()
    for item in data["corollaries"]:
        cid = item.get("id", "")
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", cid) or cid in seen:
            raise ValueError("Invalid or duplicate corollary ID")
        seen.add(cid)
        refs = item.get("concepts", [])
        if not isinstance(refs, list) or len(set(refs)) < 2 or len(set(refs)) != len(refs) or not set(refs) <= concept_ids:
            raise ValueError(f"Invalid concept references in {cid}")
        assumptions = item.get("assumptions", [])
        if not isinstance(assumptions, list) or not assumptions or not all(isinstance(a, str) and a.strip() for a in assumptions):
            raise ValueError(f"Missing assumptions in {cid}")
        if item.get("status") != "conditional-local" or not all(
            isinstance(item.get(k), str) and item[k].strip() for k in ("conclusion", "derivation")
        ):
            raise ValueError(f"Incomplete conditional argument in {cid}")
    return data["corollaries"]


def load_corollaries(root, concept_ids):
    data = json.loads((root / "concepts/corollaries.json").read_text(encoding="utf-8"))
    return validate_corollaries(data, concept_ids)
