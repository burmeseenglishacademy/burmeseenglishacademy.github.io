#!/usr/bin/env python3
"""Adversarial tests for the C1 second-pass author-side evidence packet."""
from __future__ import annotations

import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "qa"))
from audit_cefr1000_c1_second_pass import (
    PACKET_PATH, SHORTLIST_PATH, TASKS_PATH, read_json, validate_data,
)


class C1SecondPassResearchTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shortlist = read_json(SHORTLIST_PATH)
        cls.tasks = read_json(TASKS_PATH)
        cls.packet = read_json(PACKET_PATH)

    def fresh(self):
        return (copy.deepcopy(self.shortlist), copy.deepcopy(self.tasks),
                copy.deepcopy(self.packet))

    def test_frozen_packet_is_valid_and_unapproved(self):
        errors = validate_data(*self.fresh())
        self.assertEqual(errors, [])

    def test_fabricated_independent_signoff_is_rejected(self):
        shortlist, tasks, packet = self.fresh()
        packet["records"][0]["independent_signoff"] = True
        self.assertTrue(any("independent signoff" in x for x in validate_data(shortlist, tasks, packet)))

    def test_fabricated_reviewer_identity_is_rejected(self):
        shortlist, tasks, packet = self.fresh()
        packet["records"][0]["independent_reviewer"] = "invented-reviewer"
        self.assertTrue(any("no independent reviewer" in x for x in validate_data(shortlist, tasks, packet)))

    def test_release_approval_cannot_be_set_by_research_packet(self):
        shortlist, tasks, packet = self.fresh()
        packet["records"][0]["release_approval"] = True
        self.assertTrue(any("editorial hold / release approval" in x for x in validate_data(shortlist, tasks, packet)))

    def test_task_id_cannot_be_swapped(self):
        shortlist, tasks, packet = self.fresh()
        packet["records"][0]["task_id"] = packet["records"][1]["task_id"]
        self.assertTrue(any("duplicate task id" in x for x in validate_data(shortlist, tasks, packet)))

    def test_shortlist_source_blob_cannot_be_rewritten(self):
        shortlist, tasks, packet = self.fresh()
        packet["records"][0]["shortlist_source"]["source_blob_sha"] = "0" * 40
        self.assertTrue(any("shortlist source pointer" in x for x in validate_data(shortlist, tasks, packet)))

    def test_publisher_url_is_required(self):
        shortlist, tasks, packet = self.fresh()
        packet["records"][0]["source_observations"][0]["source_url"] = "http://example.invalid"
        self.assertTrue(any("invalid publisher URL" in x for x in validate_data(shortlist, tasks, packet)))

    def test_missing_observation_date_is_rejected(self):
        shortlist, tasks, packet = self.fresh()
        packet["records"][0]["source_observed_on"] = None
        self.assertTrue(any("missing observation date" in x for x in validate_data(shortlist, tasks, packet)))

    def test_c1_candidate_level_cannot_be_relabelled(self):
        shortlist, tasks, packet = self.fresh()
        packet["records"][0]["candidate_level"] = "B2"
        self.assertTrue(any("candidate level must remain C1" in x for x in validate_data(shortlist, tasks, packet)))

    def test_review_task_must_remain_pending(self):
        shortlist, tasks, packet = self.fresh()
        task_id = packet["records"][0]["task_id"]
        next(x for x in tasks["tasks"] if x["task_id"] == task_id)["review_status"] = "APPROVED"
        self.assertTrue(any("not pending independent review" in x for x in validate_data(shortlist, tasks, packet)))

    def test_frozen_shortlist_approval_flag_must_remain_false(self):
        shortlist, tasks, packet = self.fresh()
        headword = packet["records"][0]["headword"]
        entry = next(x for x in shortlist["entries"] if x["level"] == "C1" and x["word"] == headword)
        entry["release_approved"] = True
        self.assertTrue(any("release_approved is not false" in x for x in validate_data(shortlist, tasks, packet)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
