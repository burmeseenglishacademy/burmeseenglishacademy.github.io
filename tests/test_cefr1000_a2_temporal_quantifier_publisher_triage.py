#!/usr/bin/env python3
"""Adversarial tests for the A2 temporal/quantifier source-integrity packet."""
import copy,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"/"qa"))
from audit_cefr1000_a2_temporal_quantifier_publisher_triage import EXPECTED,PACKET_PATH,SHORTLIST_PATH,TASKS_PATH,read,validate_data
class TemporalQuantifierTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.s=read(SHORTLIST_PATH); cls.t=read(TASKS_PATH); cls.p=read(PACKET_PATH)
 def fresh(self): return tuple(copy.deepcopy(x) for x in (self.s,self.t,self.p))
 def test_packet_valid_and_author_side_only(self):
  self.assertEqual(validate_data(*self.fresh()),[])
 def test_exact_six_records(self):
  _,_,p=self.fresh(); self.assertEqual(len(p["records"]),6)
 def test_expected_headword_set(self):
  _,_,p=self.fresh(); self.assertEqual({r["headword"] for r in p["records"]},set(EXPECTED))
 def test_all_six_are_a2_shortlist_entries(self):
  s,_,p=self.fresh(); self.assertTrue(all((r["headword"],"A2") in {(e["word"],e["level"]) for e in s["entries"]} for r in p["records"]))
 def test_five_publisher_level_differences_and_one_alignment(self):
  _,_,p=self.fresh(); self.assertEqual(p["cross_level_conflict_screening"]["conflicts"],["ago","maybe","hope","local","video"]); self.assertEqual(p["cross_level_conflict_screening"]["alignment"],["less"])
 def test_cambridge_labels_are_exact_sense_only(self):
  _,_,p=self.fresh()
  for r in p["records"]:
   c=next(o for o in r["source_observations"] if o["publisher"]=="Cambridge University Press")
   self.assertEqual(c["label_scope"],"EXACT_SENSE_CEFR")
 def test_oxford_is_headword_pos_only(self):
  _,_,p=self.fresh()
  for r in p["records"]:
   o=next(o for o in r["source_observations"] if o["publisher"]=="Oxford University Press")
   self.assertEqual(o["label_scope"],"HEADWORD_POS_ONLY")
 def test_cambridge_direct_access_not_overstated(self):
  _,_,p=self.fresh()
  for r in p["records"]:
   c=next(o for o in r["source_observations"] if o["publisher"]=="Cambridge University Press")
   self.assertEqual(c["direct_page_access"],"NOT_CONFIRMED")
 def test_oxford_pdf_direct_open_is_recorded(self):
  _,_,p=self.fresh()
  for r in p["records"]:
   o=next(o for o in r["source_observations"] if o["publisher"]=="Oxford University Press")
   self.assertEqual(o["direct_page_access"],"CONFIRMED")
 def test_no_independent_approval_in_packet(self):
  _,_,p=self.fresh()
  for r in p["records"]:
   self.assertIsNone(r["independent_reviewer"]); self.assertFalse(r["independent_signoff"]); self.assertFalse(r["release_approval"])
 def test_all_tasks_remain_pending(self):
  _,t,p=self.fresh(); byid={x["task_id"]:x for x in t["tasks"]}
  for r in p["records"]:
   task=byid[r["task_id"]]; self.assertEqual(task["review_status"],"PENDING_INDEPENDENT_REVIEW"); self.assertFalse(task["approval"]); self.assertIsNone(task["reviewer_identity"]); self.assertIsNone(task["reviewer_signed_at"]); self.assertTrue(all(task[k]=="PENDING" for k in ("english_definition_review","myanmar_meaning_review","original_example_review","exact_sense_cefr_review","pronunciation_review","named_entity_review","legacy_wordnet_provenance_review","cross_level_conflict_review","unsubstantiated_cefr_risk_review")))
 def test_canonical_entries_remain_on_hold(self):
  s,_,_=self.fresh(); byword={e["word"]:e for e in s["entries"] if e["level"]=="A2"}
  for word in EXPECTED:
   self.assertTrue(byword[word]["editorial_hold"]); self.assertFalse(byword[word]["release_approved"])
 def test_wordnet_not_mapped(self):
  _,_,p=self.fresh(); self.assertEqual(p["legacy_wordnet_context"]["status"],"NOT_MAPPED"); self.assertFalse(p["legacy_wordnet_context"]["headword_synset_mapping_performed"])
 def test_named_entity_scan_not_exhaustive(self):
  _,_,p=self.fresh(); self.assertEqual(p["named_entity_screening"]["status"],"SURFACE_SCAN_ONLY_NOT_EXHAUSTIVE")
 def test_wrong_cambridge_level_fails(self):
  s,t,p=self.fresh(); next(r for r in p["records"] if r["headword"]=="local")["source_observations"][0]["cefr_label"]="A2"; self.assertTrue(validate_data(s,t,p))
 def test_oxford_exact_sense_promotion_fails(self):
  s,t,p=self.fresh(); next(r for r in p["records"] if r["headword"]=="less")["source_observations"][1]["label_scope"]="EXACT_SENSE_CEFR"; self.assertTrue(validate_data(s,t,p))
 def test_wrong_pdf_line_fails(self):
  s,t,p=self.fresh(); next(r for r in p["records"] if r["headword"]=="video")["source_observations"][1]["pdf_line"]+=1; self.assertTrue(validate_data(s,t,p))
 def test_fake_cambridge_domain_fails(self):
  s,t,p=self.fresh(); next(r for r in p["records"] if r["headword"]=="ago")["source_observations"][0]["source_url"]="https://fake.example/ago"; self.assertTrue(validate_data(s,t,p))
 def test_observation_date_must_be_exact(self):
  s,t,p=self.fresh(); p["records"][0]["source_observations"][0]["observed_on"]="2026-12-02"; self.assertTrue(validate_data(s,t,p))
 def test_review_status_cannot_be_promoted(self):
  s,t,p=self.fresh(); next(x for x in t["tasks"] if x["task_id"]=="CEFR1000-A2-0237")["review_status"]="REVIEWED"; self.assertTrue(validate_data(s,t,p))
 def test_approval_cannot_be_fabricated(self):
  s,t,p=self.fresh(); next(x for x in t["tasks"] if x["task_id"]=="CEFR1000-A2-0243")["approval"]=True; self.assertTrue(validate_data(s,t,p))
 def test_reviewer_identity_cannot_be_fabricated(self):
  s,t,p=self.fresh(); next(x for x in t["tasks"] if x["task_id"]=="CEFR1000-A2-0245")["reviewer_identity"]="self"; self.assertTrue(validate_data(s,t,p))
 def test_hold_cannot_be_lifted(self):
  s,t,p=self.fresh(); next(x for x in s["entries"] if x["word"]=="hope" and x["level"]=="A2")["editorial_hold"]=False; self.assertTrue(validate_data(s,t,p))
 def test_reviewed_flag_cannot_be_set(self):
  s,t,p=self.fresh(); next(x for x in s["entries"] if x["word"]=="less" and x["level"]=="A2")["reviewed_burmese"]=True; self.assertTrue(validate_data(s,t,p))
 def test_snapshot_mutation_fails(self):
  s,t,p=self.fresh(); next(r for r in p["records"] if r["headword"]=="maybe")["shortlist_snapshot"]["example_sentence"]="invented"; self.assertTrue(validate_data(s,t,p))
 def test_duplicate_record_fails(self):
  s,t,p=self.fresh(); p["records"].append(copy.deepcopy(p["records"][0])); self.assertTrue(validate_data(s,t,p))
 def test_missing_record_fails(self):
  s,t,p=self.fresh(); p["records"].pop(); self.assertTrue(validate_data(s,t,p))
 def test_source_starter_pointer_fails(self):
  s,t,p=self.fresh(); p["records"][0]["shortlist_source"]["source_blob_sha"]="bad"; self.assertTrue(validate_data(s,t,p))
 def test_myanmar_reviewer_prompt_required(self):
  s,t,p=self.fresh(); p["records"][0]["myanmar_qa"]["review_prompt"]=""; self.assertTrue(validate_data(s,t,p))
 def test_example_reviewer_prompt_required(self):
  s,t,p=self.fresh(); p["records"][0]["example_grammar_qa"]["review_prompt"]=""; self.assertTrue(validate_data(s,t,p))
 def test_less_countability_note_is_preserved(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="less"); self.assertIn("uncountable",r["example_grammar_qa"]["grammar"])
 def test_ago_word_order_note_is_preserved(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="ago"); self.assertIn("follows the time expression",r["example_grammar_qa"]["grammar"])
 def test_hope_future_clause_grammar_is_preserved(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="hope"); self.assertIn("present simple",r["example_grammar_qa"]["grammar"])
if __name__=="__main__": unittest.main()
