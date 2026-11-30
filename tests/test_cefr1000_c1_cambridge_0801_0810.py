#!/usr/bin/env python3
"""Adversarial tests for the ten-record C1 Cambridge research audit."""
from pathlib import Path
import json
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from audit_cefr1000_c1_cambridge_0801_0810 import audit

FILES = (
    "draft/CEFR-1000-EVIDENCE-2026-11-30-C1-CAMBRIDGE-0801-0810-LEVEL-CONFLICTS.json",
    "draft/CEFR-1000-EVIDENCE-2026-11-30-C1-CAMBRIDGE-0801-0810-LEVEL-CONFLICTS.md",
    "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json",
    "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json",
    "draft/A2-C1-EDITORIAL-STARTER.json",
)

class C1CambridgePacketTests(unittest.TestCase):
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

    def test_current_packet_passes(self):
        self.assertEqual(audit(self.root), [])

    def test_wrong_headword_binding_fails(self):
        data = self.packet()
        data["entries"][0]["headword"] = "tributee"
        self.save(data)
        self.assertTrue(any("headword/POS/level/disposition mismatch" in e for e in audit(self.root)))

    def test_publisher_cefr_conflict_cannot_be_relabelled_c1(self):
        data = self.packet()
        data["entries"][0]["source_evidence"][0]["cefr_label"] = "C1"
        self.save(data)
        self.assertTrue(any("exact-sense CEFR label/scope mismatch" in e for e in audit(self.root)))

    def test_unlabelled_word_cannot_be_given_a_made_up_level(self):
        data = self.packet()
        data["entries"][1]["source_evidence"][0]["cefr_label"] = "C1"
        self.save(data)
        self.assertTrue(any("exact-sense CEFR label/scope mismatch" in e for e in audit(self.root)))

    def test_source_pos_mismatch_fails(self):
        data = self.packet()
        data["entries"][2]["source_evidence"][0]["exact_part_of_speech"] = "adjective"
        self.save(data)
        self.assertTrue(any("source headword/POS" in e for e in audit(self.root)))

    def test_wrong_cefr_disposition_fails(self):
        data = self.packet()
        data["entries"][4]["cefr_disposition"] = "CONFLICT_C1_VS_C2"
        self.save(data)
        self.assertTrue(any("headword/POS/level/disposition mismatch" in e for e in audit(self.root)))

    def test_editorial_hold_cannot_be_cleared(self):
        data = self.packet()
        data["entries"][0]["editorial_hold"] = False
        self.save(data)
        self.assertTrue(any("research row must remain held" in e for e in audit(self.root)))

    def test_packet_cannot_claim_approval(self):
        data = self.packet()
        data["approval"] = True
        self.save(data)
        self.assertTrue(any("cannot claim independent review or approval" in e for e in audit(self.root)))

    def test_shortlist_blob_change_fails(self):
        path = self.root / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
        path.write_text(path.read_text(encoding="utf-8") + " ", encoding="utf-8")
        self.assertTrue(any("shortlist_blob_sha" in e for e in audit(self.root)))

    def test_review_task_blob_change_fails(self):
        path = self.root / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
        path.write_text(path.read_text(encoding="utf-8") + " ", encoding="utf-8")
        self.assertTrue(any("review_tasks_blob_sha" in e for e in audit(self.root)))

    def test_source_batch_blob_change_fails(self):
        path = self.root / "draft/A2-C1-EDITORIAL-STARTER.json"
        path.write_text(path.read_text(encoding="utf-8") + " ", encoding="utf-8")
        self.assertTrue(any("source_batch_blob_sha" in e for e in audit(self.root)))

    def test_invalid_source_url_fails(self):
        data = self.packet()
        data["entries"][0]["source_evidence"][0]["url"] = "http://example.com"
        self.save(data)
        self.assertTrue(any("invalid source URL" in e for e in audit(self.root)))

    def test_editorial_review_cannot_be_marked_approved(self):
        data = self.packet()
        data["entries"][0]["editorial_notes"]["myanmar_review"] = "APPROVED"
        self.save(data)
        self.assertTrue(any("editorial suggestions cannot be marked independently reviewed" in e for e in audit(self.root)))

    def test_missing_source_url_in_note_fails(self):
        note = self.root / FILES[1]
        note.write_text(note.read_text(encoding="utf-8").replace("https://dictionary.cambridge.org/us/dictionary/english/tribute", "https://example.com"), encoding="utf-8")
        self.assertTrue(any("source URL is absent" in e for e in audit(self.root)))

    def test_malformed_editorial_notes_fail_closed(self):
        data = self.packet()
        data["entries"][0]["editorial_notes"] = None
        self.save(data)
        self.assertTrue(any("editorial notes must be an object" in e for e in audit(self.root)))

if __name__ == "__main__":
    unittest.main(verbosity=2)
