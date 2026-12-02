#!/usr/bin/env python3
"""Adversarial tests for B2 CEFR-1000 third-tranche evidence integrity."""
from __future__ import annotations
import copy,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"/"qa"))
from audit_cefr1000_b2_third_tranche import EXPECTED,PACKET_PATH,SHORTLIST_PATH,TASKS_PATH,read,validate_data

class B2ThirdTrancheTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.shortlist=read(SHORTLIST_PATH); cls.tasks=read(TASKS_PATH); cls.packet=read(PACKET_PATH)
 def fresh(self):
  return copy.deepcopy(self.shortlist),copy.deepcopy(self.tasks),copy.deepcopy(self.packet)
 def test_packet_valid_and_unapproved(self):
  self.assertEqual(validate_data(*self.fresh()),[])
 def test_exact_ten_expected_records(self):
  _,_,p=self.fresh()
  self.assertEqual({r["headword"] for r in p["records"]},set(EXPECTED))
 def test_all_records_remain_author_side(self):
  _,_,p=self.fresh()
  self.assertTrue(all(r["status"]=="AUTHOR_SIDE_OBSERVATION_NOT_REVIEWED" for r in p["records"]))
  self.assertTrue(all(r["release_approval"] is False for r in p["records"]))
 def test_two_exact_b2_alignments(self):
  _,_,p=self.fresh()
  self.assertEqual(p["counts"]["cambridge_exact_sense_b2_alignments"],2)
 def test_seven_b2_lane_challenges(self):
  _,_,p=self.fresh()
  self.assertEqual(p["counts"]["lower_level_or_selected_sense_conflict_challenges"],7)
 def test_broad_b1_exact_sense_not_overridden_by_oxford_b2_headword(self):
  _,_,p=self.fresh()
  r=next(x for x in p["records"] if x["headword"]=="broad")
  self.assertTrue(any(o["cefr_label"]=="B1" and o["label_scope"].startswith("EXACT_SENSE") for o in r["source_observations"]))
  self.assertTrue(any(o["cefr_label"]=="B2" and o["label_scope"]=="HEADWORD_POS_ONLY" for o in r["source_observations"]))
 def test_heavily_b1_selected_intensity_sense(self):
  _,_,p=self.fresh()
  r=next(x for x in p["records"] if x["headword"]=="heavily")
  self.assertEqual(r["candidate_level_assessment"],"B2_CHALLENGED_CAMBRIDGE_B1_AND_OXFORD_B1_SELECTED_DEGREE_SENSE")
 def test_hide_b1_and_oxford_a2_not_b2(self):
  _,_,p=self.fresh()
  r=next(x for x in p["records"] if x["headword"]=="hide")
  self.assertEqual({o["cefr_label"] for o in r["source_observations"]},{"A2","B1"})
 def test_print_c2_noun_not_b2_verb(self):
  _,_,p=self.fresh()
  r=next(x for x in p["records"] if x["headword"]=="print")
  self.assertTrue(any(o["cefr_label"]=="C2" and o["label_scope"]=="EXACT_SENSE_CEFR_SELECTED_TEXT_NOUN" for o in r["source_observations"]))
 def test_reporting_unsubstantiated_not_inferred_from_report(self):
  _,_,p=self.fresh()
  r=next(x for x in p["records"] if x["headword"]=="reporting")
  self.assertTrue(r["candidate_level_assessment"].startswith("B2_UNSUBSTANTIATED_"))
  self.assertTrue(all(o["cefr_label"] is None for o in r["source_observations"]))
 def test_closely_selected_c1_careful_sense_not_b2_relation_sense(self):
  _,_,p=self.fresh()
  r=next(x for x in p["records"] if x["headword"]=="closely")
  self.assertTrue(any(o["cefr_label"]=="C1" and "CAREFULLY" in o["label_scope"] for o in r["source_observations"]))
  self.assertTrue(any(o["cefr_label"]=="B2" and "RELATIONSHIP" in o["label_scope"] for o in r["source_observations"]))
 def test_constantly_and_motor_are_b2_alignment_leads(self):
  _,_,p=self.fresh()
  for word in ("constantly","motor"):
   r=next(x for x in p["records"] if x["headword"]==word)
   self.assertTrue(r["candidate_level_assessment"].startswith("B2_CAMBRIDGE_B2_"))
 def test_contest_b1_noun_sense_not_promoted_by_oxford_pos_marker(self):
  _,_,p=self.fresh()
  r=next(x for x in p["records"] if x["headword"]=="contest")
  self.assertTrue(any(o["cefr_label"]=="B1" and "COMPETITION_NOUN" in o["label_scope"] for o in r["source_observations"]))
 def test_hardly_b1_not_b2(self):
  _,_,p=self.fresh()
  r=next(x for x in p["records"] if x["headword"]=="hardly")
  self.assertTrue(all(o["cefr_label"]=="B1" for o in r["source_observations"]))
 def test_cambridge_direct_access_not_fabricated(self):
  s,t,p=self.fresh()
  r=next(x for x in p["records"] if x["headword"]=="motor")
  next(o for o in r["source_observations"] if o["publisher"]=="Cambridge University Press")["direct_page_access"]="CONFIRMED"
  self.assertTrue(validate_data(s,t,p))
 def test_oxford_headword_only_not_exact_sense(self):
  s,t,p=self.fresh()
  r=next(x for x in p["records"] if x["headword"]=="motor")
  next(o for o in r["source_observations"] if o["publisher"]=="Oxford University Press")["label_scope"]="EXACT_SENSE_CEFR"
  self.assertTrue(validate_data(s,t,p))
 def test_source_url_host_tampering_rejected(self):
  s,t,p=self.fresh(); p["records"][0]["source_observations"][0]["source_url"]="https://example.org/fake"
  self.assertTrue(validate_data(s,t,p))
 def test_source_date_tampering_rejected(self):
  s,t,p=self.fresh(); p["records"][0]["source_observations"][0]["observed_on"]="2026-12-01"
  self.assertTrue(validate_data(s,t,p))
 def test_shortlist_snapshot_tampering_rejected(self):
  s,t,p=self.fresh(); p["records"][0]["shortlist_snapshot"]["example_sentence"]="Invented."
  self.assertTrue(validate_data(s,t,p))
 def test_editorial_hold_removal_rejected(self):
  s,t,p=self.fresh(); e=next(x for x in s["entries"] if x["word"]=="broad" and x["level"]=="B2"); e["editorial_hold"]=False
  self.assertTrue(validate_data(s,t,p))
 def test_review_approval_flag_tampering_rejected(self):
  s,t,p=self.fresh(); e=next(x for x in s["entries"] if x["word"]=="motor" and x["level"]=="B2"); e["release_approved"]=True
  self.assertTrue(validate_data(s,t,p))
 def test_reviewer_identity_fabrication_rejected(self):
  s,t,p=self.fresh(); p["records"][0]["independent_reviewer"]="invented"
  self.assertTrue(validate_data(s,t,p))
 def test_reviewer_signature_fabrication_rejected(self):
  s,t,p=self.fresh(); p["records"][0]["independent_signoff"]=True
  self.assertTrue(validate_data(s,t,p))
 def test_review_task_reviewer_fields_must_remain_empty(self):
  s,t,p=self.fresh(); row=next(x for x in t["tasks"] if x["task_id"]=="CEFR1000-B2-0625"); row["reviewer_identity"]="invented"
  self.assertTrue(validate_data(s,t,p))
 def test_review_task_dimension_cannot_be_self_approved(self):
  s,t,p=self.fresh(); row=next(x for x in t["tasks"] if x["task_id"]=="CEFR1000-B2-0625"); row["exact_sense_cefr_review"]="APPROVED"
  self.assertTrue(validate_data(s,t,p))
 def test_wordnet_mapping_cannot_be_claimed(self):
  s,t,p=self.fresh(); p["legacy_wordnet_context"]["headword_synset_mapping_performed"]=True
  self.assertTrue(validate_data(s,t,p))
 def test_named_entity_screening_cannot_be_claimed(self):
  s,t,p=self.fresh(); p["named_entity_screening"]["status"]="COMPLETE"
  self.assertTrue(validate_data(s,t,p))
 def test_global_approval_boundary_cannot_be_weakened(self):
  s,t,p=self.fresh(); p["global_review_boundary"]["editorial_hold_must_remain"]=False
  self.assertTrue(validate_data(s,t,p))

if __name__=="__main__":
 unittest.main(verbosity=2)
