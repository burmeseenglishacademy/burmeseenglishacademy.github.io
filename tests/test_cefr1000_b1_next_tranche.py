#!/usr/bin/env python3
"""Adversarial tests for B1 next-tranche exact-sense and AI-HOLD evidence integrity."""
from __future__ import annotations
import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "qa"))
from audit_cefr1000_b1_next_tranche import (
    EXPECTED, PACKET_PATH, REGISTER_PATH, SHORTLIST_PATH, TASKS_PATH, read, validate_data
)

class B1NextTrancheTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shortlist = read(SHORTLIST_PATH)
        cls.tasks = read(TASKS_PATH)
        cls.packet = read(PACKET_PATH)
        cls.register = read(REGISTER_PATH)

    def fresh(self):
        return tuple(copy.deepcopy(x) for x in (self.shortlist, self.tasks, self.packet, self.register))

    def errors(self, values):
        return validate_data(*values)

    def test_packet_valid_and_all_ten_held(self):
        self.assertEqual(self.errors(self.fresh()), [])

    def test_exact_ten_headwords_and_task_ids(self):
        _, _, p, _ = self.fresh()
        self.assertEqual({r["headword"] for r in p["records"]}, set(EXPECTED))
        self.assertEqual({r["task_id"] for r in p["records"]}, {v[0] for v in EXPECTED.values()})

    def test_cambridge_and_oxford_labels_are_pinned(self):
        _, _, p, _ = self.fresh()
        for r in p["records"]:
            c = next(o for o in r["source_observations"] if o["publisher"] == "Cambridge University Press")
            x = next(o for o in r["source_observations"] if o["publisher"] == "Oxford University Press")
            _, expected_c, expected_x = EXPECTED[r["headword"]]
            self.assertEqual(c["cefr_label"], expected_c)
            self.assertEqual(x["cefr_label"], expected_x)

    def test_oxford_is_not_misrepresented_as_exact_sense(self):
        _, _, p, _ = self.fresh()
        for r in p["records"]:
            ox = next(o for o in r["source_observations"] if o["publisher"] == "Oxford University Press")
            if ox["cefr_label"] is not None:
                self.assertEqual(ox["label_scope"], "HEADWORD_POS_ONLY")

    def test_civil_example_sense_mismatch_is_recorded(self):
        _, _, p, _ = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "civil")
        self.assertIn("civil rights", r["candidate_level_assessment"])

    def test_none_agreement_note_is_recorded(self):
        _, _, p, _ = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "none")
        self.assertIn("plural agreement", r["candidate_level_assessment"])

    def test_ship_is_not_promoted_to_b1(self):
        _, _, p, _ = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "ship")
        self.assertIn("A2", r["candidate_level_assessment"])

    def test_worst_pos_and_level_conflicts_are_recorded(self):
        _, _, p, _ = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "worst")
        self.assertTrue(any("noun" in x and "adverb" in x for x in r["cross_level_and_sense_risks"]))

    def test_band_music_sense_is_flagged_as_a1(self):
        _, _, p, _ = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "band")
        self.assertIn("A1", r["candidate_level_assessment"])

    def test_fan_device_and_admirer_senses_are_distinguished(self):
        _, _, p, _ = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "fan")
        self.assertTrue(any("admirer" in x for x in r["cross_level_and_sense_risks"]))

    def test_lack_noun_b1_and_verb_b2_are_distinguished(self):
        _, _, p, _ = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "lack")
        self.assertIn("B1", r["candidate_level_assessment"])
        self.assertTrue(any("verb sense B2" in x for x in r["cross_level_and_sense_risks"]))

    def test_multiple_missing_label_is_not_inferred(self):
        _, _, p, _ = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "multiple")
        self.assertIn("no CEFR label", r["candidate_level_assessment"])

    def test_operation_sense_mismatch_is_recorded(self):
        _, _, p, _ = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "operation")
        self.assertIn("not identical", r["candidate_level_assessment"])

    def test_organization_publisher_disagreement_is_recorded(self):
        _, _, p, _ = self.fresh()
        r = next(x for x in p["records"] if x["headword"] == "organization")
        self.assertIn("discrepancy", r["candidate_level_assessment"])

    def test_direct_page_access_is_never_claimed(self):
        _, _, p, _ = self.fresh()
        self.assertTrue(all(o["direct_page_access"] == "NOT_CONFIRMED_DIRECT_PAGE_OPEN" for r in p["records"] for o in r["source_observations"]))

    def test_fabricated_reviewer_is_rejected(self):
        s, t, p, r = self.fresh()
        p["provenance"]["independent_reviewer"] = "invented"
        self.assertTrue(self.errors((s,t,p,r)))

    def test_fabricated_signoff_is_rejected(self):
        s, t, p, r = self.fresh()
        p["provenance"]["independent_signoff"] = True
        self.assertTrue(self.errors((s,t,p,r)))

    def test_wordnet_mapping_claim_is_rejected(self):
        s, t, p, r = self.fresh()
        p["legacy_wordnet_context"]["headword_synset_mapping_performed"] = True
        self.assertTrue(self.errors((s,t,p,r)))

    def test_named_entity_screening_claim_is_rejected(self):
        s, t, p, r = self.fresh()
        p["named_entity_screening"]["status"] = "COMPLETED"
        self.assertTrue(self.errors((s,t,p,r)))

    def test_canonical_human_approval_is_rejected(self):
        s, t, p, r = self.fresh()
        next(x for x in t["tasks"] if x["task_id"] == "CEFR1000-B1-0411")["approval"] = True
        self.assertTrue(self.errors((s,t,p,r)))

    def test_ai_pass_is_rejected(self):
        s, t, p, r = self.fresh()
        row = next(x for x in r["entries"] if x["task_id"] == "CEFR1000-B1-0411")
        row["ai_review_status"] = "AI_REVIEWED_PASS"
        self.assertTrue(self.errors((s,t,p,r)))

    def test_register_packet_sha_tampering_is_rejected(self):
        s, t, p, r = self.fresh()
        r["frozen_inputs"]["b1_next_tranche_packet_blob_sha"] = "0" * 40
        self.assertTrue(self.errors((s,t,p,r)))

    def test_source_url_tampering_is_rejected(self):
        s, t, p, r = self.fresh()
        p["records"][0]["source_observations"][0]["source_url"] = "http://example.com"
        self.assertTrue(self.errors((s,t,p,r)))

    def test_missing_source_observation_is_rejected(self):
        s, t, p, r = self.fresh()
        p["records"][0]["source_observations"].pop()
        self.assertTrue(self.errors((s,t,p,r)))

if __name__ == "__main__":
    unittest.main(verbosity=2)
