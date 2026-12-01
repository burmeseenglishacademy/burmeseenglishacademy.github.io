"""Adversarial tests for the C1 invasion/terrorism B2-conflict packet."""
from pathlib import Path
import hashlib
import json
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from audit_cefr1000_c1_invasion_terrorism import audit, git_blob_sha

FILES = (
    "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-INVASION-TERRORISM-B2-CONFLICTS.json",
    "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-INVASION-TERRORISM-B2-CONFLICTS.md",
    "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json",
    "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json",
)


class InvasionTerrorismPacketTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for rel in FILES:
            target = self.root / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / rel, target)

    def packet(self):
        return json.loads((self.root / FILES[0]).read_text(encoding="utf-8"))

    def save(self, data):
        (self.root / FILES[0]).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def test_git_blob_sha_uses_nul_terminated_header(self):
        path = self.root / "blob-test.bin"
        path.write_bytes(b"abc")
        expected = hashlib.sha1(b"blob 3" + bytes([0]) + b"abc").hexdigest()
        self.assertEqual(git_blob_sha(path), expected)

    def test_current_packet_passes_as_author_side_research_only(self):
        self.assertEqual(audit(self.root), [])

    def test_packet_cannot_claim_independent_approval(self):
        data = self.packet()
        data["approval"] = True
        self.save(data)
        self.assertTrue(any("cannot claim independent review or approval" in e for e in audit(self.root)))

    def test_wrong_headword_binding_fails(self):
        data = self.packet()
        data["entries"][0]["headword"] = "terror"
        self.save(data)
        self.assertTrue(any("headword/POS/level/disposition mismatch" in e for e in audit(self.root)))

    def test_cefr_disposition_cannot_be_erased(self):
        data = self.packet()
        data["entries"][0]["cefr_disposition"] = "SUPPORTED_C1"
        self.save(data)
        self.assertTrue(any("headword/POS/level/disposition mismatch" in e for e in audit(self.root)))

    def test_source_url_tampering_fails(self):
        data = self.packet()
        data["entries"][0]["source_evidence"][0]["url"] = "https://dictionary.cambridge.org/dictionary/learner-english/terror"
        self.save(data)
        self.assertTrue(any("unexpected publisher URL" in e for e in audit(self.root)))

    def test_b2_label_cannot_be_changed_to_c1(self):
        data = self.packet()
        data["entries"][0]["source_evidence"][0]["cefr_label"] = "C1"
        self.save(data)
        self.assertTrue(any("source CEFR label/scope mismatch" in e for e in audit(self.root)))

    def test_c2_nonmilitary_sense_cannot_be_transferred_to_invasion(self):
        data = self.packet()
        cambridge = next(s for s in data["entries"][1]["source_evidence"] if s["url"].endswith("/english/invasion"))
        cambridge["cefr_label"] = "C2"
        self.save(data)
        self.assertTrue(any("source CEFR label/scope mismatch" in e for e in audit(self.root)))

    def test_direct_page_access_cannot_be_fabricated(self):
        data = self.packet()
        data["entries"][0]["source_evidence"][0]["direct_page_opened"] = True
        self.save(data)
        self.assertTrue(any("direct-page access status misrepresented" in e for e in audit(self.root)))

    def test_oxford_line_range_cannot_be_changed(self):
        data = self.packet()
        oxford = next(s for s in data["entries"][1]["source_evidence"] if s["source_role"] == "PUBLISHER_TOPIC_DICTIONARY_LIST")
        oxford["line_range_start"] = 2425
        self.save(data)
        self.assertTrue(any("Oxford topic-page line range mismatch" in e for e in audit(self.root)))

    def test_oxford_5000_pdf_b2_evidence_is_present_for_both_words(self):
        data = self.packet()
        for row in data["entries"]:
            pdf = next(s for s in row["source_evidence"] if s["source_role"] == "PUBLISHER_CEFR_WORD_LIST")
            self.assertEqual(pdf["cefr_label"], "B2")
            self.assertEqual(pdf["direct_open_status"], "HTTP_200_OK")
            self.assertEqual(pdf["direct_open_result_ref"] if "direct_open_result_ref" in pdf else pdf["direct_open_attempt_ref"], "turn197901view0")
            self.assertIn(pdf["line_range_start"], (294, 449))

    def test_oxford_5000_pdf_line_cannot_be_changed(self):
        data = self.packet()
        pdf = next(s for s in data["entries"][1]["source_evidence"] if s["source_role"] == "PUBLISHER_CEFR_WORD_LIST")
        pdf["line_range_start"] = 450
        self.save(data)
        self.assertTrue(any("Oxford 5000 PDF headword line range mismatch" in e for e in audit(self.root)))

    def test_note_review_task_blob_pin_must_match_packet(self):
        path = self.root / FILES[1]
        content = path.read_text(encoding="utf-8")
        content = content.replace("d9b5dc04b3632ee263a6332b53f9c0d7b5990726",
                                  "b1272a7a74b885547d7feb7b10574ed3cce7bf0a")
        path.write_text(content, encoding="utf-8")
        self.assertTrue(any("stale or missing review_tasks_blob_sha" in e for e in audit(self.root)))

    def test_shortlist_blob_drift_fails(self):
        path = self.root / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
        path.write_text(path.read_text(encoding="utf-8") + " ", encoding="utf-8")
        self.assertTrue(any("shortlist_blob_sha" in e for e in audit(self.root)))

    def test_review_task_blob_drift_fails(self):
        path = self.root / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
        path.write_text(path.read_text(encoding="utf-8") + " ", encoding="utf-8")
        self.assertTrue(any("review_tasks_blob_sha" in e for e in audit(self.root)))

    def test_editorial_hold_cannot_be_cleared(self):
        shortlist_path = self.root / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
        data = json.loads(shortlist_path.read_text(encoding="utf-8"))
        row = next(r for r in data["entries"] if r["word"] == "invasion")
        row["editorial_hold"] = False
        shortlist_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        self.assertTrue(any("shortlist_blob_sha" in e for e in audit(self.root)))

    def test_wordnet_cannot_supply_cefr(self):
        data = self.packet()
        data["entries"][0]["wordnet_and_named_entity_provenance"]["wordnet_derived_cefr"] = True
        self.save(data)
        self.assertTrue(any("WordNet must not supply a CEFR label" in e for e in audit(self.root)))

    def test_task_approval_cannot_be_forged(self):
        path = self.root / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        row = next(r for r in data["tasks"] if r["task_id"] == "CEFR1000-C1-0821")
        row["approval"] = True
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        self.assertTrue(any("review task is no longer pending" in e for e in audit(self.root)) or any("review_tasks_blob_sha" in e for e in audit(self.root)))

    def test_reviewer_identity_must_remain_unset(self):
        path = self.root / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        row = next(r for r in data["tasks"] if r["task_id"] == "CEFR1000-C1-0835")
        row["reviewer_identity"] = "invented reviewer"
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        self.assertTrue(any("reviewer identity, assignment or signature must remain unset" in e for e in audit(self.root)) or any("review_tasks_blob_sha" in e for e in audit(self.root)))

    def test_note_must_disclose_no_independent_signoff(self):
        path = self.root / FILES[1]
        content = path.read_text(encoding="utf-8").replace("not independent signoff", "reviewed")
        path.write_text(content, encoding="utf-8")
        self.assertTrue(any("not independent signoff" in e for e in audit(self.root)))

    def test_task_level_source_fields_remain_separate(self):
        path = self.root / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        row = next(r for r in data["tasks"] if r["task_id"] == "CEFR1000-C1-0821")
        row["source_evidence_urls"] = ["https://dictionary.cambridge.org/dictionary/learner-english/terrorism"]
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        errors = audit(self.root)
        self.assertTrue(any("review_tasks_blob_sha" in e for e in errors) or any("task-level source evidence fields changed" in e for e in errors))


if __name__ == "__main__":
    unittest.main(verbosity=2)
