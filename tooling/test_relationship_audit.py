"""Regression tests for specialization cycle reporting."""
import unittest
from unittest.mock import patch
import json
from pathlib import Path
import concept_catalog
from audit_relationships import specialization_cycles


def concept(cid, relations=(), local=()):
    return {"id": cid, "relations": list(relations), "local_relations": list(local)}


def edge(kind, target):
    return {"type": kind, "target": target}


class SpecializationTests(unittest.TestCase):
    def test_inverse_spelling_is_one_direction(self):
        concepts = [concept("a", [edge("specializes", "b")]),
                    concept("b", [edge("generalizes", "a")])]
        self.assertEqual(specialization_cycles(concepts, []), [])

    def test_source_cycle_preserves_claims_and_reviews(self):
        concepts = [concept("a", [edge("specializes", "b")]),
                    concept("b", [edge("specializes", "a")])]
        reviews = [{"a": "a", "b": "b", "kind": "distinction"}]
        cycle = specialization_cycles(concepts, reviews)[0]
        self.assertEqual(cycle["members"], ["a", "b"])
        self.assertEqual(len(cycle["arcs"]), 2)
        self.assertEqual(cycle["review_pairs"][0]["kind"], "distinction")
        self.assertEqual(cycle["arcs"][0]["claims"][0]["origin"], "source")

    def test_long_cycle_and_local_claim(self):
        concepts = [concept("a", [edge("specializes", "b")]),
                    concept("b", [edge("specializes", "c")]),
                    concept("c", local=[edge("specializes", "a")]),
                    concept("d", [edge("specializes", "a")])]
        cycles = specialization_cycles(concepts, [])
        self.assertEqual(len(cycles), 1)
        self.assertEqual(cycles[0]["members"], ["a", "b", "c"])
        self.assertEqual(cycles[0]["arcs"][-1]["claims"][0]["origin"], "local")

    def test_long_chain_does_not_require_recursion(self):
        concepts = [concept(str(i), [edge("specializes", str(i + 1))]) for i in range(1500)]
        concepts.append(concept("1500"))
        self.assertEqual(specialization_cycles(concepts, []), [])

    def test_cycle_appears_in_catalog_views(self):
        concepts = [concept("a", [edge("specializes", "b")]),
                    concept("b", [edge("specializes", "a")])]
        for c in concepts:
            c.update(term=c["id"], domains=[], source_materialization="entry")
        pages = {}
        def write(out, path, content):
            pages[path] = content
        def layout(title, body, prefix):
            return body
        with (patch.object(concept_catalog, "load_concepts", return_value=(concepts, [])),
              patch.object(concept_catalog, "load_corollaries", return_value=[])):
            concept_catalog.render_concepts(Path("."), Path("."), write, layout, str)
        self.assertIn('id="specialization-cycles"', pages["concepts/hygiene/index.html"])
        self.assertIn("specialization cycle", pages["concepts/a/index.html"])
        self.assertEqual(json.loads(pages["concepts/graph.json"])["specialization_cycles"][0]["members"], ["a", "b"])

    def test_unrelated_edge_types_do_not_create_cycle(self):
        concepts = [concept("a", [edge("specializes", "b")]),
                    concept("b", [edge("related", "a")])]
        self.assertEqual(specialization_cycles(concepts, []), [])


if __name__ == "__main__":
    unittest.main()
