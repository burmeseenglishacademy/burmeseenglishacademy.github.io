#!/usr/bin/env python3
"""Adversarial tests for the C1 third-tranche evidence and no-approval boundary."""
from __future__ import annotations
import copy
import sys
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"/"qa"))
from validate_cefr1000_ai_review_register import SHORTLIST_PATH,TASKS_PATH,REGISTER_PATH,read
from audit_cefr1000_c1_third_tranche import PACKET_PATH,validate

class C1ThirdTrancheTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shortlist=read(SHORTLIST_PATH)
        cls.tasks=read(TASKS_PATH)
        cls.packet=read(PACKET_PATH)
        cls.register=read(REGISTER_PATH)
    def fresh(self):
        return tuple(copy.deepcopy(x) for x in (self.shortlist,self.tasks,self.packet,self.register))
    def errors(self,v):
        return validate(*v)
    def test_current_packet_is_valid_and_all_ten_remain_hold(self):
        v=self.fresh()
        self.assertEqual(self.errors(v),[])
        self.assertTrue(all(x["status"]=="AUTHOR_SIDE_OBSERVATION_NOT_REVIEWED" for x in v[2]["records"]))
    def test_exact_ten_ids_and_headwords(self):
        _,_,p,_=self.fresh()
        self.assertEqual(len(p["records"]),10)
        self.assertEqual({x["task_id"] for x in p["records"]},{f"CEFR1000-C1-{n:04d}" for n in range(811,821)})
    def test_cambridge_level_tampering_fails(self):
        v=self.fresh()
        v[2]["records"][0]["source_observations"][0]["cefr_label"]="C1"
        self.assertTrue(self.errors(v))
    def test_oxford_topic_code_cannot_be_a_cefr_label(self):
        v=self.fresh()
        ox=v[2]["records"][0]["source_observations"][1]
        ox["cefr_label"]="C1"
        ox["label_scope"]="EXACT_SENSE_CEFR"
        self.assertTrue(self.errors(v))
    def test_oxford_topic_label_scope_tampering_fails(self):
        v=self.fresh()
        v[2]["records"][1]["source_observations"][1]["label_scope"]="HEADWORD_POS_ONLY"
        self.assertTrue(self.errors(v))
    def test_shortlist_snapshot_tampering_fails(self):
        v=self.fresh()
        v[2]["records"][0]["shortlist_snapshot"]["burmese_meaning"]="wrong"
        self.assertTrue(self.errors(v))
    def test_human_approval_cannot_be_added(self):
        v=self.fresh()
        next(x for x in v[1]["tasks"] if x["task_id"]=="CEFR1000-C1-0811")["approval"]=True
        self.assertTrue(self.errors(v))
    def test_ai_cannot_claim_independent_review(self):
        v=self.fresh()
        next(x for x in v[3]["entries"] if x["task_id"]=="CEFR1000-C1-0811")["ai_review"]["independent_review"]=True
        self.assertTrue(self.errors(v))
    def test_ai_cannot_claim_release_eligibility(self):
        v=self.fresh()
        next(x for x in v[3]["entries"] if x["task_id"]=="CEFR1000-C1-0811")["ai_review"]["release_eligible"]=True
        self.assertTrue(self.errors(v))
    def test_source_date_tampering_fails(self):
        v=self.fresh()
        v[2]["records"][0]["source_observations"][0]["observed_on"]="2026-12-01"
        self.assertTrue(self.errors(v))
    def test_packet_cannot_claim_independent_signoff(self):
        v=self.fresh()
        v[2]["provenance"]["independent_signoff"]=True
        self.assertTrue(self.errors(v))
    def test_wordnet_and_named_entity_nonclaims_are_explicit(self):
        v=self.fresh()
        v[2]["limitations"]=[]
        self.assertTrue(self.errors(v))
    def test_c1_and_total_counts_are_exact(self):
        v=self.fresh()
        self.assertEqual(v[3]["counts_by_level"]["C1"],{"total":200,"ai_reviewed":40,"pending":160,"hold":40,"pass":0})
        self.assertEqual(v[3]["summary"],{"total":1000,"ai_reviewed":105,"pending_ai_review":895,"ai_reviewed_hold":105,"ai_reviewed_pass":0,"release_eligible":0})

if __name__=="__main__":
    unittest.main(verbosity=2)
