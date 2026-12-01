#!/usr/bin/env python3
"""Adversarial tests for the A2 core-sense research and no-approval boundary."""
from pathlib import Path
import copy, json, sys, unittest
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"/"qa"))
from audit_cefr1000_a2_core_sense_conflicts import validate_data
SHORTLIST=json.loads((ROOT/"draft/CEFR-1000-PROVISIONAL-SHORTLIST.json").read_text(encoding="utf-8"))
TASKS=json.loads((ROOT/"draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json").read_text(encoding="utf-8"))
PACKET=json.loads((ROOT/"draft/CEFR-1000-EVIDENCE-2026-12-02-A2-CORE-SENSE-CONFLICT-TRANCHE.json").read_text(encoding="utf-8"))
class CoreSenseTests(unittest.TestCase):
 def errors(self,p=None,s=None,t=None):
  return validate_data(copy.deepcopy(SHORTLIST if s is None else s),copy.deepcopy(TASKS if t is None else t),copy.deepcopy(PACKET if p is None else p))
 def record(self,p,word): return next(x for x in p["records"] if x["headword"]==word)
 def task(self,t,word): return next(x for x in t["tasks"] if x["level"]=="A2" and x["headword"]==word)
 def test_frozen_packet_passes(self): self.assertEqual(self.errors(),[])
 def test_missing_record_fails(self):
  p=copy.deepcopy(PACKET); p["records"].pop(); self.assertTrue(self.errors(p=p))
 def test_duplicate_record_fails(self):
  p=copy.deepcopy(PACKET); p["records"][-1]=copy.deepcopy(p["records"][0]); self.assertTrue(self.errors(p=p))
 def test_unknown_word_fails(self):
  p=copy.deepcopy(PACKET); p["records"][0]["headword"]="invented"; self.assertTrue(self.errors(p=p))
 def test_wrong_task_id_fails(self):
  p=copy.deepcopy(PACKET); self.record(p,"world")["task_id"]="CEFR1000-A2-0999"; self.assertTrue(self.errors(p=p))
 def test_wrong_level_fails(self):
  p=copy.deepcopy(PACKET); self.record(p,"world")["level"]="B1"; self.assertTrue(self.errors(p=p))
 def test_wrong_pos_fails(self):
  p=copy.deepcopy(PACKET); self.record(p,"through")["part_of_speech"]="adverb"; self.assertTrue(self.errors(p=p))
 def test_cambridge_wrong_host_fails(self):
  p=copy.deepcopy(PACKET); self.record(p,"world")["source_observations"][0]["source_url"]="https://example.org/world"; self.assertTrue(self.errors(p=p))
 def test_cambridge_wrong_path_is_not_hidden(self):
  p=copy.deepcopy(PACKET); self.record(p,"world")["source_observations"][0]["source_url"]="https://dictionary.cambridge.org/dictionary/learner-english/wrong"; self.assertTrue(self.errors(p=p))
 def test_http_403_cannot_be_erased(self):
  p=copy.deepcopy(PACKET); self.record(p,"world")["source_observations"][0]["direct_page_access"]="DIRECT_INSPECTION"; self.assertTrue(self.errors(p=p))
 def test_observation_date_is_frozen(self):
  p=copy.deepcopy(PACKET); self.record(p,"world")["source_observations"][0]["observed_on"]="2026-12-01"; self.assertTrue(self.errors(p=p))
 def test_cefr_labels_are_sense_specific_and_frozen(self):
  p=copy.deepcopy(PACKET); self.record(p,"must")["source_observations"][0]["sense_level_observations"][0]["cefr_label"]="C1"; self.assertTrue(self.errors(p=p))
 def test_search_extract_required(self):
  p=copy.deepcopy(PACKET); self.record(p,"line")["source_observations"][0]["search_extract"]=""; self.assertTrue(self.errors(p=p))
 def test_source_cannot_claim_independent_review(self):
  p=copy.deepcopy(PACKET); self.record(p,"show")["source_observations"][0]["independent_review"]=True; self.assertTrue(self.errors(p=p))
 def test_packet_observation_url_required(self):
  p=copy.deepcopy(PACKET); self.record(p,"part")["source_observations"][0]["source_url"]="https://example.org/part"; self.assertTrue(self.errors(p=p))
 def test_packet_observation_date_required(self):
  p=copy.deepcopy(PACKET); self.record(p,"world")["source_observations"][0]["observed_on"]=None; self.assertTrue(self.errors(p=p))
 def test_task_approval_cannot_be_fabricated(self):
  t=copy.deepcopy(TASKS); self.task(t,"world")["approval"]=True; self.assertTrue(self.errors(t=t))
 def test_task_review_status_cannot_be_promoted(self):
  t=copy.deepcopy(TASKS); self.task(t,"world")["review_status"]="APPROVED"; self.assertTrue(self.errors(t=t))
 def test_reviewer_identity_cannot_be_fabricated(self):
  t=copy.deepcopy(TASKS); self.task(t,"world")["reviewer_identity"]="Reviewer A"; self.assertTrue(self.errors(t=t))
 def test_shortlist_hold_cannot_be_lifted(self):
  s=copy.deepcopy(SHORTLIST); next(x for x in s["entries"] if x["level"]=="A2" and x["word"]=="world")["editorial_hold"]=False; self.assertTrue(self.errors(s=s))
 def test_reviewed_flag_cannot_be_set(self):
  s=copy.deepcopy(SHORTLIST); next(x for x in s["entries"] if x["level"]=="A2" and x["word"]=="show")["reviewed_english"]=True; self.assertTrue(self.errors(s=s))
 def test_myanmar_translation_required(self):
  p=copy.deepcopy(PACKET); self.record(p,"side")["proposed_myanmar_example_translation"]=""; self.assertTrue(self.errors(p=p))
 def test_example_grammar_note_required(self):
  p=copy.deepcopy(PACKET); self.record(p,"must")["example_grammar_note"]=""; self.assertTrue(self.errors(p=p))
 def test_candidate_assessment_cannot_be_promoted(self):
  p=copy.deepcopy(PACKET); self.record(p,"world")["candidate_level_assessment"]="APPROVED_A2"; self.assertTrue(self.errors(p=p))
 def test_wordnet_mapping_cannot_be_claimed(self):
  p=copy.deepcopy(PACKET); p["historical_wordnet"]["synset_mapping_performed"]=True; self.assertTrue(self.errors(p=p))
 def test_wordnet_provenance_remains_unresolved(self):
  p=copy.deepcopy(PACKET); p["historical_wordnet"]["status"]="RESOLVED"; self.assertTrue(self.errors(p=p))
 def test_named_entity_screen_cannot_be_overstated(self):
  p=copy.deepcopy(PACKET); p["named_entity_screen"]["status"]="COMPLETE"; self.assertTrue(self.errors(p=p))
 def test_audio_generation_cannot_be_claimed(self):
  p=copy.deepcopy(PACKET); p["release_boundary"]["audio_generated"]=True; self.assertTrue(self.errors(p=p))
 def test_audio_listening_cannot_be_claimed(self):
  p=copy.deepcopy(PACKET); p["release_boundary"]["audio_listened"]=True; self.assertTrue(self.errors(p=p))
 def test_iphone_review_cannot_be_claimed(self):
  p=copy.deepcopy(PACKET); p["release_boundary"]["physical_iphone_safari_review"]=True; self.assertTrue(self.errors(p=p))
 def test_deployment_cannot_be_claimed(self):
  p=copy.deepcopy(PACKET); p["release_boundary"]["production_deployment"]=True; self.assertTrue(self.errors(p=p))
 def test_superseded_5000_scope_cannot_replace_1000(self):
  p=copy.deepcopy(PACKET); p["project_scope"]="SUPERSEDED_5000"; self.assertTrue(self.errors(p=p))
 def test_shortlist_sha_is_frozen(self):
  p=copy.deepcopy(PACKET); p["shortlist_blob_sha"]="0"*40; self.assertTrue(self.errors(p=p))
 def test_task_sha_is_frozen(self):
  p=copy.deepcopy(PACKET); p["review_tasks_blob_sha"]="0"*40; self.assertTrue(self.errors(p=p))
 def test_200_per_level_count_is_frozen(self):
  p=copy.deepcopy(PACKET); p["counts_by_level"]["A2"]=199; self.assertTrue(self.errors(p=p))
 def test_independent_approval_count_is_zero(self):
  p=copy.deepcopy(PACKET); p["independently_approved_by_level"]["A2"]=1; self.assertTrue(self.errors(p=p))
 def test_cambridge_access_limitation_is_explicit(self):
  p=copy.deepcopy(PACKET); p["source_access_limitations"]["cambridge"]="Direct inspection completed"; self.assertTrue(self.errors(p=p))
if __name__=="__main__": unittest.main(verbosity=2)
