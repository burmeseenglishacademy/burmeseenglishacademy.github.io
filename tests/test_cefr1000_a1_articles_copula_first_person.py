#!/usr/bin/env python3
"""Adversarial tests for A1 article/copula/first-person source integrity."""
import copy,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"/"qa"))
from audit_cefr1000_a1_articles_copula_first_person import EXPECTED,SHORTLIST,TASKS,STARTER,OXFORD_PACKET,AI,PACKET,read,validate_data
class Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.base=tuple(read(x) for x in (SHORTLIST,TASKS,STARTER,OXFORD_PACKET,AI,PACKET))
 def fresh(self): return tuple(copy.deepcopy(x) for x in self.base)
 def test_baseline(self): self.assertEqual(validate_data(*self.fresh()),[])
 def test_four_rows(self):
  *_,p=self.fresh(); self.assertEqual({x["headword"] for x in p["records"]},set(EXPECTED))
 def test_cambridge_exact_sense_a1(self):
  *_,p=self.fresh()
  for r in p["records"]:
   c=next(x for x in r["source_observations"] if x["publisher"]=="Cambridge University Press")
   self.assertEqual((c["cefr_label"],c["label_scope"]),("A1","EXACT_SENSE_CEFR"))
 def test_oxford_is_headword_pos_only(self):
  *_,p=self.fresh()
  for r in p["records"]:
   o=next(x for x in r["source_observations"] if x["publisher"]=="Oxford University Press")
   self.assertEqual(o["label_scope"],"HEADWORD_POS_ONLY")
 def test_a_an_allomorph_risk_retained(self):
  *_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="a")
  self.assertTrue(any("allomorph" in x for x in r["cross_level_and_sense_risks"]))
 def test_lowercase_i_is_not_silently_corrected(self):
  s,t,st,o,a,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="i")
  self.assertEqual(r["display_word"],"I")
  self.assertEqual(next(x for x in s["entries"] if x["level"]=="A1" and x["word"]=="i")["word"],"i")
  self.assertTrue(any("lower-case" in x for x in r["cross_level_and_sense_risks"]))
 def test_cambridge_url_tamper_fails(self):
  s,t,st,o,a,p=self.fresh(); p["records"][0]["source_observations"][0]["source_url"]="https://fake.example/a"
  self.assertTrue(validate_data(s,t,st,o,a,p))
 def test_oxford_line_tamper_fails(self):
  s,t,st,o,a,p=self.fresh(); p["records"][0]["source_observations"][1]["pdf_line"]+=1
  self.assertTrue(validate_data(s,t,st,o,a,p))
 def test_search_extract_cannot_be_called_direct_page_verification(self):
  s,t,st,o,a,p=self.fresh(); p["records"][0]["source_observations"][0]["access"]="DIRECT_PAGE_VERIFIED"
  self.assertTrue(validate_data(s,t,st,o,a,p))
 def test_fake_independent_reviewer_fails(self):
  s,t,st,o,a,p=self.fresh(); p["provenance"]["independent_reviewer"]="invented"
  self.assertTrue(validate_data(s,t,st,o,a,p))
 def test_wordnet_cannot_establish_cefr(self):
  s,t,st,o,a,p=self.fresh(); p["legacy_wordnet_context"]["wordnet_derived_cefr"]=True
  self.assertTrue(validate_data(s,t,st,o,a,p))
 def test_named_entity_scan_not_falsely_completed(self):
  s,t,st,o,a,p=self.fresh(); p["named_entity_screening"]["status"]="COMPLETED"
  self.assertTrue(validate_data(s,t,st,o,a,p))
 def test_shortlist_release_approval_mutation_fails(self):
  s,t,st,o,a,p=self.fresh(); next(x for x in s["entries"] if x["level"]=="A1" and x["word"]=="a")["release_approved"]=True
  self.assertTrue(validate_data(s,t,st,o,a,p))
 def test_task_approval_mutation_fails(self):
  s,t,st,o,a,p=self.fresh(); next(x for x in t["tasks"] if x["task_id"]=="CEFR1000-A1-0001")["approval"]=True
  self.assertTrue(validate_data(s,t,st,o,a,p))
 def test_ai_review_is_not_fabricated(self):
  s,t,st,o,a,p=self.fresh(); next(x for x in a["entries"] if x["task_id"]=="CEFR1000-A1-0001")["ai_review_status"]="AI_REVIEWED_PASS"
  self.assertTrue(validate_data(s,t,st,o,a,p))
 def test_missing_myanmar_review_prompt_fails(self):
  s,t,st,o,a,p=self.fresh(); p["records"][0]["myanmar_qa"]["review_prompt"]=""
  self.assertTrue(validate_data(s,t,st,o,a,p))
 def test_missing_example_grammar_review_fails(self):
  s,t,st,o,a,p=self.fresh(); p["records"][0]["example_grammar_qa"]["observation"]=""
  self.assertTrue(validate_data(s,t,st,o,a,p))
if __name__=="__main__": unittest.main(verbosity=2)
