#!/usr/bin/env python3
"""Adversarial tests for the C1 fourth-tranche source and no-approval boundary."""
from __future__ import annotations
import copy
import sys
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "qa"))
from validate_cefr1000_ai_review_register import SHORTLIST_PATH, TASKS_PATH, REGISTER_PATH, read
from audit_cefr1000_c1_fourth_tranche import PACKET_PATH, validate

class C1FourthTrancheTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shortlist = read(SHORTLIST_PATH)
        cls.tasks = read(TASKS_PATH)
        cls.packet = read(PACKET_PATH)
        cls.register = read(REGISTER_PATH)

    def fresh(self):
        return tuple(copy.deepcopy(x) for x in (self.shortlist, self.tasks, self.packet, self.register))

    def errors(self, values):
        return validate(values[0], values[1], values[2], values[3])

    def test_current_packet_is_valid_and_all_ten_remain_hold(self):
        v = self.fresh()
        self.assertEqual(self.errors(v), [])
        self.assertTrue(all(x["status"] == "AUTHOR_SIDE_OBSERVATION_NOT_REVIEWED" for x in v[2]["records"]))

    def test_exact_ten_ids_and_headwords(self):
        _, _, p, _ = self.fresh()
        self.assertEqual(len(p["records"]), 10)
        self.assertEqual({x["task_id"] for x in p["records"]}, {
            "CEFR1000-C1-0821", "CEFR1000-C1-0822", "CEFR1000-C1-0823", "CEFR1000-C1-0824",
            "CEFR1000-C1-0825", "CEFR1000-C1-0836", "CEFR1000-C1-0837", "CEFR1000-C1-0838",
            "CEFR1000-C1-0839", "CEFR1000-C1-0840"
        })

    def test_cambridge_level_tampering_fails(self):
        v = list(self.fresh())
        v[2] = copy.deepcopy(v[2])
        next(x for x in v[2]["records"] if x["headword"] == "terrorism")["source_observations"][0]["cefr_label"] = "C1"
        self.assertTrue(self.errors(v))

    def test_oxford_topic_tag_cannot_be_promoted_to_cefr(self):
        v = list(self.fresh())
        v[2] = copy.deepcopy(v[2])
        obs = next(o for x in v[2]["records"] if x["headword"] == "treasury" for o in x["source_observations"] if o["publisher"] == "Oxford University Press")
        obs["cefr_label"] = "C2"
        self.assertTrue(self.errors(v))

    def test_shortlist_snapshot_tampering_fails(self):
        v = list(self.fresh())
        v[2] = copy.deepcopy(v[2])
        v[2]["records"][0]["shortlist_snapshot"]["burmese_meaning"] = "wrong"
        self.assertTrue(self.errors(v))

    def test_human_approval_cannot_be_added(self):
        v = list(self.fresh())
        v[1] = copy.deepcopy(v[1])
        next(x for x in v[1]["tasks"] if x["task_id"] == "CEFR1000-C1-0821")["approval"] = True
        self.assertTrue(self.errors(v))

    def test_ai_cannot_claim_independent_review(self):
        v = list(self.fresh())
        v[3] = copy.deepcopy(v[3])
        next(x for x in v[3]["entries"] if x["task_id"] == "CEFR1000-C1-0821")["ai_review"]["independent_review"] = True
        self.assertTrue(self.errors(v))

    def test_ai_cannot_claim_release_eligibility(self):
        v = list(self.fresh())
        v[3] = copy.deepcopy(v[3])
        next(x for x in v[3]["entries"] if x["task_id"] == "CEFR1000-C1-0821")["ai_review"]["release_eligible"] = True
        self.assertTrue(self.errors(v))

    def test_source_date_tampering_fails(self):
        v = list(self.fresh())
        v[2] = copy.deepcopy(v[2])
        v[2]["records"][0]["source_observations"][0]["observed_on"] = "2026-12-03"
        self.assertTrue(self.errors(v))

    def test_wordnet_limitation_cannot_be_removed(self):
        v = list(self.fresh())
        v[2] = copy.deepcopy(v[2])
        v[2]["limitations"] = [x for x in v[2]["limitations"] if "WordNet" not in x]
        self.assertTrue(self.errors(v))

    def test_named_entity_limitation_cannot_be_removed(self):
        v = list(self.fresh())
        v[2] = copy.deepcopy(v[2])
        v[2]["limitations"] = [x for x in v[2]["limitations"] if "Named-entity" not in x]
        self.assertTrue(self.errors(v))

    def test_missing_source_url_fails(self):
        v = list(self.fresh())
        v[2] = copy.deepcopy(v[2])
        v[2]["records"][0]["source_observations"][0]["source_url"] = ""
        self.assertTrue(self.errors(v))

    def test_register_source_sha_tampering_fails(self):
        v = list(self.fresh())
        v[3] = copy.deepcopy(v[3])
        next(x for x in v[3]["entries"] if x["task_id"] == "CEFR1000-C1-0821")["ai_review"]["source_packet_blob_sha"] = "0" * 40
        self.assertTrue(self.errors(v))

    def test_duplicate_record_fails(self):
        v = list(self.fresh())
        v[2] = copy.deepcopy(v[2])
        v[2]["records"][1]["task_id"] = v[2]["records"][0]["task_id"]
        self.assertTrue(self.errors(v))

    def test_task_must_remain_pending(self):
        v = list(self.fresh())
        v[1] = copy.deepcopy(v[1])
        next(x for x in v[1]["tasks"] if x["task_id"] == "CEFR1000-C1-0821")["english_definition_review"] = "APPROVED"
        self.assertTrue(self.errors(v))


    def test_historical_observation_dates_are_preserved(self):
        _, _, p, _ = self.fresh()
        dates = {o["observed_on"] for r in p["records"] for o in r["source_observations"]}
        self.assertEqual(dates, {"2026-11-02", "2026-12-01", "2026-12-02"})

    def test_historical_packet_sha_tampering_fails(self):
        v = list(self.fresh())
        v[2] = copy.deepcopy(v[2])
        obs = next(o for r in v[2]["records"] for o in r["source_observations"] if o.get("historical_packet_path"))
        obs["historical_packet_blob_sha"] = "0" * 40
        self.assertTrue(self.errors(v))

    def test_treasury_named_institution_surface_is_required(self):
        v = list(self.fresh())
        v[2] = copy.deepcopy(v[2])
        obs = next(o for r in v[2]["records"] if r["headword"] == "treasury" for o in r["source_observations"] if o.get("surface_form") == "the Treasury")
        obs["surface_form"] = "treasury"
        self.assertTrue(self.errors(v))

    def test_warrant_historical_direct_open_line_range_is_required(self):
        v = list(self.fresh())
        v[2] = copy.deepcopy(v[2])
        obs = next(o for r in v[2]["records"] if r["headword"] == "warrant" for o in r["source_observations"] if o.get("line_range_start") == 88)
        obs["line_range_start"] = 0
        self.assertTrue(self.errors(v))


    def test_oxford_5000_pdf_line_and_open_reference_are_pinned(self):
        _, _, p, _ = self.fresh()
        terrorism = next(r for r in p["records"] if r["headword"] == "terrorism")
        pdf = next(o for o in terrorism["source_observations"] if o["resource"] == "The Oxford 5000 by CEFR level static PDF")
        self.assertEqual(pdf["pdf_line"], 1851)
        self.assertEqual(pdf["retrieval_ref"], "turn483084view0")
        self.assertEqual(pdf["direct_open_ref"], "turn769929view0")

    def test_oxford_5000_pdf_line_tampering_fails(self):
        v = list(self.fresh())
        v[2] = copy.deepcopy(v[2])
        pdf = next(o for r in v[2]["records"] if r["headword"] == "terrorism" for o in r["source_observations"] if o["resource"] == "The Oxford 5000 by CEFR level static PDF")
        pdf["pdf_line"] = 1850
        self.assertTrue(self.errors(v))

    def test_treasury_missing_label_is_not_c2(self):
        v = self.fresh()
        treasury = next(x for x in v[2]["records"] if x["headword"] == "treasury")
        self.assertTrue(all(o["cefr_label"] is None for o in treasury["source_observations"]))

if __name__ == "__main__":
    unittest.main(verbosity=2)
