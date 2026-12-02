#!/usr/bin/env python3
"""Adversarial tests for the source-bound CEFR-1000 AI review register."""
from __future__ import annotations
import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "qa"))
from validate_cefr1000_ai_review_register import (
    A1_PACKET_PATH, A1_HOME_NOUNS_PACKET_PATH, A2_PACKET_PATH, B1_PACKET_PATH, B1_EARLY_PACKET_PATH, C1_PACKET_PATH, C1_NEXT_PACKET_PATH, C1_THIRD_PACKET_PATH, C1_FOURTH_PACKET_PATH, DIMENSIONS, PACKET_PATH, REGISTER_PATH, SHORTLIST_PATH,
    SOURCE_REGISTER_PATH, TASKS_PATH, read, validate_data
)

class AIReviewRegisterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shortlist = read(SHORTLIST_PATH)
        cls.tasks = read(TASKS_PATH)
        cls.source_register = read(SOURCE_REGISTER_PATH)
        cls.packet = read(PACKET_PATH)
        cls.a1_packet = read(A1_PACKET_PATH)
        cls.a1_home_nouns_packet = read(A1_HOME_NOUNS_PACKET_PATH)
        cls.a2_packet = read(A2_PACKET_PATH)
        cls.b1_packet = read(B1_PACKET_PATH)
        cls.b1_early_packet = read(B1_EARLY_PACKET_PATH)
        cls.c1_packet = read(C1_PACKET_PATH)
        cls.c1_next_packet = read(C1_NEXT_PACKET_PATH)
        cls.c1_third_packet = read(C1_THIRD_PACKET_PATH)
        cls.c1_fourth_packet = read(C1_FOURTH_PACKET_PATH)
        cls.register = read(REGISTER_PATH)

    def fresh(self):
        return tuple(copy.deepcopy(value) for value in (
            self.shortlist, self.tasks, self.source_register, self.packet,
            self.register, self.a1_packet, self.a2_packet, self.b1_packet, self.c1_packet, self.c1_next_packet, self.c1_third_packet
        ))

    def errors(self, values, c1_fourth_packet=None, a1_home_nouns_packet=None):
        s, t, sr, p, r, a1, a2, b1, c1, c1_next, c1_third = values
        fourth = copy.deepcopy(c1_fourth_packet if c1_fourth_packet is not None else self.c1_fourth_packet)
        home = copy.deepcopy(a1_home_nouns_packet if a1_home_nouns_packet is not None else self.a1_home_nouns_packet)
        return validate_data(s, t, sr, p, r, a1, a2, b1, c1, c1_next, c1_third, fourth, copy.deepcopy(self.b1_early_packet), home)

    def test_register_is_valid_and_not_release_ready(self):
        self.assertEqual(self.errors(self.fresh()), [])

    def test_exactly_200_entries_per_level(self):
        s, t, sr, p, r, a1, a2, b1, c1, c1_next, c1_third = self.fresh()
        for level in ("A1", "A2", "B1", "B2", "C1"):
            self.assertEqual(sum(x["level"] == level for x in s["entries"]), 200)
            self.assertEqual(sum(x["level"] == level for x in r["entries"]), 200)

    def test_one_hundred_five_records_are_ai_reviewed_across_all_five_levels(self):
        _, _, _, _, r, _, _, _, _, _, _ = self.fresh()
        reviewed = [x for x in r["entries"] if x["ai_review_status"] != "PENDING_AI_REVIEW"]
        self.assertEqual(len(reviewed), 105)
        self.assertEqual(sum(x["level"] == "A1" for x in reviewed), 20)
        self.assertEqual(sum(x["level"] == "A2" for x in reviewed), 15)
        self.assertEqual(sum(x["level"] == "B1" for x in reviewed), 20)
        self.assertEqual(sum(x["level"] == "B2" for x in reviewed), 10)
        self.assertEqual(sum(x["level"] == "C1" for x in reviewed), 40)
        self.assertTrue(all(x["ai_review_status"] == "AI_REVIEWED_HOLD" for x in reviewed))

    def test_a1_review_rows_are_bound_to_the_a1_common_verb_packet(self):
        _, _, _, _, r, a1, _, _, _, _, _ = self.fresh()
        packet_ids = {x["task_id"] for x in a1["records"]}
        rows = [x for x in r["entries"] if x["task_id"] in packet_ids and x["ai_review"] is not None]
        self.assertEqual({x["task_id"] for x in rows}, packet_ids)
        self.assertTrue(all(x["ai_review"]["source_packet_path"].endswith("A1-COMMON-VERB-EXACT-SENSE-TRIAGE.json") for x in rows))

    def test_a2_review_rows_are_bound_to_the_a2_cross_publisher_packet(self):
        _, _, _, _, r, _, a2, _, _, _, _ = self.fresh()
        packet_ids = {x["task_id"] for x in a2["records"] if x["task_id"] in {
            "CEFR1000-A2-0204", "CEFR1000-A2-0207", "CEFR1000-A2-0208", "CEFR1000-A2-0211",
            "CEFR1000-A2-0217", "CEFR1000-A2-0222", "CEFR1000-A2-0229", "CEFR1000-A2-0233",
            "CEFR1000-A2-0238", "CEFR1000-A2-0239", "CEFR1000-A2-0242", "CEFR1000-A2-0254",
            "CEFR1000-A2-0265", "CEFR1000-A2-0269", "CEFR1000-A2-0298"
        }}
        rows = [x for x in r["entries"] if x["level"] == "A2" and x["ai_review"] is not None]
        self.assertEqual({x["task_id"] for x in rows}, packet_ids)
        self.assertTrue(all(x["ai_review"]["source_packet_path"].endswith("A2-CROSS-PUBLISHER-EXACT-SENSE-TRIAGE.json") for x in rows))

    def test_b1_review_rows_are_bound_to_the_b1_next_tranche_packet(self):
        _, _, _, _, r, _, _, b1, _, _, _ = self.fresh()
        packet_ids = {x["task_id"] for x in b1["records"]}
        rows = [x for x in r["entries"] if x["task_id"] in packet_ids and x["ai_review"] is not None]
        self.assertEqual({x["task_id"] for x in rows}, packet_ids)
        self.assertEqual(len(rows), 10)
        self.assertTrue(all(x["ai_review_status"] == "AI_REVIEWED_HOLD" for x in rows))
        self.assertTrue(all(x["ai_review"]["source_packet_path"].endswith("B1-NEXT-TRANCHE-EXACT-SENSE-TRIAGE.json") for x in rows))


    def test_b1_early_tranche_rows_are_bound_to_the_early_packet(self):
        _, _, _, _, r, _, _, _, _, _, _ = self.fresh()
        packet_ids = {x["task_id"] for x in self.b1_early_packet["records"]}
        rows = [x for x in r["entries"] if x["task_id"] in packet_ids]
        self.assertEqual(len(rows), 10)
        self.assertEqual({x["task_id"] for x in rows}, packet_ids)
        self.assertTrue(all(x["ai_review_status"] == "AI_REVIEWED_HOLD" for x in rows))
        self.assertTrue(all(x["ai_review"]["source_packet_path"].endswith("B1-EARLY-TRANCHE-EXACT-SENSE-TRIAGE.json") for x in rows))

    def test_b1_packet_observation_tampering_fails(self):
        values = self.fresh()
        values[7]["records"][0]["source_observations"][0]["cefr_label"] = "C2"
        self.assertTrue(self.errors(values))

    def test_b1_packet_path_is_frozen(self):
        values = self.fresh()
        values[4]["frozen_inputs"]["b1_next_tranche_packet_path"] = "draft/other-packet.json"
        self.assertTrue(self.errors(values))

    def test_c1_review_rows_are_bound_to_the_c1_cross_publisher_packet(self):
        _, _, _, _, r, _, _, _, c1, _, _ = self.fresh()
        packet_ids = {x["task_id"] for x in c1["records"]}
        rows = [x for x in r["entries"] if x["task_id"] in packet_ids]
        self.assertEqual({x["task_id"] for x in rows}, packet_ids)
        self.assertEqual(len(rows), 10)
        self.assertTrue(all(x["ai_review_status"] == "AI_REVIEWED_HOLD" for x in rows))
        self.assertTrue(all(x["ai_review"]["source_packet_path"].endswith("C1-CROSS-PUBLISHER-EXACT-SENSE-TRIAGE.json") for x in rows))

    def test_c1_packet_observation_tampering_fails(self):
        values = self.fresh()
        values[8]["records"][0]["source_observations"][0]["cefr_label"] = "A1"
        self.assertTrue(self.errors(values))

    def test_c1_packet_path_is_frozen(self):
        values = self.fresh()
        values[4]["frozen_inputs"]["c1_cross_publisher_packet_path"] = "draft/other-packet.json"
        self.assertTrue(self.errors(values))

    def test_c1_next_review_rows_are_bound_to_the_c1_next_tranche_packet(self):
        _, _, _, _, r, _, _, _, _, c1_next, _ = self.fresh()
        packet_ids = {x["task_id"] for x in c1_next["records"]}
        rows = [x for x in r["entries"] if x["task_id"] in packet_ids]
        self.assertEqual({x["task_id"] for x in rows}, packet_ids)
        self.assertEqual(len(rows), 10)
        self.assertTrue(all(x["ai_review_status"] == "AI_REVIEWED_HOLD" for x in rows))
        self.assertTrue(all(x["ai_review"]["source_packet_path"].endswith("C1-NEXT-TRANCHE-EXACT-SENSE-TRIAGE.json") for x in rows))

    def test_c1_next_packet_observation_tampering_fails(self):
        values = self.fresh()
        values[9]["records"][0]["source_observations"][0]["cefr_label"] = "A1"
        self.assertTrue(self.errors(values))

    def test_c1_next_packet_path_is_frozen(self):
        values = self.fresh()
        values[4]["frozen_inputs"]["c1_next_tranche_packet_path"] = "draft/other-packet.json"
        self.assertTrue(self.errors(values))


    def test_c1_third_review_rows_are_bound_to_the_third_tranche_packet(self):
        _, _, _, _, r, _, _, _, _, _, c1_third = self.fresh()
        packet_ids = {x["task_id"] for x in c1_third["records"]}
        rows = [x for x in r["entries"] if x["task_id"] in packet_ids]
        self.assertEqual({x["task_id"] for x in rows}, packet_ids)
        self.assertEqual(len(rows), 10)
        self.assertTrue(all(x["ai_review_status"] == "AI_REVIEWED_HOLD" for x in rows))
        self.assertTrue(all(x["ai_review"]["source_packet_path"].endswith("C1-THIRD-TRANCHE-EXACT-SENSE-TRIAGE.json") for x in rows))

    def test_c1_third_packet_observation_tampering_fails(self):
        values = self.fresh()
        values[10]["records"][0]["source_observations"][0]["cefr_label"] = "A1"
        self.assertTrue(self.errors(values))

    def test_c1_third_packet_path_is_frozen(self):
        values = self.fresh()
        values[4]["frozen_inputs"]["c1_third_tranche_packet_path"] = "draft/other-packet.json"
        self.assertTrue(self.errors(values))

    def test_ai_pass_requires_all_dimensions_resolved(self):
        values = self.fresh()
        register = values[4]
        row = next(x for x in register["entries"] if x["task_id"] == "CEFR1000-A1-0031")
        row["ai_review_status"] = "AI_REVIEWED_PASS"
        row["ai_review"]["overall_verdict"] = "PASS"
        for dimension in row["ai_review"]["dimensions"].values():
            dimension["status"] = "PASS"
        register["counts_by_level"]["A1"]["hold"] = 19
        register["counts_by_level"]["A1"]["pass"] = 1
        register["summary"]["ai_reviewed_hold"] = 104
        register["summary"]["ai_reviewed_pass"] = 1
        self.assertEqual(self.errors(values), [])
        row["ai_review"]["dimensions"]["legacy_wordnet_provenance"]["status"] = "UNVERIFIED"
        self.assertTrue(self.errors(values))

    def test_ai_cannot_claim_independent_review(self):
        values = self.fresh()
        row = next(x for x in values[4]["entries"] if x["ai_review"] is not None)
        row["ai_review"]["independent_review"] = True
        self.assertTrue(self.errors(values))

    def test_ai_cannot_claim_human_signoff_or_approval(self):
        values = self.fresh()
        row = next(x for x in values[4]["entries"] if x["ai_review"] is not None)
        row["ai_review"]["human_signoff"] = True
        row["ai_review"]["approval"] = True
        self.assertTrue(self.errors(values))

    def test_ai_cannot_claim_release_eligibility(self):
        values = self.fresh()
        row = next(x for x in values[4]["entries"] if x["ai_review"] is not None)
        row["ai_review"]["release_eligible"] = True
        self.assertTrue(self.errors(values))

    def test_human_review_task_fields_stay_pending(self):
        values = self.fresh()
        task = next(x for x in values[1]["tasks"] if x["task_id"] == "CEFR1000-A1-0031")
        task["reviewer_identity"] = "invented"
        self.assertTrue(self.errors(values))

    def test_shortlist_snapshot_tampering_fails(self):
        values = self.fresh()
        row = next(x for x in values[4]["entries"] if x["task_id"] == "CEFR1000-A1-0031")
        row["input_snapshot"]["example_sentence"] = "Changed."
        self.assertTrue(self.errors(values))

    def test_pending_row_cannot_contain_an_ai_review(self):
        values = self.fresh()
        row = next(x for x in values[4]["entries"] if x["ai_review"] is None)
        row["ai_review"] = {"overall_verdict":"PASS"}
        self.assertTrue(self.errors(values))

    def test_missing_task_row_fails(self):
        values = self.fresh()
        values[4]["entries"].pop()
        self.assertTrue(self.errors(values))

    def test_missing_ai_dimension_fails(self):
        values = self.fresh()
        row = next(x for x in values[4]["entries"] if x["ai_review"] is not None)
        del row["ai_review"]["dimensions"][DIMENSIONS[0]]
        self.assertTrue(self.errors(values))

    def test_source_packet_binding_fails_when_changed(self):
        values = self.fresh()
        row = next(x for x in values[4]["entries"] if x["task_id"] == "CEFR1000-A1-0031")
        row["ai_review"]["source_packet_blob_sha"] = "0" * 40
        self.assertTrue(self.errors(values))

    def test_a1_packet_observation_tampering_fails(self):
        values = self.fresh()
        values[5]["records"][0]["source_observations"][0]["cefr_label"] = "C2"
        self.assertTrue(self.errors(values))

    def test_a1_packet_path_is_frozen(self):
        values = self.fresh()
        values[4]["frozen_inputs"]["a1_common_verb_packet_path"] = "draft/other-packet.json"
        self.assertTrue(self.errors(values))

    def test_a2_packet_observation_tampering_fails(self):
        values = self.fresh()
        values[6]["records"][0]["source_observations"][0]["cefr_label"] = "C2"
        self.assertTrue(self.errors(values))

    def test_a2_packet_path_is_frozen(self):
        values = self.fresh()
        values[4]["frozen_inputs"]["a2_cross_publisher_packet_path"] = "draft/other-packet.json"
        self.assertTrue(self.errors(values))


    def test_a1_home_noun_rows_are_bound_to_the_home_nouns_packet(self):
        values = self.fresh()
        r = values[4]
        home = self.a1_home_nouns_packet
        ids = {x["task_id"] for x in home["records"]}
        rows = [x for x in r["entries"] if x["task_id"] in ids and x["ai_review"] is not None]
        self.assertEqual({x["task_id"] for x in rows}, ids)
        self.assertEqual(len(rows), 10)
        self.assertTrue(all(x["ai_review_status"] == "AI_REVIEWED_HOLD" for x in rows))

    def test_a1_home_noun_oxford_scope_tampering_fails(self):
        values = self.fresh()
        home = copy.deepcopy(self.a1_home_nouns_packet)
        home["records"][0]["source_observations"][1]["label_scope"] = "EXACT_SENSE_CEFR"
        self.assertTrue(self.errors(values, a1_home_nouns_packet=home))

    def test_a1_home_noun_packet_path_and_sha_are_frozen(self):
        values = self.fresh()
        values[4]["frozen_inputs"]["a1_home_nouns_packet_path"] = "draft/other-packet.json"
        self.assertTrue(self.errors(values))
        values = self.fresh()
        values[4]["frozen_inputs"]["a1_home_nouns_packet_blob_sha"] = "0" * 40
        self.assertTrue(self.errors(values))

    def test_release_flags_remain_false(self):
        s, t, sr, p, r, a1, a2, b1, c1, c1_next, c1_third = self.fresh()
        entry = next(x for x in s["entries"] if x["word"] == "motor" and x["level"] == "B2")
        self.assertIs(entry["release_approved"], False)
        self.assertIs(entry["editorial_hold"], True)


    def test_c1_fourth_review_rows_are_bound_to_fourth_packet(self):
        _, _, _, _, r, _, _, _, _, _, _ = self.fresh()
        packet_ids = {x["task_id"] for x in self.c1_fourth_packet["records"]}
        rows = [x for x in r["entries"] if x["task_id"] in packet_ids]
        self.assertEqual({x["task_id"] for x in rows}, packet_ids)
        self.assertEqual(len(rows), 10)
        self.assertTrue(all(x["ai_review_status"] == "AI_REVIEWED_HOLD" for x in rows))
        self.assertTrue(all(x["ai_review"]["source_packet_path"].endswith("C1-FOURTH-TRANCHE-EXACT-SENSE-TRIAGE.json") for x in rows))

    def test_c1_fourth_packet_observation_tampering_fails(self):
        packet = copy.deepcopy(self.c1_fourth_packet)
        packet["records"][0]["source_observations"][0]["cefr_label"] = "C1"
        self.assertTrue(self.errors(self.fresh(), packet))

    def test_c1_fourth_packet_path_is_frozen(self):
        values = self.fresh()
        values[4]["frozen_inputs"]["c1_fourth_tranche_packet_path"] = "draft/other-packet.json"
        self.assertTrue(self.errors(values))

    def test_c1_fourth_packet_sha_is_frozen(self):
        values = self.fresh()
        values[4]["frozen_inputs"]["c1_fourth_tranche_packet_blob_sha"] = "0" * 40
        self.assertTrue(self.errors(values))

    def test_c1_fourth_ai_cannot_claim_independent_approval(self):
        values = self.fresh()
        row = next(x for x in values[4]["entries"] if x["task_id"] == "CEFR1000-C1-0821")
        row["ai_review"]["approval"] = True
        self.assertTrue(self.errors(values))

    def test_c1_fourth_human_task_stays_pending(self):
        values = self.fresh()
        task = next(x for x in values[1]["tasks"] if x["task_id"] == "CEFR1000-C1-0821")
        task["reviewer_identity"] = "invented"
        self.assertTrue(self.errors(values))

if __name__ == "__main__":
    unittest.main(verbosity=2)
