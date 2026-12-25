"""Tests for conditional corollary records."""
import unittest
import json
from pathlib import Path
from unittest.mock import patch
import concept_catalog
from concept_corollaries import validate_corollaries


def record():
    return {"id": "example", "concepts": ["a", "b"], "assumptions": ["A holds."],
            "conclusion": "B follows.", "derivation": "A entails B.", "status": "conditional-local"}


class CorollaryTests(unittest.TestCase):
    def validate(self, records):
        return validate_corollaries({"schema_version": 1, "corollaries": records}, {"a", "b"})

    def test_catalog_views_include_argument_and_links(self):
        concepts = [{"id": c, "term": c, "domains": [], "relations": [],
                     "materialization": "registry-only", "source_materialization": "entry"}
                    for c in ("a", "b")]
        pages = {}
        def write(out, path, content):
            pages[path] = content
        with (patch.object(concept_catalog, "load_concepts", return_value=(concepts, [])),
              patch.object(concept_catalog, "load_corollaries", return_value=[record()])):
            concept_catalog.render_concepts(Path("."), Path("."), write, lambda title, body, prefix: body, str)
        self.assertIn('id="example"', pages["concepts/corollaries/index.html"])
        self.assertIn("corollaries/index.html#example", pages["concepts/a/index.html"])
        self.assertEqual(json.loads(pages["concepts/graph.json"])["conditional_corollaries"], [record()])

    def test_valid(self):
        self.assertEqual(len(self.validate([record()])), 1)

    def test_unknown_or_repeated_concepts(self):
        for refs in (["a", "missing"], ["a", "a"]):
            r = record()
            r["concepts"] = refs
            with self.assertRaises(ValueError):
                self.validate([r])

    def test_duplicate_ids(self):
        with self.assertRaises(ValueError):
            self.validate([record(), record()])

    def test_requires_assumptions_and_derivation(self):
        for key, value in (("assumptions", []), ("derivation", ""), ("status", "established")):
            r = record()
            r[key] = value
            with self.assertRaises(ValueError):
                self.validate([r])


if __name__ == "__main__":
    unittest.main()
