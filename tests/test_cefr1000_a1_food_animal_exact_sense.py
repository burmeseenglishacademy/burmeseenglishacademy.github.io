#!/usr/bin/env python3
"""Adversarial tests for A1 CEFR-1000 exact-sense evidence integrity."""
from __future__ import annotations
import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "qa"))
from audit_cefr1000_a1_food_animal_exact_sense import (
    EXPECTED, PACKET_PATH, SHORTLIST_PATH, TASKS_PATH, read, validate_data,
)

class A1FoodAnimalExactSenseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shortlist = read(SHORTLIST_PATH)
        cls.tasks = read(TASKS_PATH)
        cls.packet = read(PACKET_PATH)

    def fresh(self):
        return copy.deepcopy(self.shortlist), copy.deepcopy(self.tasks), copy.deepcopy(self.packet)

    def test_packet_valid_and_unapproved(self):
        self.assertEqual(validate_data(*self.fresh()), [])

    def test_exact_ten_expected_a1_nouns(self):
        _, _, packet = self.fresh()
        self.assertEqual({r["headword"] for r in packet["records"]}, set(EXPECTED))
        self.assertEqual(len(packet["records"]), 10)

    def test_all_ten_have_cambridge_a1_exact_sense(self):
        _, _, packet = self.fresh()
        for record in packet["records"]:
            self.assertTrue(any(o["publisher"] == "Cambridge University Press" and o["cefr_label"] == "A1" and o["label_scope"] == "EXACT_SENSE_CEFR" for o in record["source_observations"]))

    def test_all_ten_have_oxford_a1_pos_corroboration(self):
        _, _, packet = self.fresh()
        for record in packet["records"]:
            self.assertTrue(any(o["publisher"] == "Oxford University Press" and o["cefr_label"] == "A1" and o["label_scope"] == "HEADWORD_POS_ONLY" for o in record["source_observations"]))

    def test_oxford_pdf_is_directly_opened_only_as_pos_evidence(self):
        _, _, packet = self.fresh()
        for record in packet["records"]:
            ox = next(o for o in record["source_observations"] if o["publisher"] == "Oxford University Press")
            self.assertEqual(ox["direct_page_access"], "CONFIRMED")
            self.assertEqual(ox["sense_alignment"], "HEADWORD_POS_CORROBORATION_NOT_EXACT_SENSE_PROOF")

    def test_cambridge_direct_access_is_not_fabricated(self):
        _, _, packet = self.fresh()
        for record in packet["records"]:
            cam = next(o for o in record["source_observations"] if o["publisher"] == "Cambridge University Press")
            self.assertEqual(cam["direct_page_access"], "NOT_CONFIRMED")

    def test_egg_b2_biological_sense_is_distinct_from_a1_food(self):
        _, _, packet = self.fresh()
        egg = next(r for r in packet["records"] if r["headword"] == "egg")
        self.assertTrue(any("B2" in risk and "biological" in risk for risk in egg["unresolved_risks"]))

    def test_fish_verb_b1_is_not_promoted_into_a1_noun(self):
        _, _, packet = self.fresh()
        fish = next(r for r in packet["records"] if r["headword"] == "fish")
        self.assertTrue(any("B1 verb" in risk for risk in fish["unresolved_risks"]))

    def test_cow_myanmar_gender_precision_is_flagged(self):
        _, _, packet = self.fresh()
        cow = next(r for r in packet["records"] if r["headword"] == "cow")
        self.assertIn("နွားမ", cow["myanmar_qa"]["observation"])

    def test_rice_raw_and_cooked_meanings_are_distinguished(self):
        _, _, packet = self.fresh()
        rice = next(r for r in packet["records"] if r["headword"] == "rice")
        self.assertIn("ဆန်", rice["myanmar_qa"]["observation"])
        self.assertIn("ထမင်း", rice["myanmar_qa"]["observation"])

    def test_bread_uncountability_is_flagged(self):
        _, _, packet = self.fresh()
        bread = next(r for r in packet["records"] if r["headword"] == "bread")
        self.assertIn("uncountable", bread["example_grammar_qa"]["grammar"])

    def test_milk_definition_scope_risk_is_flagged(self):
        _, _, packet = self.fresh()
        milk = next(r for r in packet["records"] if r["headword"] == "milk")
        self.assertTrue(any("human milk" in risk for risk in milk["unresolved_risks"]))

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
        task = next(x for x in t["tasks"] if x["task_id"] == "CEFR1000-A1-0181")
        task["reviewer_identity"] = "invented"
        self.assertTrue(validate_data(s, t, p))

    def test_review_dimension_self_approval_rejected(self):
        s, t, p = self.fresh()
        task = next(x for x in t["tasks"] if x["task_id"] == "CEFR1000-A1-0188")
        task["exact_sense_cefr_review"] = "APPROVED"
        self.assertTrue(validate_data(s, t, p))

    def test_missing_source_url_rejected(self):
        s, t, p = self.fresh()
        task = next(x for x in t["tasks"] if x["task_id"] == "CEFR1000-A1-0191")
        task["source_evidence_urls"] = []
        self.assertTrue(validate_data(s, t, p))

    def test_wrong_observation_date_rejected(self):
        s, t, p = self.fresh()
        task = next(x for x in t["tasks"] if x["task_id"] == "CEFR1000-A1-0193")
        task["source_observed_on"] = "2026-11-30"
        self.assertTrue(validate_data(s, t, p))

    def test_oxford_headword_pos_cannot_be_relabelled_exact_sense(self):
        s, t, p = self.fresh()
        ox = next(o for o in p["records"][0]["source_observations"] if o["publisher"] == "Oxford University Press")
        ox["label_scope"] = "EXACT_SENSE_CEFR"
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

    def test_non_official_source_host_rejected(self):
        s, t, p = self.fresh()
        p["records"][0]["source_observations"][0]["source_url"] = "https://example.org/fake"
        self.assertTrue(validate_data(s, t, p))

    def test_wrong_oxford_pdf_line_rejected(self):
        s, t, p = self.fresh()
        ox = next(o for o in p["records"][0]["source_observations"] if o["publisher"] == "Oxford University Press")
        ox["evidence_location"] = "Oxford PDF line 1"
        self.assertTrue(validate_data(s, t, p))

if __name__ == "__main__":
    unittest.main(verbosity=2)
