#!/usr/bin/env python3
"""Adversarial tests for B1 foundational exact-sense and publisher evidence."""
import copy,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"/"qa"))
from audit_cefr1000_b1_foundational_level_sense_conflicts import EXPECTED,SHORTLIST,TASKS,PACKET,AI,SOURCE,read,validate_data
class Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.base=tuple(read(x) for x in (SHORTLIST,TASKS,PACKET,AI,SOURCE))
 def fresh(self): return tuple(copy.deepcopy(x) for x in self.base)
 def test_baseline(self): self.assertEqual(validate_data(*self.fresh()),[])
 def test_ten_rows(self):
  _,_,p,_,_=self.fresh(); self.assertEqual({x["headword"] for x in p["records"]},set(EXPECTED))
 def test_oxford_headword_pos_only(self):
  _,_,p,_,_=self.fresh(); self.assertTrue(all(next(o for o in r["source_observations"] if o["publisher"]=="Oxford University Press")["label_scope"]=="HEADWORD_POS_ONLY" for r in p["records"]))
 def test_effort_only_aligned_b1(self):
  _,_,p,_,_=self.fresh(); aligned=[]
  for r in p["records"]:
   c,o=r["source_observations"]
   if c["cefr_label"]=="B1" and o["cefr_label"]=="B1": aligned.append(r["headword"])
  self.assertEqual(aligned,["effort"])
 def test_independent_b1_and_b2_senses_separate(self):
  _,_,p,_,_=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="independent")
  self.assertEqual(r["source_observations"][0]["cefr_label"],"B2")
  self.assertTrue(any("B1" in x and "self-reliant" in x for x in r["cross_level_and_sense_risks"]))
 def test_cancer_zodiac_is_separate(self):
  _,_,p,_,_=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="cancer")
  self.assertTrue(any("zodiac" in x.lower() for x in r["cross_level_and_sense_risks"]))

 def test_early_tranche_overlap_is_ai_hold_not_independent(self):
  _,_,p,a,_=self.fresh(); by={x["task_id"]:x for x in a["entries"]}
  for tid in ("CEFR1000-B1-0402","CEFR1000-B1-0404","CEFR1000-B1-0406","CEFR1000-B1-0408","CEFR1000-B1-0410"):
   row=by[tid]; self.assertEqual(row["ai_review_status"],"AI_REVIEWED_HOLD"); self.assertFalse(row["ai_review"]["independent_review"]); self.assertFalse(row["ai_review"]["approval"])
  for tid in ("CEFR1000-B1-0401","CEFR1000-B1-0403","CEFR1000-B1-0405","CEFR1000-B1-0407","CEFR1000-B1-0409"):
   self.assertEqual(by[tid]["ai_review_status"],"PENDING_AI_REVIEW")
 def test_reviewer_fabrication_rejected(self):
  s,t,p,a,sr=self.fresh(); p["provenance"]["independent_reviewer"]="fake"; self.assertTrue(validate_data(s,t,p,a,sr))
 def test_signoff_fabrication_rejected(self):
  s,t,p,a,sr=self.fresh(); p["provenance"]["independent_signoff"]=True; self.assertTrue(validate_data(s,t,p,a,sr))
 def test_wordnet_mapping_rejected(self):
  s,t,p,a,sr=self.fresh(); p["legacy_wordnet_context"]["headword_synset_mapping_performed"]=True; self.assertTrue(validate_data(s,t,p,a,sr))
 def test_named_entity_completion_rejected(self):
  s,t,p,a,sr=self.fresh(); p["named_entity_screening"]["status"]="COMPLETED"; self.assertTrue(validate_data(s,t,p,a,sr))
 def test_shortlist_approval_rejected(self):
  s,t,p,a,sr=self.fresh(); next(x for x in s["entries"] if x["word"]=="direction" and x["level"]=="B1")["release_approved"]=True; self.assertTrue(validate_data(s,t,p,a,sr))
 def test_task_approval_rejected(self):
  s,t,p,a,sr=self.fresh(); next(x for x in t["tasks"] if x["task_id"]=="CEFR1000-B1-0401")["approval"]=True; self.assertTrue(validate_data(s,t,p,a,sr))
 def test_ai_pass_rejected(self):
  s,t,p,a,sr=self.fresh(); next(x for x in a["entries"] if x["task_id"]=="CEFR1000-B1-0401")["ai_review_status"]="AI_REVIEWED_PASS"; self.assertTrue(validate_data(s,t,p,a,sr))
 def test_fake_cambridge_host_rejected(self):
  s,t,p,a,sr=self.fresh(); p["records"][0]["source_observations"][0]["source_url"]="https://fake.example/x"; self.assertTrue(validate_data(s,t,p,a,sr))
 def test_oxford_line_tampering_rejected(self):
  s,t,p,a,sr=self.fresh(); p["records"][6]["source_observations"][1]["pdf_line"]+=1; self.assertTrue(validate_data(s,t,p,a,sr))
 def test_missing_source_observation_rejected(self):
  s,t,p,a,sr=self.fresh(); p["records"][0]["source_observations"].pop(); self.assertTrue(validate_data(s,t,p,a,sr))
if __name__=="__main__": unittest.main(verbosity=2)
