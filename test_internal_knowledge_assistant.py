import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import internal_knowledge_assistant as m
class KnowledgeTests(unittest.TestCase):
    def test_a_hidden_document_cannot_answer(self):
        docs = [
            {"id": "secret", "roles": ["finance"], "text": "The refund window is 30 days for finance only."},
            {"id": "public", "roles": ["staff"], "text": "Staff can ask finance about the refund window."},
        ]
        result = m.ask("What is the refund window?", docs, "staff")
        self.assertEqual(result["sources"], ["public"])
        self.assertNotIn("finance only", result["answer"])

    def test_a_weak_overlap_returns_nothing(self):
        result = m.ask("hello", [{"id": "a", "roles": ["staff"], "text": "The refund window is 30 days."}], "staff")
        self.assertEqual(result["sources"], [])

    def test_a_blank_role_is_rejected(self):
        with self.assertRaises(ValueError):
            m.ask("refund window", [], " ")
