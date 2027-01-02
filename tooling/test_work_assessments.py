"""Regression tests for evidence-linked work assessments."""
import copy
import unittest
from work_assessments import AXES, assessment_panel, validate_assessments

class AssessmentTests(unittest.TestCase):
    def setUp(self):
        self.works = [{"id": "ART-0001"}]
        self.bodies = {"ART-0001": "| ART-0001-C01 | supported |"}
        self.data = {"schema_version": 1, "assessments": {"ART-0001": {
            "date": "2027-01-01", "reviewer": "AI-assisted",
            "scope": "One claim", "generative_potential": "Unassessed",
            "axes": {a: {"level": "partial", "reason": "Scoped check",
                         "claims": ["ART-0001-C01"]} for a in AXES}}}}

    def test_valid_and_escaped(self):
        self.data["assessments"]["ART-0001"]["scope"] = "<script>"
        records = validate_assessments(self.data, self.works, self.bodies)
        panel = assessment_panel(records["ART-0001"])
        self.assertIn("&lt;script&gt;", panel)
        self.assertNotIn("<script>", panel)
        self.assertIn("Evidence or proof adequacy", panel)

    def test_invalid_evidence_and_missing_axes(self):
        for mutation in ("evidence", "axis", "level", "date", "work", "reason"):
            data = copy.deepcopy(self.data)
            record = data["assessments"]["ART-0001"]
            if mutation == "evidence":
                record["axes"]["originality"]["claims"] = ["ART-0002-C01"]
            elif mutation == "axis":
                del record["axes"]["originality"]
            elif mutation == "level":
                record["axes"]["originality"]["level"] = "certain"
            elif mutation == "date":
                record["date"] = "2027-02-30"
            elif mutation == "work":
                data["assessments"]["ART-0002"] = record
            else:
                record["axes"]["originality"]["reason"] = ""
            with self.subTest(mutation=mutation), self.assertRaises(ValueError):
                validate_assessments(data, self.works, self.bodies)

    def test_unassessed_may_have_no_claim(self):
        axis = self.data["assessments"]["ART-0001"]["axes"]["originality"]
        axis.update(level="unassessed", claims=[])
        validate_assessments(self.data, self.works, self.bodies)
        self.assertIn("has not been recorded", assessment_panel(None))
