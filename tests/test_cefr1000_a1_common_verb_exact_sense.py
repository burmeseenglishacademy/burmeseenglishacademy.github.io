#!/usr/bin/env python3
"""Adversarial tests for A1 CEFR-1000 common-verb evidence integrity."""
from __future__ import annotations

import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "qa"))
from audit_cefr1000_a1_common_verb_exact_sense import (
    EXPECTED, PACKET_PATH, SHORTLIST_PATH, TASKS_PATH, read_json, validate_data,
)


class A1CommonVerbExactSenseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shortlist = read_json(SHORTLIST_PATH)
        cls.tasks = read_json(TASKS_PATH)
        cls.packet = read_json(PACKET_PATH)

    def fresh(self):
        return copy.deepcopy(self.shortlist), copy.deepcopy(self.tasks), copy.deepcopy(self.packet)

    def test_packet_valid_and_unapproved(self):
        self.assertEqual(validate_data(*self.fresh()), [])

    def test_exact_ten_expected_a1_verbs(self):
        _, _, packet = self.fresh()
        self.assertEqual({r["headword"] for r in packet["records"]}, set(EXPECTED))
        self.assertEqual(len(packet["records"]), 10)

    def test_all_ten_have_cambridge_a1_exact_sense(self):
        _, _, packet = self.fresh()
        for record in packet["records"]:
            obs = record["source_observations"][0]
            self.assertEqual((obs["cefr_label"], obs["label_scope"]), ("A1", "EXACT_SENSE_CEFR"))

    def test_direct_page_access_is_not_fabricated(self):
        _, _, packet = self.fresh()
        for record in packet["records"]:
            self.assertEqual(record["source_observations"][0]["direct_page_access"], "NOT_CONFIRMED_HTTP_403")

    def test_all_observations_have_date(self):
        _, _, packet = self.fresh()
        for record in packet["records"]:
            self.assertEqual(record["source_observations"][0]["observed_on"], "2026-12-02")

    def test_work_definition_overbreadth_is_flagged(self):
        _, _, packet = self.fresh()
        work = next(r for r in packet["records"] if r["headword"] == "work")
        self.assertTrue(any("broader effort/activity sense" in x for x in work["cross_level_and_sense_risks"]))

    def test_know_understanding_overbreadth_is_flagged(self):
        _, _, packet = self.fresh()
        know = next(r for r in packet["records"] if r["headword"] == "know")
        self.assertTrue(any("information sense" in x for x in know["cross_level_and_sense_risks"]))

    def test_have_myanmar_ownership_register_is_flagged(self):
        _, _, packet = self.fresh()
        have = next(r for r in packet["records"] if r["headword"] == "have")
        self.assertIn("ပိုင်ဆိုင်သည်", have["myanmar_qa"]["observation"])

    def test_see_eye_and_meet_senses_are_distinguished(self):
        _, _, packet = self.fresh()
        see = next(r for r in packet["records"] if r["headword"] == "see")
        self.assertTrue(any("meet/visit" in x for x in see["cross_level_and_sense_risks"]))

    def test_like_would_like_and_preposition_are_distinguished(self):
        _, _, packet = self.fresh()
        like = next(r for r in packet["records"] if r["headword"] == "like")
        self.assertTrue(any("would like" in x for x in like["cross_level_and_sense_risks"]))
        self.assertTrue(any("B1" in x for x in like["cross_level_and_sense_risks"]))

    def test_love_a2_would_love_is_distinguished(self):
        _, _, packet = self.fresh()
        love = next(r for r in packet["records"] if r["headword"] == "love")
        self.assertTrue(any("A2" in x for x in love["cross_level_and_sense_risks"]))

    def test_read_homograph_pronunciation_is_flagged(self):
        _, _, packet = self.fresh()
        read = next(r for r in packet["records"] if r["headword"] == "read")
        self.assertTrue(any("/riːd/" in x and "/red/" in x for x in read["cross_level_and_sense_risks"]))

    def test_shortlist_snapshot_tampering_rejected(self):
        s, t, p = self.fresh()
        p["records"][0]["shortlist_snapshot"]["example_sentence"] = "Invented sentence."
        self.assertTrue(validate_data(s, t, p))

    def test_fabricated_independent_reviewer_rejected(self):
        s, t, p = self.fresh()
        p["records"][0]["independent_reviewer"] = "invented reviewer"
        self.assertTrue(validate_data(s, t, p))

    def test_fabricated_independent_signoff_rejected(self):
        s, t, p = self.fresh()
        p["records"][0]["independent_signoff"] = True
        self.assertTrue(validate_data(s, t, p))

    def test_fabricated_release_approval_rejected(self):
        s, t, p = self.fresh()
        p["records"][0]["release_approval"] = True
        self.assertTrue(validate_data(s, t, p))

    def test_task_approval_or_reviewer_identity_rejected(self):
        s, t, p = self.fresh()
        task = next(x for x in t["tasks"] if x["task_id"] == "CEFR1000-A1-0031")
        task["reviewer_identity"] = "invented"
        self.assertTrue(validate_data(s, t, p))

    def test_review_dimension_self_approval_rejected(self):
        s, t, p = self.fresh()
        task = next(x for x in t["tasks"] if x["task_id"] == "CEFR1000-A1-0048")
        task["exact_sense_cefr_review"] = "APPROVED"
        self.assertTrue(validate_data(s, t, p))

    def test_missing_source_url_rejected(self):
        s, t, p = self.fresh()
        task = next(x for x in t["tasks"] if x["task_id"] == "CEFR1000-A1-0050")
        task["source_evidence_urls"] = []
        self.assertTrue(validate_data(s, t, p))

    def test_wrong_observation_date_rejected(self):
        s, t, p = self.fresh()
        task = next(x for x in t["tasks"] if x["task_id"] == "CEFR1000-A1-0053")
        task["source_observed_on"] = "2026-12-01"
        self.assertTrue(validate_data(s, t, p))

    def test_non_official_source_host_rejected(self):
        s, t, p = self.fresh()
        p["records"][0]["source_observations"][0]["source_url"] = "https://example.org/fake"
        self.assertTrue(validate_data(s, t, p))

    def test_wrong_cefr_label_rejected(self):
        s, t, p = self.fresh()
        p["records"][0]["source_observations"][0]["cefr_label"] = "B1"
        self.assertTrue(validate_data(s, t, p))

    def test_headword_pos_listing_cannot_be_misrepresented_as_exact_sense(self):
        s, t, p = self.fresh()
        p["records"][0]["source_observations"][0]["label_scope"] = "HEADWORD_POS_ONLY"
        self.assertTrue(validate_data(s, t, p))

    def test_direct_page_access_cannot_be_promoted_without_evidence(self):
        s, t, p = self.fresh()
        p["records"][0]["source_observations"][0]["direct_page_access"] = "CONFIRMED"
        self.assertTrue(validate_data(s, t, p))

    def test_wordnet_mapping_cannot_be_claimed(self):
        s, t, p = self.fresh()
        p["legacy_wordnet_context"]["headword_synset_mapping_performed"] = True
        self.assertTrue(validate_data(s, t, p))

    def test_named_entity_screening_cannot_be_claimed_complete(self):
        s, t, p = self.fresh()
        p["named_entity_screening"]["status"] = "COMPLETE"
        self.assertTrue(validate_data(s, t, p))

    def test_partial_cross_level_screen_cannot_be_claimed_project_wide(self):
        s, t, p = self.fresh()
        p["cross_level_conflict_screening"]["status"] = "COMPLETE"
        self.assertTrue(validate_data(s, t, p))

    def test_shortlist_hold_removal_rejected(self):
        s, t, p = self.fresh()
        entry = next(x for x in s["entries"] if x["word"] == "read" and x["level"] == "A1")
        entry["editorial_hold"] = False
        self.assertTrue(validate_data(s, t, p))

    def test_task_linkage_tampering_rejected(self):
        s, t, p = self.fresh()
        task = next(x for x in t["tasks"] if x["task_id"] == "CEFR1000-A1-0046")
        task["headword"] = "look"
        self.assertTrue(validate_data(s, t, p))

    def test_wrong_part_of_speech_rejected(self):
        s, t, p = self.fresh()
        p["records"][0]["part_of_speech"] = "noun"
        self.assertTrue(validate_data(s, t, p))

    def test_missing_source_extract_rejected(self):
        s, t, p = self.fresh()
        p["records"][0]["source_observations"][0]["search_extract"] = ""
        self.assertTrue(validate_data(s, t, p))

    def test_shortlist_global_deduplication_remains_required(self):
        s, t, p = self.fresh()
        s["entries"][1]["word"] = s["entries"][0]["word"]
        self.assertTrue(validate_data(s, t, p))


if __name__ == "__main__":
    unittest.main(verbosity=2)
