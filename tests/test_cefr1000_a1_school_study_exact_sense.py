import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKET = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-03-A1-SCHOOL-STUDY-EXACT-SENSE-TRIAGE.json"
TASKS = ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
SHORTLIST = ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"

class SchoolStudyEvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.packet = json.loads(PACKET.read_text(encoding="utf-8"))
        cls.tasks = {x["task_id"]: x for x in json.loads(TASKS.read_text(encoding="utf-8"))["tasks"]}
        cls.entries = {(x["word"], x["level"], x["part_of_speech"]): x for x in json.loads(SHORTLIST.read_text(encoding="utf-8"))["entries"]}

    def test_four_expected_records(self):
        self.assertEqual({x["task_id"] for x in self.packet["records"]}, {"CEFR1000-A1-0027","CEFR1000-A1-0028","CEFR1000-A1-0029","CEFR1000-A1-0030"})

    def test_observation_date(self):
        self.assertEqual(self.packet["observed_on"], "2026-12-03")

    def test_author_side_only(self):
        self.assertEqual(self.packet["status"], "AUTHOR_SIDE_SOURCE_EVIDENCE_ONLY_NOT_INDEPENDENTLY_REVIEWED")

    def test_school_exact_sense_not_overclaimed(self):
        r = next(x for x in self.packet["records"] if x["headword"] == "school")
        self.assertIn("unresolved", r["cambridge"][0]["access"])
        self.assertIn("A1", r["oxford"]["observation"])

    def test_student_dialect_scope_recorded(self):
        r = next(x for x in self.packet["records"] if x["headword"] == "student")
        self.assertTrue(any("pupil" in x["observation"] for x in r["cambridge"]))

    def test_teacher_job_sense_recorded(self):
        r = next(x for x in self.packet["records"] if x["headword"] == "teacher")
        self.assertTrue(any("job is to teach" in x["observation"] for x in r["cambridge"]))

    def test_book_noun_verb_distinction_recorded(self):
        r = next(x for x in self.packet["records"] if x["headword"] == "book")
        self.assertTrue(any("A2 booking verb" in x["observation"] for x in r["cambridge"]))

    def test_all_tasks_stay_pending(self):
        for r in self.packet["records"]:
            t = self.tasks[r["task_id"]]
            self.assertEqual(t["review_status"], "PENDING_INDEPENDENT_REVIEW")
            self.assertFalse(t["approval"])
            self.assertIsNone(t["reviewer_identity"])
            self.assertIsNone(t["reviewer_signed_at"])

    def test_shortlist_holds_preserved(self):
        for r in self.packet["records"]:
            e = self.entries[(r["headword"], "A1", "noun")]
            self.assertTrue(e["editorial_hold"])
            self.assertFalse(e["release_approved"])

    def test_task_manifest_remains_frozen_without_author_side_pointer_edits(self):
        self.assertEqual(self.tasks["CEFR1000-A1-0027"]["source_evidence_urls"], [])
        self.assertIsNone(self.tasks["CEFR1000-A1-0027"]["source_observed_on"])

    def test_oxford_is_not_treated_as_exact_sense_certificate(self):
        self.assertTrue(all(r["oxford"]["scope"] == "headword/POS level only" for r in self.packet["records"]))

if __name__ == "__main__":
    unittest.main()
