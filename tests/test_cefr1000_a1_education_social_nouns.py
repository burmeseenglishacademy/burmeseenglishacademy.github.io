#!/usr/bin/env python3
"""Adversarial tests for A1 education/reading/social-noun research integrity."""
from __future__ import annotations
import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "qa"))
from audit_cefr1000_a1_education_social_nouns import EXPECTED, PACKET_PATH, SHORTLIST_PATH, TASKS_PATH, read_json, validate_data

class A1EducationSocialNounTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shortlist = read_json(SHORTLIST_PATH)
        cls.tasks = read_json(TASKS_PATH)
        cls.packet = read_json(PACKET_PATH)

    def fresh(self):
        return tuple(copy.deepcopy(x) for x in (self.shortlist, self.tasks, self.packet))

    def record(self, packet, word):
        return next(x for x in packet["records"] if x["headword"] == word)

    def task(self, tasks, word):
        return next(x for x in tasks["tasks"] if x["headword"] == word and x["level"] == "A1")

    def test_valid_packet_is_unsigned_and_unapproved(self):
        self.assertEqual(validate_data(*self.fresh()), [])

    def test_exactly_eight_expected_records(self):
        _, _, p = self.fresh()
        self.assertEqual(len(p["records"]), 8)
        self.assertEqual({r["headword"] for r in p["records"]}, set(EXPECTED))

    def test_five_records_are_explicitly_supplemental_not_new(self):
        _, _, p = self.fresh()
        overlap = p["prior_research_overlap"]
        self.assertEqual(set(overlap["overlap_task_ids"]), {"CEFR1000-A1-0023", "CEFR1000-A1-0027", "CEFR1000-A1-0028", "CEFR1000-A1-0029", "CEFR1000-A1-0030"})
        self.assertEqual(len(overlap["overlap_task_ids"]), 5)

    def test_only_house_friend_name_are_new_task_ids(self):
        _, _, p = self.fresh()
        self.assertEqual(set(p["prior_research_overlap"]["new_task_ids"]), {"CEFR1000-A1-0062", "CEFR1000-A1-0077", "CEFR1000-A1-0078"})
        self.assertEqual(len(p["prior_research_overlap"]["new_task_ids"]), 3)

    def test_prior_packet_blob_sha_is_pinned(self):
        _, _, p = self.fresh()
        self.assertEqual(p["prior_research_overlap"]["prior_packet_blob_sha"], "3cbd317b291d22d2976efcf60a283b828750e262")

    def test_record_level_overlap_flags_match_the_prior_packet(self):
        _, _, p = self.fresh()
        prior = {"home", "school", "teacher", "student", "book"}
        for r in p["records"]:
            self.assertIs(r["prior_research_overlap"]["prior_task_record"], r["headword"] in prior)

    def test_all_eight_are_frozen_a1_noun_tasks(self):
        _, _, p = self.fresh()
        for r in p["records"]:
            self.assertEqual(r["level"], "A1")
            self.assertEqual(r["part_of_speech"], "noun")
            self.assertEqual(r["task_id"], EXPECTED[r["headword"]][0])

    def test_shortlist_stays_1000_and_200_per_level(self):
        s, _, _ = self.fresh()
        self.assertEqual(len(s["entries"]), 1000)
        self.assertEqual(s["scope_target"], {x: 200 for x in ("A1", "A2", "B1", "B2", "C1")})

    def test_cambridge_is_exact_selected_sense_evidence(self):
        _, _, p = self.fresh()
        for r in p["records"]:
            cam = r["source_observations"][0]
            self.assertEqual((cam["cefr_label"], cam["label_scope"], cam["part_of_speech"]), ("A1", "EXACT_SENSE_CEFR", "noun"))

    def test_oxford_is_headword_pos_only(self):
        _, _, p = self.fresh()
        for r in p["records"]:
            ox = r["source_observations"][1]
            self.assertEqual((ox["cefr_label"], ox["label_scope"]), ("A1", "HEADWORD_POS_ONLY"))

    def test_cambridge_page_access_is_not_fabricated(self):
        _, _, p = self.fresh()
        self.assertIn("NOT_CONFIRMED_SEARCH_INDEX_ONLY", p["provenance"]["cambridge_direct_page_access"])
        for r in p["records"]:
            self.assertEqual(r["source_observations"][0]["direct_page_access"], "NOT_CONFIRMED_SEARCH_INDEX_ONLY")

    def test_oxford_pdf_direct_open_is_recorded(self):
        _, _, p = self.fresh()
        for r in p["records"]:
            self.assertEqual(r["source_observations"][1]["direct_page_access"], "CONFIRMED_DIRECT_PDF_OPEN")
            self.assertEqual(r["source_observations"][1]["retrieval_ref"], "turn774983view0")

    def test_oxford_pdf_line_and_page_locators_are_pinned(self):
        _, _, p = self.fresh()
        for r in p["records"]:
            ox = r["source_observations"][1]
            self.assertEqual(ox["pdf_line_start"], EXPECTED[r["headword"]][4])
            self.assertEqual(ox["pdf_page"], EXPECTED[r["headword"]][5])

    def test_all_task_review_dimensions_remain_pending(self):
        _, t, p = self.fresh()
        dimensions = ("english_definition_review", "myanmar_meaning_review", "original_example_review", "exact_sense_cefr_review", "pronunciation_review", "named_entity_review", "legacy_wordnet_provenance_review", "cross_level_conflict_review", "unsubstantiated_cefr_risk_review")
        for r in p["records"]:
            task = self.task(t, r["headword"])
            self.assertTrue(all(task[k] == "PENDING" for k in dimensions))

    def test_task_source_fields_are_not_mutated(self):
        _, t, p = self.fresh()
        for r in p["records"]:
            task = self.task(t, r["headword"])
            self.assertEqual(task["source_evidence_urls"], [])
            self.assertIsNone(task["source_observed_on"])

    def test_reviewer_identity_and_signature_remain_empty(self):
        _, t, p = self.fresh()
        for r in p["records"]:
            task = self.task(t, r["headword"])
            self.assertIsNone(task["reviewer_assigned"])
            self.assertIsNone(task["reviewer_identity"])
            self.assertIsNone(task["reviewer_signed_at"])

    def test_all_eight_tasks_remain_pending_and_unapproved(self):
        _, t, p = self.fresh()
        for r in p["records"]:
            task = self.task(t, r["headword"])
            self.assertEqual(task["review_status"], "PENDING_INDEPENDENT_REVIEW")
            self.assertIs(task["approval"], False)

    def test_shortlist_holds_and_review_flags_are_unchanged(self):
        s, _, p = self.fresh()
        for r in p["records"]:
            row = next(x for x in s["entries"] if x["word"] == r["headword"] and x["level"] == "A1")
            self.assertIs(row["editorial_hold"], True)
            self.assertIs(row["release_approved"], False)
            for key in ("reviewed_english", "reviewed_burmese", "reviewed_example", "reviewed_level", "reviewed_pronunciation"):
                self.assertIs(row[key], False)

    def test_home_noun_vs_directional_adverb_mismatch_is_flagged(self):
        _, _, p = self.fresh()
        r = self.record(p, "home")
        self.assertIn("adverb", r["example_grammar_qa"]["grammar"].lower())
        self.assertIn("A2", " ".join(r["cross_level_and_sense_risks"]))
        self.assertNotEqual(r["example_grammar_qa"]["candidate_original_example"], r["shortlist_snapshot"]["example_sentence"])

    def test_home_candidate_example_uses_noun_sense(self):
        _, _, p = self.fresh()
        r = self.record(p, "home")
        self.assertEqual(r["example_grammar_qa"]["candidate_original_example"], "Their home is near the river.")

    def test_house_physical_building_is_distinguished_from_home(self):
        _, _, p = self.fresh()
        r = self.record(p, "house")
        self.assertIn("physical building", " ".join(r["cross_level_and_sense_risks"]))

    def test_school_place_sense_is_distinguished_from_time_activity(self):
        _, _, p = self.fresh()
        r = self.record(p, "school")
        self.assertIn("A2", " ".join(r["cross_level_and_sense_risks"]))

    def test_teacher_definition_breadth_risk_is_flagged(self):
        _, _, p = self.fresh()
        self.assertIn("mentor", " ".join(self.record(p, "teacher")["cross_level_and_sense_risks"]).lower())

    def test_student_includes_university_scope(self):
        _, _, p = self.fresh()
        r = self.record(p, "student")
        self.assertIn("university", r["exact_sense_triage"]["selected_sense"].lower() if "exact_sense_triage" in r else r["source_observations"][0]["selected_sense"].lower())

    def test_book_reading_noun_is_separate_from_writing_and_verb(self):
        _, _, p = self.fresh()
        self.assertIn("verb", " ".join(self.record(p, "book")["cross_level_and_sense_risks"]).lower())

    def test_friend_relationship_senses_are_separated(self):
        _, _, p = self.fresh()
        risks = " ".join(self.record(p, "friend")["cross_level_and_sense_risks"])
        self.assertIn("A2", risks)
        self.assertIn("B1", risks)

    def test_name_person_thing_place_scope_is_flagged(self):
        _, _, p = self.fresh()
        risks = " ".join(self.record(p, "name")["cross_level_and_sense_risks"]).lower()
        self.assertTrue("thing or place" in risks or "things and places" in risks)

    def test_myanmar_editorial_notes_exist_for_all_records(self):
        _, _, p = self.fresh()
        for r in p["records"]:
            self.assertEqual(r["myanmar_qa"]["current_gloss"], r["shortlist_snapshot"]["burmese_meaning"])
            self.assertTrue(r["myanmar_qa"]["observation"])
            self.assertIs(r["myanmar_qa"]["independent_fluent_myanmar_signoff"], False)

    def test_example_candidates_are_not_claimed_originally_verified(self):
        _, _, p = self.fresh()
        for r in p["records"]:
            qa = r["example_grammar_qa"]
            self.assertEqual(qa["candidate_status"], "AUTHOR_SIDE_DRAFT_NOT_INDEPENDENTLY_CHECKED")
            self.assertEqual(qa["originality_check"], "NOT_PERFORMED")
            self.assertTrue(qa["candidate_original_example"])

    def test_wordnet_mapping_is_not_claimed(self):
        _, _, p = self.fresh()
        self.assertIs(p["legacy_wordnet_context"]["headword_synset_mapping_performed"], False)
        self.assertIs(p["legacy_wordnet_context"]["historical_version_verified"], False)

    def test_named_entity_screen_is_not_claimed(self):
        _, _, p = self.fresh()
        self.assertEqual(p["named_entity_screening"]["status"], "NOT_PERFORMED")

    def test_project_wide_cross_level_screen_is_not_claimed(self):
        _, _, p = self.fresh()
        self.assertEqual(p["cross_level_conflict_screening"]["status"], "PARTIAL_SENSE_NOTES_ONLY")
        self.assertIs(p["cross_level_conflict_screening"]["project_wide_screen"], False)

    def test_release_boundary_remains_closed(self):
        _, _, p = self.fresh()
        b = p["release_boundary"]
        self.assertIs(b["editorial_hold"], True)
        self.assertEqual(b["independent_approvals"], 0)
        self.assertIs(b["audio_generated_or_listened"], False)
        self.assertIs(b["physical_iphone_safari_review"], False)
        self.assertIs(b["production_deployment"], False)

    def test_packet_dates_and_frozen_hashes_are_pinned(self):
        _, _, p = self.fresh()
        self.assertEqual(p["created_on"], "2026-12-03")
        self.assertEqual(p["frozen_inputs"]["shortlist_blob_sha"], "475e68ae17ab97bd937e73e5ce4794e0dcd76551")
        self.assertEqual(p["frozen_inputs"]["review_tasks_blob_sha"], "b69eb17ce4bef363c774024439c2e2f928e68500")

    def test_missing_record_fails(self):
        s, t, p = self.fresh()
        p["records"].pop()
        self.assertTrue(validate_data(s, t, p))

    def test_duplicate_record_fails(self):
        s, t, p = self.fresh()
        p["records"].append(copy.deepcopy(p["records"][0]))
        self.assertTrue(validate_data(s, t, p))

    def test_cambridge_level_tampering_fails(self):
        s, t, p = self.fresh()
        p["records"][0]["source_observations"][0]["cefr_label"] = "B1"
        self.assertTrue(validate_data(s, t, p))

    def test_oxford_cannot_be_promoted_to_exact_sense(self):
        s, t, p = self.fresh()
        p["records"][0]["source_observations"][1]["label_scope"] = "EXACT_SENSE_CEFR"
        self.assertTrue(validate_data(s, t, p))

    def test_fake_cambridge_direct_access_fails(self):
        s, t, p = self.fresh()
        p["records"][0]["source_observations"][0]["direct_page_access"] = "CONFIRMED"
        self.assertTrue(validate_data(s, t, p))

    def test_fake_reviewer_identity_fails(self):
        s, t, p = self.fresh()
        self.task(t, "home")["reviewer_identity"] = "invented"
        self.assertTrue(validate_data(s, t, p))

    def test_fake_approval_fails(self):
        s, t, p = self.fresh()
        self.task(t, "home")["approval"] = True
        self.assertTrue(validate_data(s, t, p))

    def test_wordnet_clearance_cannot_be_fabricated(self):
        s, t, p = self.fresh()
        p["legacy_wordnet_context"]["headword_synset_mapping_performed"] = True
        self.assertTrue(validate_data(s, t, p))

    def test_production_deployment_cannot_be_claimed(self):
        s, t, p = self.fresh()
        p["release_boundary"]["production_deployment"] = True
        self.assertTrue(validate_data(s, t, p))

if __name__ == "__main__":
    unittest.main(verbosity=2)
