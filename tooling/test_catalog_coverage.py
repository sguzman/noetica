"""Regression tests for public catalog coverage."""
import unittest
from catalog_coverage import coverage_groups


class CoverageTests(unittest.TestCase):
    def test_defined_takes_priority(self):
        g = coverage_groups([{"id": "a", "gloss": "A", "domains": ["x"]}])
        self.assertEqual(g["defined"], ["a"])

    def test_incoming_source_context_counts(self):
        g = coverage_groups([{"id": "a", "relations": [{"target": "b"}]}, {"id": "b"}])
        self.assertEqual(g["context-available"], ["a", "b"])

    def test_label_only_does_not_invent_context(self):
        g = coverage_groups([{"id": "a", "domains": [], "relations": []}])
        self.assertEqual(g["label-only"], ["a"])

    def test_local_edges_do_not_count_as_source_context(self):
        g = coverage_groups([{"id": "a", "local_relations": [{"target": "b"}]}, {"id": "b"}])
        self.assertEqual(g["label-only"], ["a", "b"])


if __name__ == "__main__":
    unittest.main()
