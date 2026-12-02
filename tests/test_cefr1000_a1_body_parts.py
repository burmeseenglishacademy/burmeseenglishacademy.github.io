#!/usr/bin/env python3
"""Adversarial tests for A1 CEFR-1000 body-part evidence integrity."""
from __future__ import annotations
import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "qa"))
from audit_cefr1000_a1_body_parts import EXPECTED, PACKET_PATH, SHORTLIST_PATH, TASKS_PATH, read_json, validate_data

class A1BodyPartTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shortlist = read_json(SHORTLIST_PATH)
        cls.tasks = read_json(TASKS_PATH)
        cls.packet = read_json(PACKET_PATH)

    def fresh(self):
        return tuple(copy.deepcopy(x) for x in (self.shortlist, self.tasks, self.packet))

    def test_valid_packet_remains_unsigned_and_unapproved(self):
        self.assertEqual(validate_data(*self.fresh()), [])

    def test_exact_nine_expected_a1_nouns(self):
        _, _, packet = self.fresh()
        self.assertEqual({r["headword"] for r in packet["records"]}, set(EXPECTED))
        self.assertEqual(len(packet["records"]), 9)

    def test_cambridge_selected_senses_are_a1_exact_sense_labels(self):
        _, _, packet = self.fresh()
        for record in packet["records"]:
            obs = record["source_observations"][0]
            self.assertEqual((obs["cefr_label"], obs["label_scope"], obs["part_of_speech"]), ("A1", "EXACT_SENSE_CEFR", "noun"))

    def test_oxford_is_headword_pos_only_not_exact_sense(self):
        _, _, packet = self.fresh()
        for record in packet["records"]:
            obs = record["source_observations"][1]
            self.assertEqual((obs["cefr_label"], obs["label_scope"]), ("A1", "HEADWORD_POS_ONLY"))

    def test_all_publisher_access_limits_remain_explicit(self):
        _, _, packet = self.fresh()
        self.assertEqual(packet["provenance"]["cambridge_direct_page_access"], "NOT_CONFIRMED_SEARCH_INDEX_ONLY")
        self.assertEqual(packet["provenance"]["oxford_pdf_direct_page_access"], "NOT_CONFIRMED_SEARCH_INDEX_ONLY")
        for record in packet["records"]:
            self.assertEqual(record["source_observations"][0]["direct_page_access"], "NOT_CONFIRMED_SEARCH_INDEX_ONLY")
            self.assertEqual(record["source_observations"][1]["direct_page_access"], "NOT_CONFIRMED_SEARCH_INDEX_ONLY")

    def test_oxford_pdf_pages_are_pinned(self):
        _, _, packet = self.fresh()
        for record in packet["records"]:
            self.assertEqual(record["source_observations"][1]["pdf_page"], EXPECTED[record["headword"]][2])

    def test_tasks_and_review_fields_remain_pending(self):
        _, tasks, packet = self.fresh()
        task_by_id = {x["task_id"]: x for x in tasks["tasks"]}
        for record in packet["records"]:
            task = task_by_id[record["task_id"]]
            self.assertEqual(task["review_status"], "PENDING_INDEPENDENT_REVIEW")
            self.assertIs(task["approval"], False)
            self.assertIsNone(task["reviewer_identity"])
            self.assertIsNone(task["reviewer_signed_at"])
            self.assertTrue(all(task[k] == "PENDING" for k in ("english_definition_review", "myanmar_meaning_review", "original_example_review", "exact_sense_cefr_review", "pronunciation_review", "named_entity_review", "legacy_wordnet_provenance_review", "cross_level_conflict_review", "unsubstantiated_cefr_risk_review")))
            self.assertEqual(task["source_evidence_urls"], [])
            self.assertIsNone(task["source_observed_on"])

    def test_wordnet_mapping_is_not_claimed(self):
        _, _, packet = self.fresh()
        self.assertIs(packet["legacy_wordnet_context"]["headword_synset_mapping_performed"], False)

    def test_named_entity_screen_is_not_claimed(self):
        _, _, packet = self.fresh()
        self.assertEqual(packet["named_entity_screening"]["status"], "NOT_PERFORMED")

    def test_project_wide_cross_level_audit_is_not_claimed(self):
        _, _, packet = self.fresh()
        self.assertEqual(packet["cross_level_conflict_screening"]["status"], "PARTIAL_SENSE_NOTES_ONLY")

    def test_release_boundary_stays_blocked(self):
        _, _, packet = self.fresh()
        self.assertEqual(packet["release_boundary"]["independent_approvals"], 0)
        self.assertIs(packet["release_boundary"]["editorial_hold"], True)
        self.assertIs(packet["release_boundary"]["production_deployment"], False)
        self.assertIs(packet["release_boundary"]["audio_generated_or_listened"], False)
        self.assertIs(packet["release_boundary"]["physical_iphone_safari_review"], False)

    def test_ear_example_awkwardness_is_flagged_not_silently_changed(self):
        _, _, packet = self.fresh()
        record = next(x for x in packet["records"] if x["headword"] == "ear")
        self.assertEqual(record["example_grammar_qa"]["current_example"], "She has a small ear.")
        self.assertIn("My left ear hurts", record["example_grammar_qa"]["grammar"])

    def test_hair_countability_and_b2_single_strand_risk_is_flagged(self):
        _, _, packet = self.fresh()
        record = next(x for x in packet["records"] if x["headword"] == "hair")
        self.assertIn("B2", " ".join(record["cross_level_and_sense_risks"]))
        self.assertIn("uncountable", record["example_grammar_qa"]["grammar"])

    def test_foot_burmese_scope_risk_is_flagged(self):
        _, _, packet = self.fresh()
        record = next(x for x in packet["records"] if x["headword"] == "foot")
        self.assertIn("ခြေဖဝါး", record["myanmar_qa"]["observation"])
        self.assertIn("ခြေထောက်", record["myanmar_qa"]["observation"])

    def test_shortlist_snapshot_tampering_is_rejected(self):
        s, t, p = self.fresh()
        p["records"][0]["shortlist_snapshot"]["example_sentence"] = "Changed."
        self.assertTrue(validate_data(s, t, p))

    def test_missing_record_fails_exact_coverage(self):
        s, t, p = self.fresh()
        p["records"].pop()
        self.assertTrue(validate_data(s, t, p))

    def test_wrong_cambridge_cefr_label_is_rejected(self):
        s, t, p = self.fresh()
        p["records"][0]["source_observations"][0]["cefr_label"] = "B1"
        self.assertTrue(validate_data(s, t, p))

    def test_oxford_cannot_be_promoted_to_exact_sense(self):
        s, t, p = self.fresh()
        p["records"][0]["source_observations"][1]["label_scope"] = "EXACT_SENSE_CEFR"
        self.assertTrue(validate_data(s, t, p))

    def test_cambridge_direct_page_access_cannot_be_fabricated(self):
        s, t, p = self.fresh()
        p["records"][0]["source_observations"][0]["direct_page_access"] = "CONFIRMED"
        self.assertTrue(validate_data(s, t, p))

    def test_task_approval_cannot_be_fabricated(self):
        s, t, p = self.fresh()
        next(x for x in t["tasks"] if x["task_id"] == "CEFR1000-A1-0170")["approval"] = True
        self.assertTrue(validate_data(s, t, p))

    def test_reviewer_identity_cannot_be_fabricated(self):
        s, t, p = self.fresh()
        next(x for x in t["tasks"] if x["task_id"] == "CEFR1000-A1-0170")["reviewer_identity"] = "invented"
        self.assertTrue(validate_data(s, t, p))

    def test_release_approval_cannot_be_fabricated(self):
        s, t, p = self.fresh()
        p["records"][0]["release_approval"] = True
        self.assertTrue(validate_data(s, t, p))

    def test_wordnet_mapping_cannot_be_fabricated(self):
        s, t, p = self.fresh()
        p["legacy_wordnet_context"]["headword_synset_mapping_performed"] = True
        self.assertTrue(validate_data(s, t, p))

    def test_named_entity_clearance_cannot_be_fabricated(self):
        s, t, p = self.fresh()
        p["named_entity_screening"]["status"] = "COMPLETE"
        self.assertTrue(validate_data(s, t, p))

    def test_production_deployment_cannot_be_claimed(self):
        s, t, p = self.fresh()
        p["release_boundary"]["production_deployment"] = True
        self.assertTrue(validate_data(s, t, p))

    def test_non_official_cambridge_host_is_rejected(self):
        s, t, p = self.fresh()
        p["records"][0]["source_observations"][0]["source_url"] = "https://example.org/head"
        self.assertTrue(validate_data(s, t, p))

    def test_oxford_pdf_page_tampering_is_rejected(self):
        s, t, p = self.fresh()
        p["records"][0]["source_observations"][1]["pdf_page"] = 99
        self.assertTrue(validate_data(s, t, p))

    def test_missing_myanmar_and_example_qa_is_rejected(self):
        s, t, p = self.fresh()
        p["records"][0]["myanmar_qa"]["observation"] = ""
        self.assertTrue(validate_data(s, t, p))

if __name__ == "__main__":
    unittest.main(verbosity=2)
