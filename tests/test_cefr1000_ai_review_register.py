#!/usr/bin/env python3
"""Adversarial tests for the source-bound CEFR-1000 AI review register."""
from __future__ import annotations
import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "qa"))
from validate_cefr1000_ai_review_register import (
    A1_PACKET_PATH, DIMENSIONS, PACKET_PATH, REGISTER_PATH, SHORTLIST_PATH,
    SOURCE_REGISTER_PATH, TASKS_PATH, read, validate_data
)

class AIReviewRegisterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shortlist = read(SHORTLIST_PATH)
        cls.tasks = read(TASKS_PATH)
        cls.source_register = read(SOURCE_REGISTER_PATH)
        cls.packet = read(PACKET_PATH)
        cls.a1_packet = read(A1_PACKET_PATH)
        cls.register = read(REGISTER_PATH)

    def fresh(self):
        return tuple(copy.deepcopy(value) for value in (
            self.shortlist, self.tasks, self.source_register, self.packet,
            self.register, self.a1_packet
        ))

    def errors(self, values):
        s, t, sr, p, r, a1 = values
        return validate_data(s, t, sr, p, r, a1)

    def test_register_is_valid_and_not_release_ready(self):
        self.assertEqual(self.errors(self.fresh()), [])

    def test_exactly_200_entries_per_level(self):
        s, t, sr, p, r, a1 = self.fresh()
        for level in ("A1", "A2", "B1", "B2", "C1"):
            self.assertEqual(sum(x["level"] == level for x in s["entries"]), 200)
            self.assertEqual(sum(x["level"] == level for x in r["entries"]), 200)

    def test_twenty_records_are_ai_reviewed_across_a1_and_b2(self):
        _, _, _, _, r, _ = self.fresh()
        reviewed = [x for x in r["entries"] if x["ai_review_status"] != "PENDING_AI_REVIEW"]
        self.assertEqual(len(reviewed), 20)
        self.assertEqual(sum(x["level"] == "A1" for x in reviewed), 10)
        self.assertEqual(sum(x["level"] == "B2" for x in reviewed), 10)
        self.assertTrue(all(x["ai_review_status"] == "AI_REVIEWED_HOLD" for x in reviewed))

    def test_a1_review_rows_are_bound_to_the_a1_common_verb_packet(self):
        _, _, _, _, r, a1 = self.fresh()
        packet_ids = {x["task_id"] for x in a1["records"]}
        rows = [x for x in r["entries"] if x["level"] == "A1" and x["ai_review"] is not None]
        self.assertEqual({x["task_id"] for x in rows}, packet_ids)
        self.assertTrue(all(x["ai_review"]["source_packet_path"].endswith("A1-COMMON-VERB-EXACT-SENSE-TRIAGE.json") for x in rows))

    def test_ai_cannot_claim_independent_review(self):
        values = self.fresh()
        row = next(x for x in values[4]["entries"] if x["ai_review"] is not None)
        row["ai_review"]["independent_review"] = True
        self.assertTrue(self.errors(values))

    def test_ai_cannot_claim_human_signoff_or_approval(self):
        values = self.fresh()
        row = next(x for x in values[4]["entries"] if x["ai_review"] is not None)
        row["ai_review"]["human_signoff"] = True
        row["ai_review"]["approval"] = True
        self.assertTrue(self.errors(values))

    def test_ai_cannot_claim_release_eligibility(self):
        values = self.fresh()
        row = next(x for x in values[4]["entries"] if x["ai_review"] is not None)
        row["ai_review"]["release_eligible"] = True
        self.assertTrue(self.errors(values))

    def test_human_review_task_fields_stay_pending(self):
        values = self.fresh()
        task = next(x for x in values[1]["tasks"] if x["task_id"] == "CEFR1000-A1-0031")
        task["reviewer_identity"] = "invented"
        self.assertTrue(self.errors(values))

    def test_shortlist_snapshot_tampering_fails(self):
        values = self.fresh()
        row = next(x for x in values[4]["entries"] if x["task_id"] == "CEFR1000-A1-0031")
        row["input_snapshot"]["example_sentence"] = "Changed."
        self.assertTrue(self.errors(values))

    def test_pending_row_cannot_contain_an_ai_review(self):
        values = self.fresh()
        row = next(x for x in values[4]["entries"] if x["ai_review"] is None)
        row["ai_review"] = {"overall_verdict":"PASS"}
        self.assertTrue(self.errors(values))

    def test_missing_task_row_fails(self):
        values = self.fresh()
        values[4]["entries"].pop()
        self.assertTrue(self.errors(values))

    def test_missing_ai_dimension_fails(self):
        values = self.fresh()
        row = next(x for x in values[4]["entries"] if x["ai_review"] is not None)
        del row["ai_review"]["dimensions"][DIMENSIONS[0]]
        self.assertTrue(self.errors(values))

    def test_source_packet_binding_fails_when_changed(self):
        values = self.fresh()
        row = next(x for x in values[4]["entries"] if x["task_id"] == "CEFR1000-A1-0031")
        row["ai_review"]["source_packet_blob_sha"] = "0" * 40
        self.assertTrue(self.errors(values))

    def test_a1_packet_observation_tampering_fails(self):
        values = self.fresh()
        values[5]["records"][0]["source_observations"][0]["cefr_label"] = "C2"
        self.assertTrue(self.errors(values))

    def test_a1_packet_path_is_frozen(self):
        values = self.fresh()
        values[4]["frozen_inputs"]["a1_common_verb_packet_path"] = "draft/other-packet.json"
        self.assertTrue(self.errors(values))

    def test_release_flags_remain_false(self):
        s, t, sr, p, r, a1 = self.fresh()
        entry = next(x for x in s["entries"] if x["word"] == "motor" and x["level"] == "B2")
        self.assertIs(entry["release_approved"], False)
        self.assertIs(entry["editorial_hold"], True)

if __name__ == "__main__":
    unittest.main(verbosity=2)
