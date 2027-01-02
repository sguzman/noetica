"""Scoped, evidence-linked work assessments for the public editorial record."""
import html
import json
import re
from datetime import date

AXES = {
    "definitional_precision": "Definitional precision",
    "internal_coherence": "Internal coherence",
    "evidence_or_proof": "Evidence or proof adequacy",
    "literature_coverage": "Literature coverage",
    "originality": "Originality assessment",
    "counterarguments": "Counterarguments",
    "scope_limitations": "Scope and limitations",
}
LEVELS = {"unassessed", "deficient", "partial", "adequate", "strong", "not-applicable"}

def require(condition, message):
    if not condition:
        raise ValueError(message)

def validate_assessments(data, works, bodies):
    require(isinstance(data, dict) and data.get("schema_version") == 1, "Invalid assessment schema")
    records = data.get("assessments")
    require(isinstance(records, dict), "Invalid assessment records")
    known = {w["id"] for w in works}
    require(set(records) <= known, "Unknown assessed work")
    for wid, record in records.items():
        require(isinstance(record, dict), f"Invalid assessment {wid}")
        require(set(record) == {"date", "reviewer", "scope", "axes", "generative_potential"},
                f"Unexpected assessment fields {wid}")
        try:
            date.fromisoformat(record["date"])
        except (ValueError, TypeError):
            raise ValueError(f"Invalid assessment date {wid}") from None
        for field in ("reviewer", "scope", "generative_potential"):
            require(isinstance(record[field], str) and record[field].strip(), f"Missing {field} for {wid}")
        axes = record["axes"]
        require(isinstance(axes, dict) and set(axes) == set(AXES), f"Invalid assessment axes {wid}")
        claim_ids = set(re.findall(r"\b" + re.escape(wid) + r"-C\d+\b", bodies[wid]))
        for axis, result in axes.items():
            require(isinstance(result, dict) and set(result) == {"level", "reason", "claims"},
                    f"Invalid axis record {wid}/{axis}")
            require(result["level"] in LEVELS, f"Invalid level {wid}/{axis}")
            require(isinstance(result["reason"], str) and result["reason"].strip(),
                    f"Missing reason {wid}/{axis}")
            claims = result["claims"]
            require(isinstance(claims, list) and all(isinstance(c, str) for c in claims)
                    and len(claims) == len(set(claims)) and set(claims) <= claim_ids,
                    f"Invalid claim reference {wid}/{axis}")
            require(result["level"] == "unassessed" or bool(claims),
                    f"Missing evidence reference {wid}/{axis}")
    return records

def load_assessments(root, works):
    path = root / "editorial/work-assessments.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    ids = set(data.get("assessments", {}))
    bodies = {w["id"]: (root / "articles" / w["slug"] / w["body"]).read_text(encoding="utf-8")
              for w in works if w["id"] in ids}
    return validate_assessments(data, works, bodies)

def assessment_panel(record):
    if record is None:
        return '<p class="muted">Work-level assessment has not been recorded.</p>'
    esc = lambda value: html.escape(str(value), quote=True)
    rows = []
    for axis, label in AXES.items():
        result = record["axes"][axis]
        refs = ", ".join(result["claims"]) or "No claim reference"
        rows.append(f"<tr><th scope=\"row\">{esc(label)}</th><td>{esc(result['level'])}</td>"
                    f"<td>{esc(result['reason'])}<br><small>{esc(refs)}</small></td></tr>")
    return (f'<details class="review"><summary>Work-level assessment · {esc(record["date"])}</summary>'
            f'<p>{esc(record["scope"])}</p><p>Reviewer: {esc(record["reviewer"])}</p>'
            '<table><thead><tr><th>Criterion</th><th>Assessment</th><th>Reason and claims</th></tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table>'
            f'<p>Generative potential: {esc(record["generative_potential"])}</p></details>')
