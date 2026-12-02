#!/usr/bin/env python3
from __future__ import annotations
import copy,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"/"qa"))
from audit_cefr1000_b1_early_tranche import EXPECTED,S,T,P,R,read,validate
class B1EarlyTrancheTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.s=read(S); cls.t=read(T); cls.p=read(P); cls.r=read(R)
 def fresh(self): return tuple(copy.deepcopy(x) for x in (self.s,self.t,self.p,self.r))
 def test_valid_author_side_packet(self): self.assertEqual(validate(*self.fresh()),[])
 def test_exact_ten_words_and_ids(self):
  _,_,p,_=self.fresh(); self.assertEqual({x["headword"] for x in p["records"]},set(EXPECTED)); self.assertEqual({x["task_id"] for x in p["records"]},{v[0] for v in EXPECTED.values()})
 def test_independent_b1_b2_senses_separate(self):
  _,_,p,_=self.fresh(); x=next(x for x in p["records"] if x["headword"]=="independent"); z={(o["cefr_label"],o["label_scope"]) for o in x["source_observations"] if o["publisher"]=="Cambridge University Press"}; self.assertIn(("B2","EXACT_SENSE_CEFR"),z); self.assertIn(("B1","ALTERNATE_SENSE_CEFR"),z)
 def test_clearly_a2_b1_senses_separate(self):
  _,_,p,_=self.fresh(); x=next(x for x in p["records"] if x["headword"]=="clearly"); z={(o["cefr_label"],o["label_scope"]) for o in x["source_observations"] if o["publisher"]=="Cambridge University Press"}; self.assertIn(("A2","EXACT_SENSE_CEFR"),z); self.assertIn(("B1","ALTERNATE_SENSE_CEFR"),z)
 def test_imagine_b1_b2_senses_separate(self):
  _,_,p,_=self.fresh(); x=next(x for x in p["records"] if x["headword"]=="imagine"); z={(o["cefr_label"],o["label_scope"]) for o in x["source_observations"] if o["publisher"]=="Cambridge University Press"}; self.assertIn(("B1","EXACT_SENSE_CEFR"),z); self.assertIn(("B2","ALTERNATE_SENSE_CEFR"),z)
 def test_address_learning_anyway_level_challenges(self):
  _,_,p,_=self.fresh()
  for w,l in (("address","A1"),("learning","B2"),("anyway","A2")):
   x=next(x for x in p["records"] if x["headword"]==w); self.assertTrue(any(o["cefr_label"]==l and o["label_scope"]=="EXACT_SENSE_CEFR" for o in x["source_observations"] if o["publisher"]=="Cambridge University Press"))
 def test_oxford_topic_tags_not_cefr(self):
  _,_,p,_=self.fresh()
  for w in ("learning","anyway"):
   o=next(o for x in p["records"] if x["headword"]==w for o in x["source_observations"] if o["publisher"]=="Oxford University Press"); self.assertIsNone(o["cefr_label"]); self.assertEqual(o["label_scope"],"TOPIC_TAG_ONLY_NOT_CEFR")
 def test_only_clearly_claims_direct_cambridge_open(self):
  _,_,p,_=self.fresh()
  for x in p["records"]:
   cam=[o for o in x["source_observations"] if o["publisher"]=="Cambridge University Press"]; self.assertEqual(any(o["direct_page_access"]=="CONFIRMED" for o in cam),x["headword"]=="clearly")
 def test_all_human_review_fields_remain_pending(self):
  _,t,p,_=self.fresh(); by={x["task_id"]:x for x in t["tasks"]}
  for x in p["records"]:
   q=by[x["task_id"]]; self.assertEqual(q["review_status"],"PENDING_INDEPENDENT_REVIEW"); self.assertFalse(q["approval"]); self.assertIsNone(q["reviewer_identity"]); self.assertIsNone(q["reviewer_signed_at"]); self.assertTrue(all(q[k]=="PENDING" for k in ("english_definition_review","myanmar_meaning_review","original_example_review","exact_sense_cefr_review","pronunciation_review","named_entity_review","legacy_wordnet_provenance_review","cross_level_conflict_review","unsubstantiated_cefr_risk_review")))
 def test_ai_rows_are_hold_not_approval(self):
  _,_,p,r=self.fresh(); by={x["task_id"]:x for x in r["entries"]}
  for x in p["records"]:
   q=by[x["task_id"]]; self.assertEqual(q["ai_review_status"],"AI_REVIEWED_HOLD"); self.assertEqual(q["ai_review"]["overall_verdict"],"HOLD"); self.assertFalse(q["ai_review"]["independent_review"]); self.assertFalse(q["ai_review"]["approval"]); self.assertFalse(q["ai_review"]["release_eligible"])
 def test_wordnet_and_named_entity_limits_are_explicit(self):
  _,_,p,_=self.fresh(); self.assertEqual(p["legacy_wordnet_context"]["status"],"NOT_MAPPED"); self.assertEqual(p["named_entity_screening"]["status"],"SURFACE_SCAN_ONLY_NOT_EXHAUSTIVE")
 def test_tampered_task_approval_fails(self):
  s,t,p,r=self.fresh(); next(x for x in t["tasks"] if x["task_id"]=="CEFR1000-B1-0402")["approval"]=True; self.assertTrue(validate(s,t,p,r))
 def test_tampered_source_host_fails(self):
  s,t,p,r=self.fresh(); p["records"][0]["source_observations"][0]["source_url"]="https://fake.example/word"; self.assertTrue(validate(s,t,p,r))
 def test_tampered_packet_sha_fails(self):
  s,t,p,r=self.fresh(); r["frozen_inputs"]["b1_early_tranche_packet_blob_sha"]="0"*40; self.assertTrue(validate(s,t,p,r))
if __name__=="__main__": unittest.main()
