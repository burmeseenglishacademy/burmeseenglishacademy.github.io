#!/usr/bin/env python3
"""Adversarial tests for A1 CEFR-1000 home/room noun evidence integrity."""
from __future__ import annotations
import copy, sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"/"qa"))
from audit_cefr1000_a1_home_room_nouns import EXPECTED,PACKET_PATH,SHORTLIST_PATH,TASKS_PATH,read_json,validate_data
def packet_oxford_url():
 return "https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/The_Oxford_3000_by_CEFR_level.pdf"
class A1HomeRoomNounTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.shortlist=read_json(SHORTLIST_PATH); cls.tasks=read_json(TASKS_PATH); cls.packet=read_json(PACKET_PATH)
 def fresh(self):
  return tuple(copy.deepcopy(x) for x in (self.shortlist,self.tasks,self.packet))
 def test_packet_valid_and_unapproved(self):
  self.assertEqual(validate_data(*self.fresh()),[])
 def test_exact_ten_expected_a1_nouns(self):
  _,_,p=self.fresh(); self.assertEqual({r["headword"] for r in p["records"]},set(EXPECTED)); self.assertEqual(len(p["records"]),10)
 def test_cambridge_selected_noun_senses_are_a1(self):
  _,_,p=self.fresh()
  for r in p["records"]:
   o=r["source_observations"][0]; self.assertEqual((o["cefr_label"],o["label_scope"],o["part_of_speech"]),("A1","EXACT_SENSE_CEFR","noun"))
 def test_oxford_is_headword_pos_only(self):
  _,_,p=self.fresh()
  for r in p["records"]:
   o=r["source_observations"][1]; self.assertEqual((o["cefr_label"],o["label_scope"]),("A1","HEADWORD_POS_ONLY"))
 def test_oxford_pdf_line_and_page_are_pinned(self):
  _,_,p=self.fresh()
  for r in p["records"]:
   o=r["source_observations"][1]; self.assertEqual((o["pdf_text_line"],o["pdf_page"]),EXPECTED[r["headword"]][2:])
 def test_cambridge_direct_access_is_not_fabricated(self):
  _,_,p=self.fresh()
  for r in p["records"]: self.assertEqual(r["source_observations"][0]["direct_page_access"],"NOT_CONFIRMED_HTTP_403")
 def test_oxford_pdf_direct_open_is_recorded(self):
  _,_,p=self.fresh()
  for r in p["records"]: self.assertEqual(r["source_observations"][1]["direct_page_access"],"CONFIRMED_OPEN_PDF_LINES")
 def test_sources_are_in_packet_and_tasks_remain_pending(self):
  _,t,p=self.fresh()
  records={r["task_id"]:r for r in p["records"]}
  for word,(task_id,url,_,_) in EXPECTED.items():
   row=next(x for x in t["tasks"] if x["task_id"]==task_id)
   obs=records[task_id]["source_observations"]
   self.assertEqual([x["source_url"] for x in obs],[url,packet_oxford_url()])
   self.assertEqual([x["observed_on"] for x in obs],["2026-12-02","2026-12-02"])
   self.assertEqual(row["review_status"],"PENDING_INDEPENDENT_REVIEW"); self.assertIs(row["approval"],False)
   self.assertIsNone(row["reviewer_identity"]); self.assertIsNone(row["reviewer_signed_at"])
   self.assertTrue(all(row[k]=="PENDING" for k in ("english_definition_review","myanmar_meaning_review","original_example_review","exact_sense_cefr_review","pronunciation_review","named_entity_review","legacy_wordnet_provenance_review","cross_level_conflict_review","unsubstantiated_cefr_risk_review")))
 def test_bathroom_regional_and_burmese_gloss_ambiguity_is_flagged(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="bathroom")
  self.assertIn("British",r["myanmar_qa"]["observation"]); self.assertTrue(any("US" in x for x in r["cross_level_and_sense_risks"]))
 def test_table_b1_information_and_set_table_senses_are_separate(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="table")
  self.assertTrue(any("B1 information-table" in x for x in r["cross_level_and_sense_risks"]))
 def test_window_b1_computer_sense_is_separate(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="window")
  self.assertTrue(any("B1 computer-screen window" in x for x in r["cross_level_and_sense_risks"]))
 def test_room_b1_space_sense_is_separate(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="room")
  self.assertTrue(any("B1 room meaning available space" in x for x in r["cross_level_and_sense_risks"]))
 def test_chair_role_and_verb_senses_are_separate(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="chair")
  self.assertTrue(any("academic position" in x for x in r["cross_level_and_sense_risks"]))
 def test_bed_flower_and_seabed_senses_are_separate(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="bed")
  self.assertTrue(any("flower bed" in x for x in r["cross_level_and_sense_risks"]))
 def test_kitchen_burmese_naturalness_prompt_is_present(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="kitchen")
  self.assertIn("မီးဖိုချောင်",r["myanmar_qa"]["observation"])
 def test_chair_burmese_register_prompt_is_present(self):
  _,_,p=self.fresh(); r=next(x for x in p["records"] if x["headword"]=="chair")
  self.assertIn("ကုလားထိုင်",r["myanmar_qa"]["observation"])
 def test_wordnet_mapping_is_not_claimed(self):
  _,_,p=self.fresh(); self.assertIs(p["legacy_wordnet_context"]["headword_synset_mapping_performed"],False)
 def test_named_entity_screen_is_not_claimed(self):
  _,_,p=self.fresh(); self.assertEqual(p["named_entity_screening"]["status"],"NOT_PERFORMED")
 def test_project_wide_cross_level_audit_is_not_claimed(self):
  _,_,p=self.fresh(); self.assertEqual(p["cross_level_conflict_screening"]["status"],"PARTIAL_SENSE_NOTES_ONLY")
 def test_shortlist_snapshot_tampering_is_rejected(self):
  s,t,p=self.fresh(); p["records"][0]["shortlist_snapshot"]["example_sentence"]="Changed."
  self.assertTrue(validate_data(s,t,p))
 def test_task_reviewer_or_approval_tampering_is_rejected(self):
  s,t,p=self.fresh(); row=next(x for x in t["tasks"] if x["task_id"]=="CEFR1000-A1-0094"); row["reviewer_identity"]="invented"
  self.assertTrue(validate_data(s,t,p))
  s,t,p=self.fresh(); next(x for x in t["tasks"] if x["task_id"]=="CEFR1000-A1-0094")["approval"]=True
  self.assertTrue(validate_data(s,t,p))
 def test_independent_signoff_and_release_approval_cannot_be_fabricated(self):
  s,t,p=self.fresh(); p["records"][0]["independent_signoff"]=True; self.assertTrue(validate_data(s,t,p))
  s,t,p=self.fresh(); p["records"][0]["release_approval"]=True; self.assertTrue(validate_data(s,t,p))
 def test_oxford_cannot_be_promoted_to_exact_sense(self):
  s,t,p=self.fresh(); p["records"][0]["source_observations"][1]["label_scope"]="EXACT_SENSE_CEFR"; self.assertTrue(validate_data(s,t,p))
 def test_wrong_cambridge_cefr_label_is_rejected(self):
  s,t,p=self.fresh(); p["records"][0]["source_observations"][0]["cefr_label"]="B1"; self.assertTrue(validate_data(s,t,p))
 def test_wrong_oxford_pdf_line_is_rejected(self):
  s,t,p=self.fresh(); p["records"][0]["source_observations"][1]["pdf_text_line"]=999; self.assertTrue(validate_data(s,t,p))
 def test_non_official_source_host_is_rejected(self):
  s,t,p=self.fresh(); p["records"][0]["source_observations"][0]["source_url"]="https://example.org/fake"; self.assertTrue(validate_data(s,t,p))
if __name__=="__main__": unittest.main(verbosity=2)
