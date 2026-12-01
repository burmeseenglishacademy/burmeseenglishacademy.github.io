"""Adversarial tests for the C1 obfuscate author-side source packet."""
from __future__ import annotations
import copy
import json
import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools.audit_cefr1000_c1_obfuscate import (
    audit, validate_data, SHORTLIST, TASKS, PACKET, NOTE, SHORTLIST_SHA,
    TASKS_SHA, SOURCE_BLOB, EXPECTED_SOURCES
)


class C1ObfuscateEvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shortlist = json.loads((ROOT / SHORTLIST).read_text(encoding="utf-8"))
        cls.tasks = json.loads((ROOT / TASKS).read_text(encoding="utf-8"))
        cls.packet = json.loads((ROOT / PACKET).read_text(encoding="utf-8"))
        cls.note = (ROOT / NOTE).read_text(encoding="utf-8")

    def fresh(self):
        return (copy.deepcopy(self.shortlist), copy.deepcopy(self.tasks),
                copy.deepcopy(self.packet), self.note)

    def validate(self, shortlist=None, tasks=None, packet=None, note=None,
                 shortlist_sha=SHORTLIST_SHA, tasks_sha=TASKS_SHA):
        return validate_data(
            self.shortlist if shortlist is None else shortlist,
            self.tasks if tasks is None else tasks,
            self.packet if packet is None else packet,
            self.note if note is None else note,
            shortlist_sha, tasks_sha
        )

    def test_baseline_author_side_packet_passes(self):
        self.assertEqual(audit(), [])

    def test_invented_cefr_label_fails(self):
        shortlist, tasks, packet, note = self.fresh()
        packet["entries"][0]["source_evidence"][0]["cefr_label"] = "C1"
        self.assertTrue(any("exact-sense/CEFR/access provenance" in x
                            for x in self.validate(shortlist, tasks, packet, note)))

    def test_source_url_tampering_fails(self):
        shortlist, tasks, packet, note = self.fresh()
        packet["entries"][0]["source_evidence"][0]["url"] = "https://example.org/obfuscate"
        self.assertTrue(self.validate(shortlist, tasks, packet, note))

    def test_direct_page_open_cannot_be_forged(self):
        shortlist, tasks, packet, note = self.fresh()
        packet["entries"][0]["source_evidence"][0]["direct_page_opened"] = True
        self.assertTrue(self.validate(shortlist, tasks, packet, note))

    def test_independent_approval_cannot_be_forged(self):
        shortlist, tasks, packet, note = self.fresh()
        packet["approval"] = True
        self.assertTrue(self.validate(shortlist, tasks, packet, note))

    def test_task_approval_cannot_be_forged(self):
        shortlist, tasks, packet, note = self.fresh()
        next(x for x in tasks["tasks"] if x["task_id"] == "CEFR1000-C1-0991")["approval"] = True
        self.assertTrue(self.validate(shortlist, tasks, packet, note))

    def test_editorial_hold_cannot_be_removed(self):
        shortlist, tasks, packet, note = self.fresh()
        next(x for x in shortlist["entries"] if x["word"] == "obfuscate")["editorial_hold"] = False
        self.assertTrue(self.validate(shortlist, tasks, packet, note))

    def test_frozen_example_cannot_be_changed(self):
        shortlist, tasks, packet, note = self.fresh()
        packet["entries"][0]["shortlist_snapshot"]["example_sentence"] = "New example."
        self.assertTrue(self.validate(shortlist, tasks, packet, note))

    def test_wordnet_cannot_supply_cefr(self):
        shortlist, tasks, packet, note = self.fresh()
        packet["entries"][0]["wordnet_and_named_entity_provenance"]["wordnet_derived_cefr"] = True
        self.assertTrue(self.validate(shortlist, tasks, packet, note))

    def test_task_source_pointer_and_date_are_frozen(self):
        shortlist, tasks, packet, note = self.fresh()
        next(x for x in tasks["tasks"] if x["task_id"] == "CEFR1000-C1-0991")["source_observed_on"] = "2026-12-01"
        self.assertTrue(self.validate(shortlist, tasks, packet, note))

    def test_missing_note_source_url_fails(self):
        shortlist, tasks, packet, note = self.fresh()
        note = note.replace("https://dictionary.cambridge.org/us/dictionary/english/obfuscate", "")
        self.assertTrue(self.validate(shortlist, tasks, packet, note))

    def test_historical_review_task_snapshot_pin_is_frozen(self):
        shortlist, tasks, packet, note = self.fresh()
        packet["review_tasks_blob_sha"] = "0" * 40
        self.assertTrue(self.validate(shortlist, tasks, packet, note))


if __name__ == "__main__":
    unittest.main(verbosity=2)
