#!/usr/bin/env python3
"""Adversarial tests for B2 CEFR-1000 exact-sense evidence provenance."""
from __future__ import annotations

import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "qa"))
from audit_cefr1000_b2_core_exact_sense import (
    PACKET_PATH, SHORTLIST_PATH, TASKS_PATH, read_json, validate_data,
)


class B2CoreExactSenseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shortlist = read_json(SHORTLIST_PATH)
        cls.tasks = read_json(TASKS_PATH)
        cls.packet = read_json(PACKET_PATH)

    def fresh(self):
        return (copy.deepcopy(self.shortlist), copy.deepcopy(self.tasks),
                copy.deepcopy(self.packet))

    def test_packet_is_valid_and_unapproved(self):
        self.assertEqual(validate_data(*self.fresh()), [])

    def test_exactly_ten_expected_b2_records(self):
        s, t, p = self.fresh()
        self.assertEqual(len(p["records"]), 10)
        self.assertEqual({r["headword"] for r in p["records"]},
                         {"personality", "relief", "resistance", "retail", "shame",
                          "somewhat", "surely", "absolute", "advertising", "constant"})

    def test_all_records_remain_author_side(self):
        s, t, p = self.fresh()
        self.assertTrue(all(r["status"] == "AUTHOR_SIDE_OBSERVATION_NOT_REVIEWED"
                            for r in p["records"]))
        self.assertTrue(all(r["release_approval"] is False for r in p["records"]))

    def test_fabricated_approval_is_rejected(self):
        s, t, p = self.fresh()
        p["records"][0]["release_approval"] = True
        self.assertTrue(validate_data(s, t, p))

    def test_fabricated_reviewer_identity_is_rejected(self):
        s, t, p = self.fresh()
        p["records"][0]["independent_reviewer"] = "invented-reviewer"
        self.assertTrue(validate_data(s, t, p))

    def test_fabricated_independent_signoff_is_rejected(self):
        s, t, p = self.fresh()
        p["records"][0]["independent_signoff"] = True
        self.assertTrue(validate_data(s, t, p))

    def test_changed_cambridge_cefr_label_is_rejected(self):
        s, t, p = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "personality")
        r["source_observations"][0]["cefr_label"] = "C1"
        self.assertTrue(any("pinned publisher observation" in e
                            for e in validate_data(s, t, p)))

    def test_advertising_oxford_a2_conflict_is_pinned(self):
        s, t, p = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "advertising")
        self.assertTrue(any(o["cefr_label"] == "A2" for o in r["source_observations"]))
        r["source_observations"][1]["cefr_label"] = "B2"
        self.assertTrue(validate_data(s, t, p))

    def test_shame_cambridge_c1_oxford_b2_tension_is_pinned(self):
        s, t, p = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "shame")
        self.assertEqual({o["cefr_label"] for o in r["source_observations"]
                          if o["label_scope"] in {"EXACT_SENSE_CEFR", "HEADWORD_POS_ONLY"}},
                         {"B2", "C1"})

    def test_somewhat_unresolved_oxford_snippet_is_not_silently_removed(self):
        s, t, p = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "somewhat")
        self.assertTrue(any(o["label_scope"] == "UNRESOLVED_CONTRADICTORY_SEARCH_INDEX_SNIPPET"
                            for o in r["source_observations"]))

    def test_topic_taxonomy_is_not_cefr(self):
        s, t, p = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "resistance")
        obs = r["source_observations"][1]
        self.assertIsNone(obs["cefr_label"])
        self.assertEqual(obs["non_cefr_tag_type"], "TOPIC_TAXONOMY_NOT_CEFR")
        obs["cefr_label"] = "C1"
        self.assertTrue(validate_data(s, t, p))

    def test_intermediate_section_label_is_not_cefr(self):
        s, t, p = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "retail")
        obs = r["source_observations"][0]
        self.assertIsNone(obs["cefr_label"])
        self.assertEqual(obs["non_cefr_tag_type"], "DICTIONARY_SECTION_LABEL_NOT_CEFR")

    def test_direct_page_access_cannot_be_claimed(self):
        s, t, p = self.fresh()
        p["records"][0]["source_observations"][0]["direct_page_access"] = "CONFIRMED"
        self.assertTrue(any("direct publisher access" in e for e in validate_data(s, t, p)))

    def test_unofficial_source_domain_is_rejected(self):
        s, t, p = self.fresh()
        p["records"][0]["source_observations"][0]["source_url"] = "https://example.com/personality"
        self.assertTrue(any("official Cambridge/Oxford" in e for e in validate_data(s, t, p)))

    def test_task_source_url_must_be_present(self):
        s, t, p = self.fresh()
        task = next(x for x in t["tasks"] if x["task_id"] == "CEFR1000-B2-0601")
        task["source_evidence_urls"] = []
        self.assertTrue(any("packet source URL missing" in e for e in validate_data(s, t, p)))

    def test_source_observation_date_must_be_pinned(self):
        s, t, p = self.fresh()
        task = next(x for x in t["tasks"] if x["task_id"] == "CEFR1000-B2-0602")
        task["source_observed_on"] = "2026-11-30"
        self.assertTrue(any("observation date mismatch" in e for e in validate_data(s, t, p)))

    def test_shortlist_example_snapshot_is_pinned(self):
        s, t, p = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "constant")
        r["shortlist_snapshot"]["example_sentence"] = "The temperature remained constant."
        self.assertTrue(any("snapshot mismatch" in e for e in validate_data(s, t, p)))

    def test_editorial_hold_cannot_be_removed(self):
        s, t, p = self.fresh()
        entry = next(x for x in s["entries"] if x["word"] == "relief" and x["level"] == "B2")
        entry["editorial_hold"] = False
        self.assertTrue(any("editorial hold removed" in e for e in validate_data(s, t, p)))

    def test_wordnet_mapping_must_remain_unclaimed(self):
        s, t, p = self.fresh()
        p["legacy_wordnet_context"]["headword_synset_mapping_performed"] = True
        self.assertTrue(any("WordNet context" in e for e in validate_data(s, t, p)))

    def test_named_entity_screening_must_remain_pending(self):
        s, t, p = self.fresh()
        p["named_entity_screening"]["status"] = "COMPLETE"
        self.assertTrue(any("named-entity screening" in e for e in validate_data(s, t, p)))

    def test_review_dimensions_cannot_be_self_approved(self):
        s, t, p = self.fresh()
        task = next(x for x in t["tasks"] if x["task_id"] == "CEFR1000-B2-0603")
        task["exact_sense_cefr_review"] = "APPROVED"
        self.assertTrue(any("not PENDING" in e for e in validate_data(s, t, p)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
