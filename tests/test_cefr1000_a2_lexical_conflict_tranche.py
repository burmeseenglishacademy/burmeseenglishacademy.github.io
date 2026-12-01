#!/usr/bin/env python3
"""Adversarial tests for the author-side A2 lexical-conflict research packet."""
from pathlib import Path
import copy,json,sys,unittest
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"/"qa"))
from audit_cefr1000_a2_lexical_conflict_tranche import validate_data
SHORTLIST=json.loads((ROOT/"draft/CEFR-1000-PROVISIONAL-SHORTLIST.json").read_text(encoding="utf-8"))
TASKS=json.loads((ROOT/"draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json").read_text(encoding="utf-8"))
PACKET=json.loads((ROOT/"draft/CEFR-1000-EVIDENCE-2026-12-02-A2-LEXICAL-CONFLICT-TRANCHE.json").read_text(encoding="utf-8"))
class TrancheTests(unittest.TestCase):
 def errors(self,p=None,s=None,t=None):
  return validate_data(copy.deepcopy(SHORTLIST if s is None else s),copy.deepcopy(TASKS if t is None else t),copy.deepcopy(PACKET if p is None else p))
 def test_frozen_packet_passes(self): self.assertEqual(self.errors(),[])
 def test_missing_record_fails(self):
  p=copy.deepcopy(PACKET); p["records"].pop(); self.assertTrue(self.errors(p=p))
 def test_duplicate_headword_fails(self):
  p=copy.deepcopy(PACKET); p["records"][-1]=copy.deepcopy(p["records"][0]); self.assertTrue(self.errors(p=p))
 def test_unknown_headword_fails(self):
  p=copy.deepcopy(PACKET); p["records"][0]["headword"]="invented"; self.assertTrue(self.errors(p=p))
 def test_wrong_task_id_fails(self):
  p=copy.deepcopy(PACKET); p["records"][0]["task_id"]="CEFR1000-A2-0999"; self.assertTrue(self.errors(p=p))
 def test_wrong_level_fails(self):
  p=copy.deepcopy(PACKET); p["records"][0]["level"]="B1"; self.assertTrue(self.errors(p=p))
 def test_wrong_pos_fails(self):
  p=copy.deepcopy(PACKET); p["records"][0]["part_of_speech"]="verb"; self.assertTrue(self.errors(p=p))
 def test_cambridge_wrong_host_fails(self):
  p=copy.deepcopy(PACKET); p["records"][0]["source_observations"][0]["source_url"]="https://example.org/idea"; self.assertTrue(self.errors(p=p))
 def test_cambridge_wrong_path_fails(self):
  p=copy.deepcopy(PACKET); p["records"][0]["source_observations"][0]["source_url"]="https://dictionary.cambridge.org/dictionary/learner-english/wrong"; self.assertTrue(self.errors(p=p))
 def test_cambridge_403_cannot_be_erased(self):
  p=copy.deepcopy(PACKET); p["records"][0]["source_observations"][0]["direct_page_access"]="DIRECT_INSPECTION"; self.assertTrue(self.errors(p=p))
 def test_cambridge_date_is_frozen(self):
  p=copy.deepcopy(PACKET); p["records"][0]["source_observations"][0]["observed_on"]="2026-11-30"; self.assertTrue(self.errors(p=p))
 def test_cambridge_sense_label_set_is_frozen(self):
  p=copy.deepcopy(PACKET); p["records"][0]["source_observations"][0]["sense_level_observations"][0]["cefr_label"]="C1"; self.assertTrue(self.errors(p=p))
 def test_oxford_label_is_frozen(self):
  p=copy.deepcopy(PACKET); p["records"][0]["source_observations"][1]["cefr_label"]="A2"; self.assertTrue(self.errors(p=p))
 def test_oxford_headword_pos_is_not_exact_sense(self):
  p=copy.deepcopy(PACKET); p["records"][0]["source_observations"][1]["label_scope"]="EXACT_SENSE_LEVEL"; self.assertTrue(self.errors(p=p))
 def test_oxford_target_lines_not_claimed_directly_read(self):
  p=copy.deepcopy(PACKET); p["records"][0]["source_observations"][1]["direct_page_access"]="DIRECT_TARGET_LINES_READ"; self.assertTrue(self.errors(p=p))
 def test_cambridge_source_cannot_claim_independent_review(self):
  p=copy.deepcopy(PACKET); p["records"][0]["source_observations"][0]["independent_review"]=True; self.assertTrue(self.errors(p=p))
 def test_reviewer_identity_cannot_be_fabricated(self):
  p=copy.deepcopy(PACKET); p["records"][0]["task_state"]["reviewer_identity"]="Reviewer A"; self.assertTrue(self.errors(p=p))
 def test_task_approval_cannot_be_fabricated(self):
  t=copy.deepcopy(TASKS); x=next(x for x in t["tasks"] if x["task_id"]=="CEFR1000-A2-0256"); x["approval"]=True; self.assertTrue(self.errors(t=t))
 def test_task_review_status_cannot_be_promoted(self):
  t=copy.deepcopy(TASKS); x=next(x for x in t["tasks"] if x["task_id"]=="CEFR1000-A2-0256"); x["review_status"]="APPROVED"; self.assertTrue(self.errors(t=t))
 def test_shortlist_hold_cannot_be_lifted(self):
  s=copy.deepcopy(SHORTLIST); x=next(x for x in s["entries"] if x["word"]=="community" and x["level"]=="A2"); x["editorial_hold"]=False; self.assertTrue(self.errors(s=s))
 def test_reviewed_flag_cannot_be_set(self):
  s=copy.deepcopy(SHORTLIST); x=next(x for x in s["entries"] if x["word"]=="human" and x["level"]=="A2"); x["reviewed_burmese"]=True; self.assertTrue(self.errors(s=s))
 def test_myanmar_translation_is_required(self):
  p=copy.deepcopy(PACKET); p["records"][0]["proposed_myanmar_example_translation"]=""; self.assertTrue(self.errors(p=p))
 def test_example_grammar_note_is_required(self):
  p=copy.deepcopy(PACKET); p["records"][0]["example_grammar_note"]=""; self.assertTrue(self.errors(p=p))
 def test_candidate_disposition_is_frozen(self):
  p=copy.deepcopy(PACKET); p["records"][0]["candidate_level_assessment"]="APPROVED_A1"; self.assertTrue(self.errors(p=p))
 def test_wordnet_synset_mapping_cannot_be_claimed(self):
  p=copy.deepcopy(PACKET); p["historical_wordnet"]["synset_mapping_performed"]=True; self.assertTrue(self.errors(p=p))
 def test_wordnet_provenance_remains_unresolved(self):
  p=copy.deepcopy(PACKET); p["historical_wordnet"]["status"]="RESOLVED"; self.assertTrue(self.errors(p=p))
 def test_named_entity_screen_cannot_be_overstated(self):
  p=copy.deepcopy(PACKET); p["named_entity_screen"]["status"]="COMPLETE"; self.assertTrue(self.errors(p=p))
 def test_audio_generation_cannot_be_claimed(self):
  p=copy.deepcopy(PACKET); p["release_boundary"]["audio_generated"]=True; self.assertTrue(self.errors(p=p))
 def test_audio_listening_cannot_be_claimed(self):
  p=copy.deepcopy(PACKET); p["release_boundary"]["audio_listened"]=True; self.assertTrue(self.errors(p=p))
 def test_physical_iphone_qa_cannot_be_claimed(self):
  p=copy.deepcopy(PACKET); p["release_boundary"]["physical_iphone_safari_review"]=True; self.assertTrue(self.errors(p=p))
 def test_production_deployment_cannot_be_claimed(self):
  p=copy.deepcopy(PACKET); p["release_boundary"]["production_deployment"]=True; self.assertTrue(self.errors(p=p))
 def test_5000_scope_cannot_replace_1000_scope(self):
  p=copy.deepcopy(PACKET); p["project_scope"]="SUPERSEDED_5000"; self.assertTrue(self.errors(p=p))
 def test_shortlist_sha_is_frozen(self):
  p=copy.deepcopy(PACKET); p["shortlist_blob_sha"]="0"*40; self.assertTrue(self.errors(p=p))
 def test_task_sha_is_frozen(self):
  p=copy.deepcopy(PACKET); p["review_tasks_blob_sha"]="0"*40; self.assertTrue(self.errors(p=p))
 def test_200_per_level_count_is_frozen(self):
  p=copy.deepcopy(PACKET); p["counts_by_level"]["A2"]=199; self.assertTrue(self.errors(p=p))
 def test_independent_approval_count_is_zero(self):
  p=copy.deepcopy(PACKET); p["independently_approved_by_level"]["A2"]=1; self.assertTrue(self.errors(p=p))
 def test_source_access_limitations_are_explicit(self):
  p=copy.deepcopy(PACKET); p["source_access_limitations"]["cambridge"]="Direct inspection complete"; self.assertTrue(self.errors(p=p))
 def test_oxford_record_is_required_when_expected(self):
  p=copy.deepcopy(PACKET); p["records"][0]["source_observations"].pop(); self.assertTrue(self.errors(p=p))
if __name__=="__main__": unittest.main(verbosity=2)
