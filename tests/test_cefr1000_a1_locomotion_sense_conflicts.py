#!/usr/bin/env python3
"""Adversarial tests for A1 CEFR-1000 cross-publisher verb evidence integrity."""
from __future__ import annotations
import copy,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"/"qa"))
from audit_cefr1000_a1_locomotion_sense_conflicts import EXPECTED,validate_data,read_json,SHORTLIST_PATH,TASKS_PATH,PACKET_PATH
class A1LocomotionSenseConflictTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.shortlist=read_json(SHORTLIST_PATH); cls.tasks=read_json(TASKS_PATH); cls.packet=read_json(PACKET_PATH)
 def fresh(self): return copy.deepcopy(self.shortlist),copy.deepcopy(self.tasks),copy.deepcopy(self.packet)
 def test_packet_valid_and_unapproved(self): self.assertEqual(validate_data(*self.fresh()),[])
 def test_exact_ten_words(self):
  _,_,p=self.fresh(); self.assertEqual({x["headword"] for x in p["records"]},set(EXPECTED)); self.assertEqual(len(p["records"]),10)
 def test_every_record_has_two_sources(self):
  _,_,p=self.fresh()
  for r in p["records"]: self.assertEqual(len(r["source_observations"]),2)
 def test_cambridge_levels_are_exact_sense_labels(self):
  _,_,p=self.fresh()
  for r in p["records"]:
   self.assertEqual(r["source_observations"][0]["label_scope"],"EXACT_SENSE_CEFR")
   self.assertIn(r["source_observations"][0]["cefr_label"],("A1","A2"))
 def test_oxford_levels_are_only_headword_pos_labels(self):
  _,_,p=self.fresh()
  for r in p["records"]: self.assertEqual(r["source_observations"][1]["label_scope"],"HEADWORD_POS_ONLY")
 def test_cambridge_direct_access_not_fabricated(self):
  _,_,p=self.fresh()
  for r in p["records"]: self.assertEqual(r["source_observations"][0]["direct_page_access"],"NOT_CONFIRMED_HTTP_403")
 def test_oxford_pdf_direct_open_is_recorded(self):
  _,_,p=self.fresh()
  for r in p["records"]: self.assertEqual(r["source_observations"][1]["direct_page_access"],"CONFIRMED")
 def test_observation_dates(self):
  _,_,p=self.fresh()
  for r in p["records"]:
   for o in r["source_observations"]: self.assertEqual(o["observed_on"],"2026-12-02")
 def test_wake_cross_publisher_conflict(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="wake")
  self.assertEqual((r["source_observations"][0]["cefr_label"],r["source_observations"][1]["cefr_label"]),("A1","A2"))
 def test_walk_cross_publisher_conflict(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="walk")
  self.assertEqual((r["source_observations"][0]["cefr_label"],r["source_observations"][1]["cefr_label"]),("A1","A2"))
 def test_stand_cross_publisher_conflict(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="stand")
  self.assertEqual((r["source_observations"][0]["cefr_label"],r["source_observations"][1]["cefr_label"]),("A2","A1"))
 def test_eat_definition_example_sense_mismatch_flagged(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="eat")
  self.assertTrue(any("separate eat-a-meal" in x for x in r["cross_level_and_sense_risks"]))
 def test_speak_definition_example_sense_mismatch_flagged(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="speak")
  self.assertTrue(any("language-use" in x for x in r["cross_level_and_sense_risks"]))
 def test_drink_alcohol_a2_sense_separate(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="drink")
  self.assertTrue(any("A2" in x and "alcohol" in x for x in r["cross_level_and_sense_risks"]))
 def test_look_direction_b2_sense_separate(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="look")
  self.assertTrue(any("B2" in x for x in r["cross_level_and_sense_risks"]))
 def test_come_here_preposition_risk_flagged(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="come")
  self.assertTrue(any("come to here" in x for x in r["cross_level_and_sense_risks"]))
 def test_sleep_duration_note_present(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="sleep")
  self.assertTrue(any("for eight hours" in x for x in r["cross_level_and_sense_risks"]))
 def test_walk_b1_senses_separated(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="walk")
  self.assertTrue(any("B1" in x for x in r["cross_level_and_sense_risks"]))
 def test_stand_b1_cant_stand_separated(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="stand")
  self.assertTrue(any("can't stand" in x for x in r["cross_level_and_sense_risks"]))
 def test_all_tasks_stay_pending(self):
  _,t,_=self.fresh()
  for tid in (x["task"] for x in EXPECTED.values()):
   task=next(x for x in t["tasks"] if x["task_id"]==tid)
   self.assertEqual(task["review_status"],"PENDING_INDEPENDENT_REVIEW"); self.assertFalse(task["approval"])
 def test_no_reviewer_identity_or_signature(self):
  _,t,_=self.fresh()
  for tid in (x["task"] for x in EXPECTED.values()):
   task=next(x for x in t["tasks"] if x["task_id"]==tid)
   self.assertIsNone(task["reviewer_identity"]); self.assertIsNone(task["reviewer_signed_at"])
 def test_every_review_dimension_stays_pending(self):
  _,t,_=self.fresh(); fields=("english_definition_review","myanmar_meaning_review","original_example_review","exact_sense_cefr_review","pronunciation_review","named_entity_review","legacy_wordnet_provenance_review","cross_level_conflict_review","unsubstantiated_cefr_risk_review")
  for tid in (x["task"] for x in EXPECTED.values()):
   task=next(x for x in t["tasks"] if x["task_id"]==tid)
   for f in fields: self.assertEqual(task[f],"PENDING")
 def test_fabricated_signoff_rejected(self):
  s,t,p=self.fresh(); p["records"][0]["independent_signoff"]=True; self.assertTrue(validate_data(s,t,p))
 def test_fabricated_approval_rejected(self):
  s,t,p=self.fresh(); p["records"][0]["release_approval"]=True; self.assertTrue(validate_data(s,t,p))
 def test_reviewer_identity_rejected(self):
  s,t,p=self.fresh(); task=next(x for x in t["tasks"] if x["task_id"]==EXPECTED["come"]["task"]); task["reviewer_identity"]="invented"; self.assertTrue(validate_data(s,t,p))
 def test_wrong_source_url_rejected(self):
  s,t,p=self.fresh(); p["records"][0]["source_observations"][0]["source_url"]="https://example.org/fake"; self.assertTrue(validate_data(s,t,p))
 def test_wrong_cambridge_cefr_rejected(self):
  s,t,p=self.fresh(); p["records"][0]["source_observations"][0]["cefr_label"]="C1"; self.assertTrue(validate_data(s,t,p))
 def test_oxford_scope_cannot_be_called_exact_sense(self):
  s,t,p=self.fresh(); p["records"][0]["source_observations"][1]["label_scope"]="EXACT_SENSE_CEFR"; self.assertTrue(validate_data(s,t,p))
 def test_oxford_line_number_tampering_rejected(self):
  s,t,p=self.fresh(); p["records"][0]["source_observations"][1]["pdf_line"]=999; self.assertTrue(validate_data(s,t,p))
 def test_wordnet_mapping_claim_rejected(self):
  s,t,p=self.fresh(); p["legacy_wordnet_context"]["headword_synset_mapping_performed"]=True; self.assertTrue(validate_data(s,t,p))
 def test_named_entity_completion_claim_rejected(self):
  s,t,p=self.fresh(); p["named_entity_screening"]["status"]="COMPLETE"; self.assertTrue(validate_data(s,t,p))
 def test_project_wide_conflict_claim_rejected(self):
  s,t,p=self.fresh(); p["cross_level_conflict_screening"]["status"]="COMPLETE"; self.assertTrue(validate_data(s,t,p))
 def test_shortlist_snapshot_tampering_rejected(self):
  s,t,p=self.fresh(); p["records"][0]["shortlist_snapshot"]["example_sentence"]="Invented."; self.assertTrue(validate_data(s,t,p))
 def test_editorial_hold_removal_rejected(self):
  s,t,p=self.fresh(); e=next(x for x in s["entries"] if x["word"]=="come" and x["level"]=="A1"); e["editorial_hold"]=False; self.assertTrue(validate_data(s,t,p))
 def test_duplicate_headword_rejected(self):
  s,t,p=self.fresh(); s["entries"][1]["word"]=s["entries"][0]["word"]; self.assertTrue(validate_data(s,t,p))
if __name__=="__main__": unittest.main(verbosity=2)
