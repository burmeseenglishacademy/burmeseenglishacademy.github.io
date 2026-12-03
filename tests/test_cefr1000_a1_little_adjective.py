import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKET = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-03-A1-LITTLE-ADJECTIVE-EXACT-SENSE.json"
TASKS = ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
SHORTLIST = ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"

class LittleAdjectiveEvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.packet = json.loads(PACKET.read_text(encoding="utf-8"))
        cls.tasks = {x["task_id"]: x for x in json.loads(TASKS.read_text(encoding="utf-8"))["tasks"]}
        cls.entries = {(x["word"],x["level"],x["part_of_speech"]):x for x in json.loads(SHORTLIST.read_text(encoding="utf-8"))["entries"]}
        cls.record = cls.packet["records"][0]

    def test_scope_is_author_side_only(self):
        self.assertEqual(self.packet["status"], "AUTHOR_SIDE_SOURCE_EVIDENCE_ONLY_NOT_INDEPENDENTLY_REVIEWED")

    def test_cambridge_a1_applies_to_adjective_small_sense(self):
        self.assertTrue(any(x["label"]=="A1" and x["sense"]=="adjective (SMALL)" for x in self.record["cambridge"]))

    def test_quantifier_is_separate_b1_use(self):
        self.assertTrue(any("quantifier" in x["sense"] and "B1" in x["observation"] for x in self.record["level_conflicts"]))

    def test_adverbial_publisher_disagreement_is_retained(self):
        self.assertTrue(any("publisher/variety" in x["resolution"] for x in self.record["level_conflicts"]))

    def test_grammar_source_is_not_cefr_evidence(self):
        x=next(x for x in self.record["cambridge"] if "Grammar" in x["publisher"])
        self.assertIsNone(x["label"])
        self.assertIn("not CEFR",x["scope"])

    def test_selected_example_uses_size_adjective(self):
        self.assertEqual(self.record["shortlist_snapshot"]["example_sentence"], "I have a little dog.")
        self.assertIn("singular count noun dog",self.record["example_editorial_observation"])

    def test_myanmar_gloss_risk_is_explicit(self):
        self.assertIn("သေးငယ်သော",self.record["myanmar_editorial_observation"])
        self.assertIn("နည်းသော",self.record["myanmar_editorial_observation"])

    def test_no_reviewer_or_approval_is_fabricated(self):
        t=self.tasks["CEFR1000-A1-0061"]
        self.assertEqual(t["review_status"],"PENDING_INDEPENDENT_REVIEW")
        self.assertIsNone(t["reviewer_identity"])
        self.assertIsNone(t["reviewer_signed_at"])
        self.assertFalse(t["approval"])

    def test_shortlist_hold_and_review_flags_are_unchanged(self):
        e=self.entries[("little","A1","adjective")]
        self.assertTrue(e["editorial_hold"])
        self.assertFalse(e["reviewed_english"])
        self.assertFalse(e["reviewed_burmese"])
        self.assertFalse(e["reviewed_example"])
        self.assertFalse(e["reviewed_level"])
        self.assertFalse(e["release_approved"])

    def test_wordnet_and_named_entity_limits_are_not_overclaimed(self):
        self.assertEqual(self.record["risks"]["historical_wordnet_lineage"],"NOT_RECOVERED")
        self.assertEqual(self.record["risks"]["named_entity_screening"],"NOT_EXHAUSTIVE")

if __name__ == "__main__":
    unittest.main()
