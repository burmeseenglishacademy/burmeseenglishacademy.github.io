#!/usr/bin/env python3
"""Adversarial tests for A2 Cambridge/Oxford exact-sense research integrity."""
from __future__ import annotations
import copy,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"/"qa"))
from audit_cefr1000_a2_cross_publisher import EXPECTED,validate_data,read_json,SHORTLIST_PATH,TASKS_PATH,PACKET_PATH
class A2CrossPublisherTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.shortlist=read_json(SHORTLIST_PATH); cls.tasks=read_json(TASKS_PATH); cls.packet=read_json(PACKET_PATH)
 def fresh(self): return copy.deepcopy(self.shortlist),copy.deepcopy(self.tasks),copy.deepcopy(self.packet)
 def test_packet_valid_and_unapproved(self): self.assertEqual(validate_data(*self.fresh()),[])
 def test_exact_fifteen_records(self):
  _,_,p=self.fresh(); self.assertEqual(len(p["records"]),15); self.assertEqual({r["headword"] for r in p["records"]},set(EXPECTED))
 def test_two_publishers_per_record(self):
  _,_,p=self.fresh()
  for r in p["records"]: self.assertEqual(len(r["source_observations"]),2)
 def test_cambridge_exact_sense_scope(self):
  _,_,p=self.fresh()
  for r in p["records"]: self.assertEqual(r["source_observations"][0]["label_scope"],"EXACT_SENSE_CEFR")
 def test_oxford_headword_pos_scope(self):
  _,_,p=self.fresh()
  for r in p["records"]: self.assertEqual(r["source_observations"][1]["label_scope"],"HEADWORD_POS_ONLY")
 def test_cambridge_http_403_disclosed(self):
  _,_,p=self.fresh()
  for r in p["records"]: self.assertEqual(r["source_observations"][0]["direct_page_access"],"NOT_CONFIRMED_HTTP_403")
 def test_oxford_direct_open_disclosed(self):
  _,_,p=self.fresh()
  for r in p["records"]: self.assertEqual(r["source_observations"][1]["direct_page_access"],"CONFIRMED")
 def test_observation_dates(self):
  _,_,p=self.fresh()
  for r in p["records"]:
   for o in r["source_observations"]: self.assertEqual(o["observed_on"],"2026-12-02")
 def test_five_a2_oxford_a2_alignments(self):
  _,_,p=self.fresh(); self.assertEqual({r["headword"] for r in p["records"] if r["candidate_level_assessment"].startswith("ALIGNS_")},{"actually","almost","able","available","while"})
 def test_seven_cambridge_a2_oxford_a1_differences(self):
  _,_,p=self.fresh(); self.assertEqual({r["headword"] for r in p["records"] if "OXFORD_A1" in r["candidate_level_assessment"]},{"company","someone","health","information","story","area","team"})
 def test_change_future_job_sense_challenges(self):
  _,_,p=self.fresh(); self.assertEqual({r["headword"] for r in p["records"] if r["headword"] in {"change","future","job"}},{"change","future","job"})
 def test_company_b2_companionship_separate(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="company"); self.assertTrue(any("B2" in x and "companionship" in x for x in r["cross_level_and_sense_risks"]))
 def test_someone_singular_verb(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="someone"); self.assertIn("singular verb",r["example_grammar_qa"]["grammar"])
 def test_health_scope(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="health"); self.assertTrue(any("mind" in x for x in r["cross_level_and_sense_risks"]))
 def test_information_uncountable(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="information"); self.assertIn("uncountable",r["example_grammar_qa"]["grammar"])
 def test_story_myanmar_scope(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="story"); self.assertIn("ပုံပြင်",r["myanmar_qa"]["observation"])
 def test_area_b1_example_mismatch(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="area"); self.assertTrue(any("B1" in x for x in r["cross_level_and_sense_risks"]))
 def test_team_b1_work_sense(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="team"); self.assertTrue(any("B1" in x for x in r["cross_level_and_sense_risks"]))
 def test_while_b2_alternative_separate(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="while"); self.assertTrue(any("B2" in x and "although" in x for x in r["cross_level_and_sense_risks"]))
 def test_change_a1_switch_sense(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="change"); self.assertTrue(any("A1" in x and "switch" in x for x in r["cross_level_and_sense_risks"]))
 def test_future_b1_time_noun(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="future"); self.assertTrue(any("B1" in x and "time noun" in x for x in r["cross_level_and_sense_risks"]))
 def test_job_a1_paid_employment(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="job"); self.assertTrue(any("A1" in x and "paid employment" in x for x in r["cross_level_and_sense_risks"]))
 def test_task_urls_and_dates(self):
  _,t,_=self.fresh()
  for exp in EXPECTED.values():
   task=next(x for x in t["tasks"] if x["task_id"]==exp["task"]); self.assertIn(exp["cam"],task["source_evidence_urls"]); self.assertIn("https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/The_Oxford_3000_by_CEFR_level.pdf",task["source_evidence_urls"]); self.assertEqual(task["source_observed_on"],"2026-12-02")
 def test_tasks_stay_pending(self):
  _,t,_=self.fresh()
  for exp in EXPECTED.values():
   task=next(x for x in t["tasks"] if x["task_id"]==exp["task"]); self.assertEqual(task["review_status"],"PENDING_INDEPENDENT_REVIEW"); self.assertFalse(task["approval"])
   for f in ("english_definition_review","myanmar_meaning_review","original_example_review","exact_sense_cefr_review","pronunciation_review","named_entity_review","legacy_wordnet_provenance_review","cross_level_conflict_review","unsubstantiated_cefr_risk_review"): self.assertEqual(task[f],"PENDING")
 def test_no_reviewer_identity(self):
  _,t,_=self.fresh()
  for exp in EXPECTED.values():
   task=next(x for x in t["tasks"] if x["task_id"]==exp["task"]); self.assertIsNone(task["reviewer_assigned"]); self.assertIsNone(task["reviewer_identity"]); self.assertIsNone(task["reviewer_signed_at"])
 def test_shortlist_holds_and_flags(self):
  s,_,_=self.fresh()
  for word in EXPECTED:
   e=next(x for x in s["entries"] if x["word"]==word and x["level"]=="A2"); self.assertTrue(e["editorial_hold"])
   for f in ("reviewed_english","reviewed_burmese","reviewed_example","reviewed_level","reviewed_pronunciation","release_approved"): self.assertFalse(e[f])
 def test_shortlist_snapshot_tampering(self):
  s,t,p=self.fresh(); p["records"][0]["shortlist_snapshot"]["example_sentence"]="Tampered."; self.assertTrue(validate_data(s,t,p))
 def test_task_url_removal(self):
  s,t,p=self.fresh(); task=next(x for x in t["tasks"] if x["task_id"]==EXPECTED["actually"]["task"]); task["source_evidence_urls"]=[]; self.assertTrue(validate_data(s,t,p))
 def test_task_date_tampering(self):
  s,t,p=self.fresh(); task=next(x for x in t["tasks"] if x["task_id"]==EXPECTED["actually"]["task"]); task["source_observed_on"]="2026-12-01"; self.assertTrue(validate_data(s,t,p))
 def test_fabricated_reviewer(self):
  s,t,p=self.fresh(); task=next(x for x in t["tasks"] if x["task_id"]==EXPECTED["actually"]["task"]); task["reviewer_identity"]="invented"; self.assertTrue(validate_data(s,t,p))
 def test_fabricated_task_approval(self):
  s,t,p=self.fresh(); task=next(x for x in t["tasks"] if x["task_id"]==EXPECTED["actually"]["task"]); task["approval"]=True; self.assertTrue(validate_data(s,t,p))
 def test_fabricated_packet_signoff(self):
  s,t,p=self.fresh(); p["records"][0]["independent_signoff"]=True; self.assertTrue(validate_data(s,t,p))
 def test_fabricated_packet_approval(self):
  s,t,p=self.fresh(); p["records"][0]["release_approval"]=True; self.assertTrue(validate_data(s,t,p))
 def test_wordnet_mapping_claim(self):
  s,t,p=self.fresh(); p["legacy_wordnet_context"]["headword_synset_mapping_performed"]=True; self.assertTrue(validate_data(s,t,p))
 def test_named_entity_completion_claim(self):
  s,t,p=self.fresh(); p["named_entity_screening"]["status"]="COMPLETE"; self.assertTrue(validate_data(s,t,p))
 def test_project_wide_conflict_claim(self):
  s,t,p=self.fresh(); p["cross_level_conflict_screening"]["status"]="COMPLETE"; self.assertTrue(validate_data(s,t,p))
 def test_cambridge_label_tampering(self):
  s,t,p=self.fresh(); p["records"][0]["source_observations"][0]["cefr_label"]="C1"; self.assertTrue(validate_data(s,t,p))
 def test_oxford_scope_tampering(self):
  s,t,p=self.fresh(); p["records"][0]["source_observations"][1]["label_scope"]="EXACT_SENSE_CEFR"; self.assertTrue(validate_data(s,t,p))
 def test_oxford_line_tampering(self):
  s,t,p=self.fresh(); p["records"][0]["source_observations"][1]["pdf_line"]=999; self.assertTrue(validate_data(s,t,p))
 def test_wrong_source_url(self):
  s,t,p=self.fresh(); p["records"][0]["source_observations"][0]["source_url"]="https://example.invalid/fake"; self.assertTrue(validate_data(s,t,p))
 def test_long_source_extract(self):
  s,t,p=self.fresh(); p["records"][0]["source_observations"][0]["search_extract"]="word "*50; self.assertTrue(validate_data(s,t,p))
 def test_wrong_task_linkage(self):
  s,t,p=self.fresh(); p["records"][0]["task_id"]=p["records"][1]["task_id"]; self.assertTrue(validate_data(s,t,p))
 def test_wrong_frozen_task_sha(self):
  s,t,p=self.fresh(); p["frozen_inputs"]["review_tasks_blob_sha"]="0"*40; self.assertTrue(validate_data(s,t,p))
 def test_wrong_frozen_shortlist_sha(self):
  s,t,p=self.fresh(); p["frozen_inputs"]["shortlist_blob_sha"]="0"*40; self.assertTrue(validate_data(s,t,p))
 def test_global_deduplication(self):
  s,t,p=self.fresh(); s["entries"][1]["word"]=s["entries"][0]["word"]; self.assertTrue(validate_data(s,t,p))
 def test_missing_myanmar_or_example_triage(self):
  s,t,p=self.fresh(); p["records"][0]["myanmar_qa"]={}; self.assertTrue(validate_data(s,t,p))
 def test_missing_source_extract(self):
  s,t,p=self.fresh(); p["records"][0]["source_observations"][0]["search_extract"]=""; self.assertTrue(validate_data(s,t,p))
if __name__=="__main__": unittest.main(verbosity=2)
