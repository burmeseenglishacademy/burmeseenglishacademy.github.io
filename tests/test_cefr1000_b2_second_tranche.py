#!/usr/bin/env python3
"""Adversarial tests for B2 CEFR-1000 second-tranche evidence integrity."""
from __future__ import annotations
import copy, sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"/"qa"))
from audit_cefr1000_b2_second_tranche import PACKET_PATH,SHORTLIST_PATH,TASKS_PATH,read,validate_data

class B2SecondTrancheTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.shortlist=read(SHORTLIST_PATH); cls.tasks=read(TASKS_PATH); cls.packet=read(PACKET_PATH)
 def fresh(self):
  return copy.deepcopy(self.shortlist),copy.deepcopy(self.tasks),copy.deepcopy(self.packet)
 def test_packet_valid_and_unapproved(self):
  self.assertEqual(validate_data(*self.fresh()),[])
 def test_exact_ten_expected_records(self):
  _,_,p=self.fresh()
  self.assertEqual({r["headword"] for r in p["records"]},{"client","incident","expansion","significantly","widely","sight","manage","quit","attractive","height"})
 def test_five_alignment_and_five_challenge_counts(self):
  _,_,p=self.fresh()
  self.assertEqual(p["counts"]["cambridge_exact_sense_b2_alignments"],5)
  self.assertEqual(p["counts"]["lower_level_or_sense_conflict_challenges"],5)
 def test_all_records_author_side(self):
  _,_,p=self.fresh()
  self.assertTrue(all(r["status"]=="AUTHOR_SIDE_OBSERVATION_NOT_REVIEWED" for r in p["records"]))
  self.assertTrue(all(r["release_approval"] is False for r in p["records"]))
 def test_lower_level_sight_evidence_pinned(self):
  _,_,p=self.fresh()
  r=next(x for x in p["records"] if x["headword"]=="sight")
  self.assertTrue(any(o["cefr_label"]=="B1" and o["label_scope"]=="EXACT_SENSE_CEFR" for o in r["source_observations"]))
 def test_manage_b1_not_promoted_to_b2(self):
  _,_,p=self.fresh()
  r=next(x for x in p["records"] if x["headword"]=="manage")
  self.assertTrue(r["candidate_level_assessment"].startswith("B2_CHALLENGED_"))
 def test_attractive_separate_b2_sense_not_used_for_visual_example(self):
  _,_,p=self.fresh()
  r=next(x for x in p["records"] if x["headword"]=="attractive")
  self.assertTrue(any(o["cefr_label"]=="A2" and o["label_scope"]=="EXACT_SENSE_CEFR_SELECTED_VISUAL_SENSE" for o in r["source_observations"]))
  self.assertTrue(any(o["cefr_label"]=="B2" and o["label_scope"]=="SEPARATE_SENSE_CEFR_NOT_SELECTED_EXAMPLE" for o in r["source_observations"]))
 def test_fabricated_release_approval_rejected(self):
  s,t,p=self.fresh(); p["records"][0]["release_approval"]=True
  self.assertTrue(validate_data(s,t,p))
 def test_fabricated_reviewer_identity_rejected(self):
  s,t,p=self.fresh(); p["records"][0]["independent_reviewer"]="invented"
  self.assertTrue(validate_data(s,t,p))
 def test_fabricated_signoff_rejected(self):
  s,t,p=self.fresh(); p["records"][0]["independent_signoff"]=True
  self.assertTrue(validate_data(s,t,p))
 def test_changed_publisher_cefr_label_rejected(self):
  s,t,p=self.fresh(); p["records"][0]["source_observations"][0]["cefr_label"]="C1"
  self.assertTrue(validate_data(s,t,p))
 def test_direct_access_cannot_be_fabricated(self):
  s,t,p=self.fresh()
  r=next(x for x in p["records"] if x["headword"]=="client")
  r["source_observations"][0]["direct_page_access"]="CONFIRMED"
  self.assertTrue(validate_data(s,t,p))
 def test_missing_task_source_url_rejected(self):
  s,t,p=self.fresh(); task=next(x for x in t["tasks"] if x["task_id"]=="CEFR1000-B2-0613")
  task["source_evidence_urls"]=[]
  self.assertTrue(validate_data(s,t,p))
 def test_wrong_observation_date_rejected(self):
  s,t,p=self.fresh(); task=next(x for x in t["tasks"] if x["task_id"]=="CEFR1000-B2-0616")
  task["source_observed_on"]="2026-11-30"
  self.assertTrue(validate_data(s,t,p))
 def test_shortlist_snapshot_tamper_rejected(self):
  s,t,p=self.fresh(); p["records"][0]["shortlist_snapshot"]["example_sentence"]="Invented example."
  self.assertTrue(validate_data(s,t,p))
 def test_editorial_hold_removal_rejected(self):
  s,t,p=self.fresh(); e=next(x for x in s["entries"] if x["word"]=="client" and x["level"]=="B2")
  e["editorial_hold"]=False
  self.assertTrue(validate_data(s,t,p))
 def test_wordnet_mapping_cannot_be_claimed(self):
  s,t,p=self.fresh(); p["legacy_wordnet_context"]["headword_synset_mapping_performed"]=True
  self.assertTrue(validate_data(s,t,p))
 def test_named_entity_screening_cannot_be_claimed(self):
  s,t,p=self.fresh(); p["named_entity_screening"]["status"]="COMPLETE"
  self.assertTrue(validate_data(s,t,p))
 def test_review_dimensions_cannot_be_self_approved(self):
  s,t,p=self.fresh(); task=next(x for x in t["tasks"] if x["task_id"]=="CEFR1000-B2-0617")
  task["exact_sense_cefr_review"]="APPROVED"
  self.assertTrue(validate_data(s,t,p))
 def test_official_source_hosts_only(self):
  s,t,p=self.fresh(); p["records"][0]["source_observations"][0]["source_url"]="https://example.org/fake"
  self.assertTrue(validate_data(s,t,p))

if __name__=="__main__":
 unittest.main(verbosity=2)
