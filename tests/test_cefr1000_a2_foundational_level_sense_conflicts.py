#!/usr/bin/env python3
"""Adversarial tests for A2 foundational CEFR level/sense research integrity."""
from __future__ import annotations
import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "qa"))
from audit_cefr1000_a2_foundational_level_sense_conflicts import (
    EXPECTED, PACKET_PATH, SHORTLIST_PATH, TASKS_PATH, read, validate_data
)

class A2FoundationalLevelSenseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shortlist = read(SHORTLIST_PATH)
        cls.tasks = read(TASKS_PATH)
        cls.packet = read(PACKET_PATH)

    def fresh(self):
        return tuple(copy.deepcopy(x) for x in (self.shortlist, self.tasks, self.packet))

    def test_packet_valid_and_not_independent(self):
        self.assertEqual(validate_data(*self.fresh()), [])
        _, _, p = self.fresh()
        self.assertEqual(p["provenance"]["independent_signoff"], False)
        self.assertEqual(p["provenance"]["independent_reviewer"], None)

    def test_exact_fourteen_records(self):
        _, _, p = self.fresh()
        self.assertEqual(len(p["records"]), 14)
        self.assertEqual({r["headword"] for r in p["records"]}, set(EXPECTED))

    def test_four_cambridge_a2_exact_sense_records(self):
        _, _, p = self.fresh()
        words = {r["headword"] for r in p["records"] if any(
            o["publisher"] == "Cambridge University Press" and
            o["cefr_label"] == "A2" and o["label_scope"] == "EXACT_SENSE_CEFR"
            for o in r["source_observations"])}
        self.assertEqual(words, {"must", "enough", "later", "however"})

    def test_four_cambridge_b1_selected_sense_challenges(self):
        _, _, p = self.fresh()
        words = {r["headword"] for r in p["records"] if any(
            o["publisher"] == "Cambridge University Press" and
            o["cefr_label"] == "B1" and o["label_scope"] == "EXACT_SENSE_CEFR"
            for o in r["source_observations"])}
        self.assertEqual(words, {"case", "season", "service", "system"})

    def test_five_cambridge_a1_selected_sense_challenges(self):
        _, _, p = self.fresh()
        words = {r["headword"] for r in p["records"] if any(
            o["publisher"] == "Cambridge University Press" and
            o["cefr_label"] == "A1" and o["label_scope"] == "EXACT_SENSE_CEFR"
            for o in r["source_observations"])}
        self.assertEqual(words, {"part", "better", "show", "group"})

    def test_later_phrase_and_part_of_speech_senses_remain_separate(self):
        _, _, p = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "later")
        cam = [o for o in r["source_observations"] if o["publisher"] == "Cambridge University Press"]
        self.assertTrue(any(o["label_scope"] == "EXACT_SENSE_CEFR" and o["cefr_label"] == "A2" for o in cam))
        self.assertTrue(any(o["label_scope"] == "OTHER_PHRASE_SENSE" and o["cefr_label"] == "B1" for o in cam))
        self.assertTrue(any(o["label_scope"] == "OTHER_PART_OF_SPEECH" and o["cefr_label"] == "B2" for o in cam))

    def test_however_concessive_adverb_sense_remains_separate(self):
        _, _, p = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "however")
        cam = [o for o in r["source_observations"] if o["publisher"] == "Cambridge University Press"]
        self.assertTrue(any(o["label_scope"] == "EXACT_SENSE_CEFR" and o["cefr_label"] == "A2" for o in cam))
        self.assertTrue(any(o["label_scope"] == "OTHER_ADVERB_SENSE" and o["cefr_label"] == "B2" for o in cam))

    def test_life_remains_ambiguous_across_three_alternate_senses(self):
        _, _, p = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "life")
        cam = [o for o in r["source_observations"] if o["publisher"] == "Cambridge University Press"]
        self.assertEqual({o["cefr_label"] for o in cam}, {"A1", "B1", "B2"})
        self.assertTrue(all(o["label_scope"] == "ALTERNATE_SENSE_CEFR" for o in cam))

    def test_through_spatial_sense_is_not_given_a_cefr_label(self):
        _, _, p = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "through")
        self.assertTrue(any(o["label_scope"] == "NO_CEFR_LABEL_FOR_SELECTED_SPATIAL_SENSE" and o["cefr_label"] is None for o in r["source_observations"]))

    def test_oxford_is_headword_pos_only(self):
        _, _, p = self.fresh()
        for r in p["records"]:
            ox = [o for o in r["source_observations"] if o["publisher"] == "Oxford University Press"]
            self.assertEqual(len(ox), 1)
            self.assertEqual(ox[0]["label_scope"], "HEADWORD_POS_ONLY")
            self.assertEqual(ox[0]["direct_page_access"], "CONFIRMED")

    def test_all_fourteen_shortlist_snapshots_are_pinned(self):
        s, _, p = self.fresh()
        by_word = {(e["word"], e["level"]): e for e in s["entries"]}
        for r in p["records"]:
            e = by_word[(r["headword"], "A2")]
            self.assertEqual(r["shortlist_snapshot"]["english_definition"], e["english_definition"])
            self.assertEqual(r["shortlist_snapshot"]["burmese_meaning"], e["burmese_meaning"])
            self.assertEqual(r["shortlist_snapshot"]["example_sentence"], e["example_sentence"])

    def test_all_review_dimensions_remain_pending(self):
        _, t, p = self.fresh()
        by_id = {x["task_id"]: x for x in t["tasks"]}
        for r in p["records"]:
            task = by_id[r["task_id"]]
            self.assertEqual(task["review_status"], "PENDING_INDEPENDENT_REVIEW")
            self.assertIsNone(task["reviewer_assigned"])
            self.assertFalse(task["approval"])
            self.assertIsNone(task["reviewer_identity"])
            self.assertIsNone(task["reviewer_signed_at"])
            self.assertTrue(all(task[k] == "PENDING" for k in (
                "english_definition_review","myanmar_meaning_review","original_example_review",
                "exact_sense_cefr_review","pronunciation_review","named_entity_review",
                "legacy_wordnet_provenance_review","cross_level_conflict_review",
                "unsubstantiated_cefr_risk_review")))
            self.assertEqual(r["status"], "AUTHOR_SIDE_OBSERVATION_NOT_REVIEWED")
            self.assertFalse(r["independent_signoff"])
            self.assertFalse(r["release_approval"])

    def test_case_example_selects_b1_situation_sense(self):
        _, _, p = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "case")
        self.assertTrue(any("B1" in x and "situation" in x for x in r["cross_level_and_sense_risks"]))

    def test_service_definition_example_mismatch_is_recorded(self):
        _, _, p = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "service")
        self.assertTrue(any("definition and example" in x.lower() for x in r["cross_level_and_sense_risks"]))

    def test_cambridge_direct_page_access_is_not_overstated(self):
        _, _, p = self.fresh()
        for r in p["records"]:
            for o in r["source_observations"]:
                if o["publisher"] == "Cambridge University Press":
                    self.assertEqual(o["direct_page_access"], "NOT_CONFIRMED")
                    self.assertFalse(o["independent_review"])

    def test_wrong_oxford_line_fails(self):
        s, t, p = self.fresh()
        next(x for x in p["records"] if x["headword"] == "case")["source_observations"][-1]["pdf_line"] += 1
        self.assertTrue(any("Oxford PDF line/POS evidence mismatch" in e for e in validate_data(s,t,p)))

    def test_fake_cambridge_domain_fails(self):
        s, t, p = self.fresh()
        next(x for x in p["records"] if x["headword"] == "must")["source_observations"][0]["source_url"] = "https://fake.example/must"
        self.assertTrue(any("Cambridge URL host mismatch" in e for e in validate_data(s,t,p)))

    def test_independent_signoff_cannot_be_fabricated(self):
        s, t, p = self.fresh()
        next(x for x in p["records"] if x["headword"] == "group")["independent_signoff"] = True
        self.assertTrue(any("must not claim reviewer, signoff or release approval" in e for e in validate_data(s,t,p)))

    def test_review_task_cannot_be_promoted_by_packet(self):
        s, t, p = self.fresh()
        next(x for x in t["tasks"] if x["task_id"] == "CEFR1000-A2-0212")["approval"] = True
        self.assertTrue(any("independent approval/reviewer identity must remain absent" in e for e in validate_data(s,t,p)))

    def test_packet_cannot_claim_independent_verification(self):
        s, t, p = self.fresh()
        p["status"] = "INDEPENDENTLY_VERIFIED"
        self.assertTrue(any("packet status must remain author-side and non-independent" in e for e in validate_data(s,t,p)))

if __name__ == "__main__":
    unittest.main()
