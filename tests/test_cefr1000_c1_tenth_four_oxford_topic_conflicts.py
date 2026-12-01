#!/usr/bin/env python3
"""Adversarial tests for the C1 tenth four-word source-research packet audit."""
from pathlib import Path
import json
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from audit_cefr1000_c1_tenth_four_oxford_topic_conflicts import audit

FILES = (
    "draft/CEFR-1000-EVIDENCE-2026-11-30-C1-TENTH-4-OXFORD-TOPIC-C2-CONFLICTS.json",
    "draft/CEFR-1000-EVIDENCE-2026-11-30-C1-TENTH-4-OXFORD-TOPIC-C2-CONFLICTS.md",
    "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json",
    "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json",
    "draft/A2-C1-SOURCE-RECOVERY-EDITORIAL-BATCH59.json",
)

class C1SourcePacketTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for rel in FILES:
            target = self.root / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / rel, target)

    def packet(self):
        p = self.root / FILES[0]
        return json.loads(p.read_text(encoding="utf-8"))

    def save(self, data):
        (self.root / FILES[0]).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def test_current_packet_passes(self):
        self.assertEqual(audit(self.root), [])

    def test_wrong_headword_binding_fails(self):
        data = self.packet()
        data["entries"][0]["headword"] = "abusive"
        self.save(data)
        self.assertTrue(any("headword/POS/level/disposition mismatch" in e for e in audit(self.root)))

    def test_source_pos_mismatch_fails(self):
        data = self.packet()
        data["entries"][1]["source_evidence"][0]["exact_part_of_speech"] = "noun"
        self.save(data)
        self.assertTrue(any("source headword/POS" in e for e in audit(self.root)))

    def test_c2_conflict_requires_exact_topic_label(self):
        data = self.packet()
        topic = next(s for s in data["entries"][1]["source_evidence"] if s["source_role"] == "OXFORD_TOPIC_CEFR")
        topic["cefr_label"] = "C1"
        self.save(data)
        self.assertTrue(any("expected exact-word Oxford topic C2" in e for e in audit(self.root)))

    def test_adulatory_c1_cannot_transfer_to_adulation_noun(self):
        data = self.packet()
        data["entries"][2]["related_form_evidence"]["transfer_allowed"] = True
        self.save(data)
        self.assertTrue(any("non-transferable" in e for e in audit(self.root)))

    def test_secondary_c1_label_cannot_be_called_publisher_evidence(self):
        data = self.packet()
        secondary = next(s for s in data["entries"][0]["source_evidence"] if s["source_role"] == "SECONDARY_CURATED_LEVEL_LIST")
        secondary["publisher_source"] = True
        self.save(data)
        self.assertTrue(any("secondary list must not be represented" in e for e in audit(self.root)))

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

    def test_source_batch_blob_change_fails(self):
        path = self.root / "draft/A2-C1-SOURCE-RECOVERY-EDITORIAL-BATCH59.json"
        path.write_text(path.read_text(encoding="utf-8") + " ", encoding="utf-8")
        self.assertTrue(any("source_batch_blob_sha" in e for e in audit(self.root)))

    def test_append_only_task_metadata_does_not_break_frozen_packet(self):
        path = self.root / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["tasks"][0]["author_side_research_note"] = "Later author-side note; not a review."
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\\n", encoding="utf-8")
        self.assertEqual(audit(self.root), [])

    def test_referenced_task_identity_still_fails_closed(self):
        path = self.root / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        task = next(row for row in data["tasks"] if row["task_id"] == "CEFR1000-C1-0996")
        task["headword"] = "forged-headword"
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\\n", encoding="utf-8")
        self.assertTrue(any("task headword" in e for e in audit(self.root)))

    def test_invalid_source_url_fails(self):
        data = self.packet()
        data["entries"][0]["source_evidence"][0]["url"] = "http://example.com"
        self.save(data)
        self.assertTrue(any("invalid source URL" in e for e in audit(self.root)))

if __name__ == "__main__":
    unittest.main(verbosity=2)
