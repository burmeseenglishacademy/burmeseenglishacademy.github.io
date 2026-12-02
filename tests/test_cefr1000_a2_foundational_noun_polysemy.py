#!/usr/bin/env python3
"""Adversarial tests for A2 CEFR-1000 noun/polysemy research integrity."""
from __future__ import annotations
import copy, hashlib, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "qa"))
from audit_cefr1000_a2_foundational_noun_polysemy import (
    EXPECTED, EXPECTED_CAMBRIDGE_LEVELS, PACKET_PATH, SHORTLIST_PATH, TASKS_PATH,
    git_blob_sha, read_json, validate_data
)

class A2FoundationalNounPolysemyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shortlist = read_json(SHORTLIST_PATH)
        cls.tasks = read_json(TASKS_PATH)
        cls.packet = read_json(PACKET_PATH)

    def fresh(self):
        return tuple(copy.deepcopy(x) for x in (self.shortlist, self.tasks, self.packet))

    def test_git_blob_sha_uses_git_object_nul_header(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.txt"
            path.write_bytes(b"test\n")
            expected = hashlib.sha1(b"blob 5\0test\n").hexdigest()
            self.assertEqual(git_blob_sha(path), expected)

    def test_baseline_packet_is_valid_and_non_independent(self):
        self.assertEqual(validate_data(*self.fresh()), [])

    def test_exact_ten_expected_a2_headwords_and_task_ids(self):
        _, _, p = self.fresh()
        self.assertEqual({r["headword"] for r in p["records"]}, set(EXPECTED))
        self.assertEqual(len({r["task_id"] for r in p["records"]}), 10)

    def test_cambridge_exact_sense_level_sets_are_frozen(self):
        _, _, p = self.fresh()
        for row in p["records"]:
            cam = [o for o in row["source_observations"] if o["publisher"] == "Cambridge University Press"]
            self.assertEqual({o["cefr_label"] for o in cam if o["label_scope"] == "EXACT_SENSE_CEFR"}, EXPECTED_CAMBRIDGE_LEVELS[row["headword"]])

    def test_world_a1_earth_sense_is_not_the_a2_life_sense(self):
        _, _, p = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "world")
        self.assertIn("A2_ENTRY_SELECTS_CAMBRIDGE_A1_EARTH_SENSE", r["risk_codes"])
        self.assertTrue(any(o["cefr_label"] == "A2" and "life and experiences" in o["exact_sense_summary"] for o in r["source_observations"] if o["publisher"] == "Cambridge University Press"))

    def test_team_a2_sports_and_b1_work_group_are_separate(self):
        _, _, p = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "team")
        self.assertIn("EXAMPLE_SELECTS_B1_WORKGROUP", r["risk_codes"])
        self.assertTrue(any(o["cefr_label"] == "A2" and "sport or game" in o["exact_sense_summary"] for o in r["source_observations"]))
        self.assertTrue(any(o["cefr_label"] == "B1" and "work together" in o["exact_sense_summary"] for o in r["source_observations"]))

    def test_someone_selected_a2_pronoun_is_recorded(self):
        _, _, p = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "someone")
        self.assertEqual({o["cefr_label"] for o in r["source_observations"] if o["publisher"] == "Cambridge University Press" and o["label_scope"] == "EXACT_SENSE_CEFR"}, {"A2"})

    def test_company_b2_companionship_is_not_merged_with_a2_business(self):
        _, _, p = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "company")
        self.assertIn("B2_COMPANIONSHIP_SENSE_SEPARATE", r["risk_codes"])
        self.assertEqual({o["cefr_label"] for o in r["source_observations"] if o["publisher"] == "Cambridge University Press" and o["label_scope"] == "EXACT_SENSE_CEFR"}, {"A2", "B2"})

    def test_business_definition_and_example_select_different_levels(self):
        _, _, p = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "business")
        self.assertIn("DEFINITION_A1_TRADE_EXAMPLE_A2_ORGANISATION", r["risk_codes"])
        self.assertIn("A1", {o["cefr_label"] for o in r["source_observations"] if o["publisher"] == "Cambridge University Press"})
        self.assertIn("A2", {o["cefr_label"] for o in r["source_observations"] if o["publisher"] == "Cambridge University Press"})

    def test_case_a2_container_and_b1_situation_are_separate(self):
        _, _, p = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "case")
        self.assertIn("A2_CONTAINER_VS_B1_SITUATION_SENSE", r["risk_codes"])
        ox = [o for o in r["source_observations"] if o["publisher"] == "Oxford University Press" and o["label_scope"] == "HEADWORD_POS_ONLY"]
        self.assertEqual(len(ox), 1)
        self.assertEqual(ox[0]["cefr_label"], "A2")

    def test_oxford_headword_a2_does_not_certify_case_situation_sense(self):
        _, _, p = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "case")
        ox = next(o for o in r["source_observations"] if o["publisher"] == "Oxford University Press" and o["label_scope"] == "HEADWORD_POS_ONLY")
        self.assertIsNone(ox["exact_sense_summary"])
        self.assertNotEqual(ox["label_scope"], "EXACT_SENSE_CEFR")

    def test_season_b1_special_time_and_oxford_topic_tag_are_not_cefr(self):
        _, _, p = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "season")
        self.assertIn("CAMBRIDGE_B1_SPECIAL_TIME_SENSE", r["risk_codes"])
        topic = next(o for o in r["source_observations"] if o.get("label_scope") == "TOPIC_TAG_NOT_CEFR")
        self.assertIsNone(topic["cefr_label"])

    def test_service_current_shuttle_example_selects_b1_system_sense(self):
        _, _, p = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "service")
        self.assertIn("CAMBRIDGE_B1_CUSTOMER_SERVICE_AND_SYSTEM_SENSES", r["risk_codes"])
        self.assertTrue(any("system that supplies" in o["exact_sense_summary"] for o in r["source_observations"] if o["publisher"] == "Cambridge University Press"))

    def test_system_definition_and_example_are_sense_mismatched(self):
        _, _, p = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "system")
        self.assertIn("DEFINITION_EXAMPLE_SENSE_MISMATCH", r["risk_codes"])
        self.assertTrue(any(o["cefr_label"] == "B1" for o in r["source_observations"] if o["publisher"] == "Cambridge University Press"))
        self.assertTrue(any(o["cefr_label"] == "B2" for o in r["source_observations"] if o["publisher"] == "Cambridge University Press"))

    def test_power_official_right_sense_is_not_assigned_a_guessed_cefr(self):
        _, _, p = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "power")
        self.assertIn("OFFICIAL_RIGHT_SENSE_HAS_NO_CAPTURED_CEFR_LABEL", r["risk_codes"])
        self.assertFalse(any(o["exact_sense_summary"].startswith("an official or legal right") and o["cefr_label"] for o in r["source_observations"] if o["publisher"] == "Cambridge University Press"))

    def test_every_source_is_dated_and_direct_access_is_not_fabricated(self):
        _, _, p = self.fresh()
        for r in p["records"]:
            for o in r["source_observations"]:
                self.assertEqual(o["observed_on"], "2026-12-02")
                self.assertEqual(o["direct_page_access"], "NOT_CONFIRMED_ACCESS_ERROR")
                self.assertFalse(o["independent_review"])
                self.assertEqual(o["capture_method"], "OFFICIAL_SEARCH_RESULT_EXTRACT")

    def test_review_tasks_remain_pending_and_unapproved(self):
        _, tasks, p = self.fresh()
        by = {x["task_id"]: x for x in tasks["tasks"]}
        for row in p["records"]:
            task = by[row["task_id"]]
            self.assertEqual(task["review_status"], "PENDING_INDEPENDENT_REVIEW")
            self.assertFalse(task["approval"])
            self.assertIsNone(task["reviewer_identity"])
            self.assertIsNone(task["reviewer_signed_at"])

    def test_shortlist_editorial_holds_and_review_flags_remain_unchanged(self):
        s, _, p = self.fresh()
        by = {(x["level"], x["word"]): x for x in s["entries"]}
        for row in p["records"]:
            entry = by[("A2", row["headword"])]
            self.assertTrue(entry["editorial_hold"])
            self.assertFalse(entry["release_approved"])
            for field in ("reviewed_english", "reviewed_burmese", "reviewed_example", "reviewed_level", "reviewed_pronunciation"):
                self.assertFalse(entry[field])

    def test_wordnet_and_named_entity_limits_are_explicit(self):
        _, _, p = self.fresh()
        self.assertFalse(p["legacy_wordnet_context"]["headword_synset_mapping_performed"])
        self.assertEqual(p["named_entity_screening"]["status"], "NOT_PERFORMED")

    def test_reviewer_or_approval_fabrication_is_rejected(self):
        s, t, p = self.fresh()
        p["records"][0]["independent_signoff"] = True
        self.assertTrue(validate_data(s, t, p))
        s, t, p = self.fresh()
        next(x for x in t["tasks"] if x["task_id"] == "CEFR1000-A2-0201")["approval"] = True
        self.assertTrue(validate_data(s, t, p))

    def test_every_cambridge_sense_uses_the_pinned_word_url(self):
        s, t, p = self.fresh()
        for row in p["records"]:
            expected_url = EXPECTED[row["headword"]][2]
            for observation in row["source_observations"]:
                if observation["publisher"] == "Cambridge University Press":
                    self.assertEqual(observation["source_url"], expected_url)
        s, t, p = self.fresh()
        row = next(x for x in p["records"] if x["headword"] == "world")
        next(o for o in row["source_observations"] if o["publisher"] == "Cambridge University Press")["source_url"] = "https://example.com"
        self.assertTrue(validate_data(s, t, p))

    def test_source_url_tampering_is_rejected(self):
        s, t, p = self.fresh()
        next(o for o in p["records"][0]["source_observations"] if o["publisher"] == "Cambridge University Press")["source_url"] = "https://example.com"
        self.assertTrue(validate_data(s, t, p))

    def test_shortlist_snapshot_tampering_is_rejected(self):
        s, t, p = self.fresh()
        p["records"][0]["shortlist_snapshot"]["example_sentence"] = "Changed."
        self.assertTrue(validate_data(s, t, p))

    def test_topic_tag_cannot_be_promoted_to_cefr(self):
        s, t, p = self.fresh()
        next(o for o in next(x for x in p["records"] if x["headword"] == "season")["source_observations"] if o.get("label_scope") == "TOPIC_TAG_NOT_CEFR")["cefr_label"] = "A2"
        self.assertTrue(validate_data(s, t, p))

if __name__ == "__main__":
    unittest.main()
