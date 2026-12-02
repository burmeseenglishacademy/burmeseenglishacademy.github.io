#!/usr/bin/env python3
"""Adversarial source and no-approval tests for the C1 cross-publisher tranche."""
from __future__ import annotations
import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "qa"))
from validate_cefr1000_ai_review_register import SHORTLIST_PATH, TASKS_PATH, REGISTER_PATH, C1_PACKET_PATH, read
from audit_cefr1000_c1_cross_publisher_tranche import validate_c1_data

class C1CrossPublisherTrancheTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shortlist = read(SHORTLIST_PATH)
        cls.tasks = read(TASKS_PATH)
        cls.packet = read(C1_PACKET_PATH)
        cls.register = read(REGISTER_PATH)

    def fresh(self):
        return tuple(copy.deepcopy(x) for x in (self.shortlist, self.tasks, self.packet, self.register))

    def errors(self, values):
        return validate_c1_data(*values)

    def test_current_packet_is_valid_and_all_ten_remain_hold(self):
        s,t,p,r=self.fresh()
        self.assertEqual(self.errors((s,t,p,r)), [])
        self.assertTrue(all(x["status"] == "AUTHOR_SIDE_OBSERVATION_NOT_REVIEWED" for x in p["records"]))

    def test_exact_ten_task_ids_and_headwords(self):
        _,_,p,_=self.fresh()
        self.assertEqual(len(p["records"]),10)
        self.assertEqual({x["task_id"] for x in p["records"]},{f"CEFR1000-C1-{n:04d}" for n in range(826,836)})

    def test_cambridge_label_tampering_fails(self):
        values=self.fresh()
        values[2]["records"][0]["source_observations"][0]["cefr_label"]="A1"
        self.assertTrue(self.errors(values))

    def test_oxford_scope_tampering_fails(self):
        values=self.fresh()
        row=next(x for x in values[2]["records"] if x["headword"]=="asset")
        ox=next(x for x in row["source_observations"] if x["publisher"]=="Oxford University Press")
        ox["label_scope"]="EXACT_SENSE_CEFR"
        self.assertTrue(self.errors(values))

    def test_shortlist_snapshot_tampering_fails(self):
        values=self.fresh()
        values[2]["records"][0]["shortlist_snapshot"]["burmese_meaning"]="wrong"
        self.assertTrue(self.errors(values))

    def test_human_review_cannot_be_marked_approved(self):
        values=self.fresh()
        next(x for x in values[1]["tasks"] if x["task_id"]=="CEFR1000-C1-0826")["approval"]=True
        self.assertTrue(self.errors(values))

    def test_ai_cannot_claim_independent_signoff(self):
        values=self.fresh()
        next(x for x in values[3]["entries"] if x["task_id"]=="CEFR1000-C1-0826")["ai_review"]["independent_review"]=True
        self.assertTrue(self.errors(values))

    def test_ai_cannot_claim_release_eligibility(self):
        values=self.fresh()
        next(x for x in values[3]["entries"] if x["task_id"]=="CEFR1000-C1-0826")["ai_review"]["release_eligible"]=True
        self.assertTrue(self.errors(values))

    def test_source_observation_date_is_required(self):
        values=self.fresh()
        values[2]["records"][0]["source_observations"][0]["observed_on"]="2026-12-01"
        self.assertTrue(self.errors(values))

    def test_packet_cannot_claim_independent_review(self):
        values=self.fresh()
        values[2]["provenance"]["independent_signoff"]=True
        self.assertTrue(self.errors(values))

if __name__ == "__main__":
    unittest.main(verbosity=2)
