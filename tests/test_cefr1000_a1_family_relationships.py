#!/usr/bin/env python3
"""Adversarial tests for A1 CEFR-1000 family/relationship evidence integrity."""
from __future__ import annotations
import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "qa"))
from audit_cefr1000_a1_family_relationships import EXPECTED, CONFLICT_WORDS, PACKET_PATH, SHORTLIST_PATH, TASKS_PATH, read_json, validate_data

class A1FamilyRelationshipTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shortlist = read_json(SHORTLIST_PATH)
        cls.tasks = read_json(TASKS_PATH)
        cls.packet = read_json(PACKET_PATH)

    def fresh(self):
        return tuple(copy.deepcopy(x) for x in (self.shortlist, self.tasks, self.packet))

    def test_valid_packet_remains_unsigned_and_unapproved(self):
        self.assertEqual(validate_data(*self.fresh()), [])

    def test_exact_twelve_frozen_a1_nouns(self):
        _, _, packet = self.fresh()
        self.assertEqual({r["headword"] for r in packet["records"]}, set(EXPECTED))
        self.assertEqual(len(packet["records"]), 12)

    def test_eight_cambridge_a1_and_four_a2_selected_senses(self):
        _, _, packet = self.fresh()
        selected = {r["headword"]: next(o for o in r["source_observations"] if o["publisher"] == "Cambridge University Press" and o["sense_role"] == "SELECTED_SENSE")["cefr_label"] for r in packet["records"]}
        self.assertEqual(sum(v == "A1" for v in selected.values()), 8)
        self.assertEqual(sum(v == "A2" for v in selected.values()), 4)

    def test_four_level_conflicts_remain_unresolved(self):
        _, _, packet = self.fresh()
        unresolved = {w for item in packet["source_conflicts"] if item["status"] == "UNRESOLVED_HOLD" for w in item["headwords"]}
        self.assertEqual(unresolved, CONFLICT_WORDS)

    def test_oxford_wordlist_is_headword_pos_only(self):
        _, _, packet = self.fresh()
        for record in packet["records"]:
            for obs in record["source_observations"]:
                if obs["publisher"] == "Oxford University Press" and obs["resource"].startswith("Oxford 3000"):
                    self.assertEqual(obs["label_scope"], "HEADWORD_POS_ONLY")

    def test_oxford_topic_tag_is_not_promoted_to_exact_sense(self):
        _, _, packet = self.fresh()
        topic_obs = [o for r in packet["records"] for o in r["source_observations"] if o["label_scope"] == "TOPIC_TAG_NOT_WORD_SENSE_CEFR"]
        self.assertTrue(topic_obs)
        self.assertTrue(all(o["cefr_label"] == "A1" for o in topic_obs))

    def test_family_b1_sense_is_distinct_from_a1_related_people_sense(self):
        _, _, packet = self.fresh()
        family = next(r for r in packet["records"] if r["headword"] == "family")
        alt = [o for o in family["source_observations"] if o["sense_role"] == "CONTRAST_ONLY"]
        self.assertEqual(len(alt), 1)
        self.assertEqual((alt[0]["cefr_label"], alt[0]["label_scope"]), ("B1", "ALTERNATE_SENSE_CEFR"))

    def test_child_two_a1_senses_are_not_collapsed(self):
        _, _, packet = self.fresh()
        child = next(r for r in packet["records"] if r["headword"] == "child")
        alt = [o for o in child["source_observations"] if o["sense_role"] == "CONTRAST_ONLY"]
        self.assertEqual(len(alt), 1)
        self.assertEqual(alt[0]["cefr_label"], "A1")

    def test_brother_and_sister_scope_risk_is_recorded(self):
        _, _, packet = self.fresh()
        for word in ("brother","sister"):
            record = next(r for r in packet["records"] if r["headword"] == word)
            self.assertTrue(any("same-parents" in x or "same parents" in x for x in record["cross_level_and_sense_risks"]))

    def test_aunt_uncle_affinal_definitions_keep_correct_gender_and_relation(self):
        _, _, packet = self.fresh()
        aunt = next(r for r in packet["records"] if r["headword"] == "aunt")
        uncle = next(r for r in packet["records"] if r["headword"] == "uncle")
        aunt_summary = next(o for o in aunt["source_observations"] if o["publisher"] == "Cambridge University Press" and o["sense_role"] == "SELECTED_SENSE")["exact_sense_summary"]
        uncle_summary = next(o for o in uncle["source_observations"] if o["publisher"] == "Cambridge University Press" and o["sense_role"] == "SELECTED_SENSE")["exact_sense_summary"]
        self.assertIn("wife of an uncle", aunt_summary)
        self.assertNotIn("wife of an uncle or aunt", aunt_summary)
        self.assertIn("husband of an aunt", uncle_summary)
        self.assertNotIn("husband of an aunt or uncle", uncle_summary)

    def test_myanmar_kinship_notes_are_present(self):
        _, _, packet = self.fresh()
        for record in packet["records"]:
            self.assertTrue(record["myanmar_qa"]["observation"])
            self.assertEqual(record["myanmar_qa"]["current_gloss"], record["shortlist_snapshot"]["burmese_meaning"])

    def test_examples_have_grammar_notes_but_no_originality_claim(self):
        _, _, packet = self.fresh()
        for record in packet["records"]:
            self.assertTrue(record["example_grammar_qa"]["grammar"])
            self.assertEqual(record["example_grammar_qa"]["originality_check"], "NOT_PERFORMED")

    def test_all_observations_are_dated_and_not_independent(self):
        _, _, packet = self.fresh()
        for record in packet["records"]:
            for obs in record["source_observations"]:
                self.assertEqual(obs["observed_on"], "2026-12-02")
                self.assertIs(obs["independent_review"], False)
                self.assertEqual(obs["direct_page_access"], "NOT_CONFIRMED_SEARCH_INDEX_ONLY")

    def test_existing_task_source_urls_dates_and_provenance_are_preserved(self):
        _, tasks, packet = self.fresh()
        task_by_id = {t["task_id"]: t for t in tasks["tasks"]}
        for record in packet["records"]:
            task = task_by_id[record["task_id"]]
            snapshot = {key: task.get(key) for key in ("source_blob_sha","shortlist_blob_sha","source_evidence_urls","source_observed_on","review_status","reviewer_assigned","reviewer_identity","reviewer_signed_at","approval")}
            self.assertEqual(record["task_snapshot"], snapshot)
            self.assertEqual(task["review_status"], "PENDING_INDEPENDENT_REVIEW")
            self.assertIs(task["approval"], False)
            self.assertIsNone(task["reviewer_assigned"])
            self.assertIsNone(task["reviewer_identity"])
            self.assertIsNone(task["reviewer_signed_at"])
            self.assertTrue(all(task[k] == "PENDING" for k in ("english_definition_review","myanmar_meaning_review","original_example_review","exact_sense_cefr_review","pronunciation_review","named_entity_review","legacy_wordnet_provenance_review","cross_level_conflict_review","unsubstantiated_cefr_risk_review")))

    def test_mutating_preexisting_task_source_provenance_is_rejected(self):
        s, t, p = self.fresh()
        next(task for task in t["tasks"] if task["task_id"] == "CEFR1000-A1-0024")["source_observed_on"] = "2099-01-01"
        self.assertTrue(validate_data(s, t, p))

    def test_wordnet_and_named_entity_clearance_are_not_claimed(self):
        _, _, packet = self.fresh()
        self.assertIs(packet["legacy_wordnet_context"]["headword_synset_mapping_performed"], False)
        self.assertEqual(packet["named_entity_screening"]["status"], "NOT_PERFORMED")

    def test_release_boundary_stays_blocked(self):
        _, _, packet = self.fresh()
        self.assertTrue(packet["release_boundary"]["editorial_hold"])
        self.assertEqual(packet["release_boundary"]["independent_approvals"], 0)
        self.assertFalse(packet["release_boundary"]["audio_generated_or_listened"])
        self.assertFalse(packet["release_boundary"]["physical_iphone_safari_review"])
        self.assertFalse(packet["release_boundary"]["production_deployment"])

    def test_adjacent_parent_mum_dad_candidates_are_not_inserted(self):
        s, _, packet = self.fresh()
        names = {x["headword"] for x in packet["adjacent_unlisted_candidates"]}
        self.assertEqual(names, {"parent","mum","dad"})
        self.assertFalse(any(e["word"] in names for e in s["entries"]))

    def test_missing_record_fails_exact_coverage(self):
        s, t, p = self.fresh()
        p["records"].pop()
        self.assertTrue(validate_data(s, t, p))

    def test_shortlist_snapshot_tampering_is_rejected(self):
        s, t, p = self.fresh()
        p["records"][0]["shortlist_snapshot"]["example_sentence"] = "Changed."
        self.assertTrue(validate_data(s, t, p))

    def test_fabricated_independent_approval_is_rejected(self):
        s, t, p = self.fresh()
        next(x for x in t["tasks"] if x["task_id"] == "CEFR1000-A1-0024")["approval"] = True
        self.assertTrue(validate_data(s, t, p))

    def test_fabricated_direct_page_access_is_rejected(self):
        s, t, p = self.fresh()
        p["records"][0]["source_observations"][0]["direct_page_access"] = "CONFIRMED"
        self.assertTrue(validate_data(s, t, p))

    def test_fabricated_release_deployment_is_rejected(self):
        s, t, p = self.fresh()
        p["release_boundary"]["production_deployment"] = True
        self.assertTrue(validate_data(s, t, p))

    def test_unlisted_candidate_insertion_is_rejected(self):
        s, t, p = self.fresh()
        s["entries"].append({"word":"parent","level":"A1","part_of_speech":"noun"})
        self.assertTrue(validate_data(s, t, p))

    def test_non_official_source_host_is_rejected(self):
        s, t, p = self.fresh()
        p["records"][0]["source_observations"][0]["source_url"] = "https://example.org/family"
        self.assertTrue(validate_data(s, t, p))

if __name__ == "__main__":
    unittest.main(verbosity=2)
