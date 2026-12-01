"""Adversarial tests for the C1 misconstrue author-side source packet."""
from __future__ import annotations
import copy
import json
import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools.audit_cefr1000_c1_misconstrue import (
    audit, validate_data, blob_sha, SHORTLIST, TASKS, SOURCE_BATCH, PACKET, NOTE,
    SHORTLIST_SHA, TASKS_SHA, SOURCE_BLOB
)


class C1MisconstrueEvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shortlist = json.loads((ROOT / SHORTLIST).read_text(encoding="utf-8"))
        cls.tasks = json.loads((ROOT / TASKS).read_text(encoding="utf-8"))
        cls.source = json.loads((ROOT / SOURCE_BATCH).read_text(encoding="utf-8"))
        cls.packet = json.loads((ROOT / PACKET).read_text(encoding="utf-8"))
        cls.note = (ROOT / NOTE).read_text(encoding="utf-8")

    def fresh(self):
        return (copy.deepcopy(self.shortlist), copy.deepcopy(self.tasks),
                copy.deepcopy(self.source), copy.deepcopy(self.packet), self.note)

    def validate(self, shortlist=None, tasks=None, source=None, packet=None, note=None,
                 shortlist_sha=SHORTLIST_SHA, tasks_sha=TASKS_SHA, source_sha=SOURCE_BLOB):
        return validate_data(
            self.shortlist if shortlist is None else shortlist,
            self.tasks if tasks is None else tasks,
            self.source if source is None else source,
            self.packet if packet is None else packet,
            self.note if note is None else note,
            shortlist_sha, tasks_sha, source_sha
        )

    def test_baseline_author_side_packet_passes(self):
        self.assertEqual(audit(), [])

    def test_git_blob_hash_uses_the_repository_nul_separator(self):
        raw = (ROOT / SHORTLIST).read_bytes()
        self.assertEqual(blob_sha(raw), SHORTLIST_SHA)

    def test_oxford_b2_word_list_tag_cannot_be_changed_to_c1(self):
        shortlist, tasks, source, packet, note = self.fresh()
        packet["entries"][0]["source_evidence"][0]["cefr_label"] = "C1"
        self.assertTrue(self.validate(shortlist, tasks, source, packet, note))

    def test_intermediate_english_cannot_be_mapped_to_cefr(self):
        shortlist, tasks, source, packet, note = self.fresh()
        packet["entries"][0]["source_evidence"][2]["cefr_label"] = "B2"
        self.assertTrue(self.validate(shortlist, tasks, source, packet, note))

    def test_cambridge_403_cannot_be_claimed_as_direct_page_access(self):
        shortlist, tasks, source, packet, note = self.fresh()
        packet["entries"][0]["source_evidence"][1]["direct_page_opened"] = True
        self.assertTrue(self.validate(shortlist, tasks, source, packet, note))

    def test_forged_task_approval_fails(self):
        shortlist, tasks, source, packet, note = self.fresh()
        tasks["tasks"] = copy.deepcopy(tasks["tasks"])
        next(row for row in tasks["tasks"] if row["task_id"] == "CEFR1000-C1-0990")["approval"] = True
        self.assertTrue(self.validate(shortlist, tasks, source, packet, note))

    def test_forged_reviewer_identity_fails(self):
        shortlist, tasks, source, packet, note = self.fresh()
        tasks["tasks"] = copy.deepcopy(tasks["tasks"])
        next(row for row in tasks["tasks"] if row["task_id"] == "CEFR1000-C1-0990")["reviewer_identity"] = "invented reviewer"
        self.assertTrue(self.validate(shortlist, tasks, source, packet, note))

    def test_task_source_pointer_is_not_silently_rewritten(self):
        shortlist, tasks, source, packet, note = self.fresh()
        tasks["tasks"] = copy.deepcopy(tasks["tasks"])
        next(row for row in tasks["tasks"] if row["task_id"] == "CEFR1000-C1-0990")["source_evidence_urls"] = [
            "https://www.oxfordlearnersdictionaries.com/definition/english/misconstrue"
        ]
        self.assertTrue(self.validate(shortlist, tasks, source, packet, note))

    def test_changed_example_snapshot_fails(self):
        shortlist, tasks, source, packet, note = self.fresh()
        packet["entries"][0]["shortlist_snapshot"]["example_sentence"] = "Changed example."
        self.assertTrue(self.validate(shortlist, tasks, source, packet, note))

    def test_wrong_oxford_line_locator_fails(self):
        shortlist, tasks, source, packet, note = self.fresh()
        packet["entries"][0]["source_evidence"][0]["direct_page_line_end"] = 150
        self.assertTrue(self.validate(shortlist, tasks, source, packet, note))

    def test_wordnet_cannot_supply_cefr(self):
        shortlist, tasks, source, packet, note = self.fresh()
        packet["entries"][0]["wordnet_and_named_entity_provenance"]["wordnet_derived_cefr"] = True
        self.assertTrue(self.validate(shortlist, tasks, source, packet, note))

    def test_review_status_and_hold_cannot_be_changed(self):
        shortlist, tasks, source, packet, note = self.fresh()
        tasks["tasks"] = copy.deepcopy(tasks["tasks"])
        next(row for row in tasks["tasks"] if row["task_id"] == "CEFR1000-C1-0990")["review_status"] = "APPROVED"
        self.assertTrue(self.validate(shortlist, tasks, source, packet, note))

    def test_missing_publisher_url_in_note_fails(self):
        shortlist, tasks, source, packet, note = self.fresh()
        note = note.replace("https://www.oxfordlearnersdictionaries.com/definition/english/misconstrue", "")
        self.assertTrue(self.validate(shortlist, tasks, source, packet, note))

    def test_historical_task_snapshot_pin_is_checked(self):
        shortlist, tasks, source, packet, note = self.fresh()
        packet["review_tasks_blob_sha"] = "0" * 40
        self.assertTrue(self.validate(shortlist, tasks, source, packet, note))

    def test_source_blob_pin_is_checked(self):
        self.assertTrue(self.validate(source_sha="0" * 40))


if __name__ == "__main__":
    unittest.main(verbosity=2)
