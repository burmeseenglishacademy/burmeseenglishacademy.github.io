#!/usr/bin/env python3
"""Fail-closed author-side audit for the 2026-12-02 A2 core-sense tranche.

This checks immutable provenance and honest review boundaries. It does not
judge language, grant CEFR approval, or write review/approval fields.
"""
from __future__ import annotations
import hashlib, json
from pathlib import Path
from urllib.parse import urlparse

ROOT=Path(__file__).resolve().parents[2]
DRAFT=ROOT/"draft"
SHORTLIST_PATH=DRAFT/"CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH=DRAFT/"CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
PACKET_PATH=DRAFT/"CEFR-1000-EVIDENCE-2026-12-02-A2-CORE-SENSE-CONFLICT-TRANCHE.json"
SHORTLIST_SHA="475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA="61c4eeb74e0a3e514572a586b154404cb9363190"
PACKET_SHA="004b543bf5935eddb454a52322f0fef399eea653"
DATE="2026-12-02"
EXPECTED={
 "world":("CEFR1000-A2-0201","noun",{"A1","A2","B1"},"CURRENT_A2_ENTRY_USES_CAMBRIDGE_A1_EARTH_SENSE; CAMBRIDGE_A2_LIFE_EXPERIENCE_SENSE_IS_DIFFERENT"),
 "through":("CEFR1000-A2-0203","preposition",{"A2"},"ALIGNS_WITH_CAMBRIDGE_A2_PLACE_SENSE"),
 "part":("CEFR1000-A2-0205","noun",{"A1","A2","B1","C2"},"CURRENT_DEFINITION_AND_EXAMPLE_MAY_SELECT_A1_COMPONENT_SENSE; A2_SOME_NOT_ALL_SENSE_NEEDS_EXACTER_WORDING"),
 "better":("CEFR1000-A2-0206","adjective",{"A1","A2"},"CURRENT_ADJECTIVE_QUALITY_SENSE_IS_CAMBRIDGE_A1; A2_HAD_BETTER_IS_A_FIXED_CONSTRUCTION_NOT_THIS_ADJECTIVE_SENSE"),
 "must":("CEFR1000-A2-0209","modal verb",{"A2","B1","B2"},"ALIGNS_WITH_CAMBRIDGE_A2_NECESSITY_SENSE; KEEP_B1_SUGGESTION_AND_B2_DEDUCTION_SEPARATE"),
 "show":("CEFR1000-A2-0210","verb",{"A1","B1","B2"},"CURRENT_VERB_LET_SOMEONE_SEE_SENSE_IS_CAMBRIDGE_A1_NOT_A2"),
 "line":("CEFR1000-A2-0225","noun",{"A2","B1","B2"},"ALIGNS_WITH_CAMBRIDGE_A2_MARK_SENSE"),
 "side":("CEFR1000-A2-0223","noun",{"A2"},"ALIGNS_WITH_CAMBRIDGE_A2_SURFACE_SENSE; CURRENT_GLOSS_MAY_BLUR_SURFACE_AND_EDGE"),
}
def git_blob_sha(path:Path)->str:
 data=path.read_bytes()
 return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
def load(path:Path):
 return json.loads(path.read_text(encoding="utf-8"))
def validate_data(shortlist:dict,tasks_data:dict,packet:dict)->list[str]:
 errors=[]
 entries=shortlist.get("entries",[])
 tasks=tasks_data.get("tasks",[])
 if len(entries)!=1000: errors.append("shortlist must contain exactly 1000 entries")
 counts={level:sum(e.get("level")==level for e in entries) for level in ("A1","A2","B1","B2","C1")}
 if counts!={level:200 for level in counts}: errors.append("shortlist must contain exactly 200 entries per level")
 if len(tasks)!=1000: errors.append("review task inventory must contain exactly 1000 tasks")
 task_by_id={t.get("task_id"):t for t in tasks if isinstance(t,dict)}
 if len(task_by_id)!=1000: errors.append("review task IDs must be unique")
 if packet.get("project_scope")!="USER_APPROVED_1000_TOTAL_A1_C1_NOT_SUPERSEDED_5000": errors.append("project scope mismatch")
 if packet.get("status")!="AUTHOR_SIDE_RESEARCH_ONLY_NOT_INDEPENDENT_REVIEW_OR_APPROVAL": errors.append("packet must remain author-side only")
 if packet.get("observed_on")!=DATE: errors.append("observation date mismatch")
 if packet.get("shortlist_blob_sha")!=SHORTLIST_SHA or packet.get("review_tasks_blob_sha")!=TASKS_SHA: errors.append("frozen source blob SHA mismatch")
 if packet.get("counts_by_level")!={l:200 for l in ("A1","A2","B1","B2","C1")}: errors.append("packet counts must remain 200 per level")
 if packet.get("independently_approved_by_level")!={l:0 for l in ("A1","A2","B1","B2","C1")}: errors.append("packet approvals must remain zero")
 records=packet.get("records",[])
 if not isinstance(records,list) or len(records)!=len(EXPECTED): errors.append("exactly eight research records required"); records=records if isinstance(records,list) else []
 by_key={(e.get("level"),str(e.get("word","")).casefold(),e.get("part_of_speech")):e for e in entries if isinstance(e,dict)}
 seen=set()
 for record in records:
  if not isinstance(record,dict): errors.append("malformed research record"); continue
  word=record.get("headword")
  if word not in EXPECTED or word in seen: errors.append(f"unexpected or duplicate headword: {word!r}"); continue
  seen.add(word)
  task_id,pos,expected_labels,expected_assessment=EXPECTED[word]
  if record.get("task_id")!=task_id or record.get("level")!="A2" or record.get("part_of_speech")!=pos: errors.append(f"task/level/POS mismatch for {word}")\n  if record.get("candidate_level_assessment")!=expected_assessment: errors.append(f"candidate assessment mismatch for {word}")
  frozen=by_key.get(("A2",word,pos))
  snap=record.get("frozen_shortlist",{})
  if not frozen: errors.append(f"shortlist row missing for {word}")
  else:
   for field in ("english_definition","burmese_meaning","example_sentence","source_path","source_index","editorial_hold","reviewed_english","reviewed_burmese","reviewed_example","reviewed_level","reviewed_pronunciation","release_approved"):
    if snap.get(field)!=frozen.get(field): errors.append(f"frozen shortlist mismatch {word}:{field}")
   if frozen.get("editorial_hold") is not True or frozen.get("release_approved") is not False: errors.append(f"editorial hold must remain for {word}")
   for field in ("reviewed_english","reviewed_burmese","reviewed_example","reviewed_level","reviewed_pronunciation"):
    if frozen.get(field) is not False: errors.append(f"{field} must remain false for {word}")
  task=task_by_id.get(task_id)
  state=record.get("task_state",{})
  if not task or task.get("level")!="A2" or task.get("headword")!=word or task.get("part_of_speech")!=pos: errors.append(f"review task linkage mismatch for {word}")
  else:
   if task.get("review_status")!="PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False: errors.append(f"task must remain pending/unapproved for {word}")
   if task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None or task.get("reviewer_assigned") is not None: errors.append(f"reviewer assignment/signature must remain absent for {word}")\n   for review_field in ("english_definition_review","myanmar_meaning_review","original_example_review","exact_sense_cefr_review","pronunciation_review","named_entity_review","legacy_wordnet_provenance_review","cross_level_conflict_review","unsubstantiated_cefr_risk_review"):\n    if task.get(review_field)!="PENDING": errors.append(f"{review_field} must remain PENDING for {word}")
   if task.get("source_observed_on")!=DATE: errors.append(f"task observation date missing for {word}")
  if state.get("review_status")!="PENDING_INDEPENDENT_REVIEW" or state.get("approval") is not False or state.get("reviewer_identity") is not None or state.get("reviewer_signed_at") is not None: errors.append(f"packet review state must remain pending for {word}")
  if not record.get("myanmar_editorial_note") or not record.get("proposed_myanmar_example_translation") or not record.get("example_grammar_note"): errors.append(f"bilingual/example QA notes missing for {word}")
  observations=record.get("source_observations",[])
  if not isinstance(observations,list) or not observations: errors.append(f"source observations missing for {word}"); continue
  labels=set()
  urls=set()
  for obs in observations:
   u=urlparse(obs.get("source_url",""))
   if u.scheme!="https" or u.hostname!="dictionary.cambridge.org" or u.path.rstrip("/").split("/")[-1]!=word: errors.append(f"non-Cambridge, wrong-headword or invalid URL for {word}")
   if obs.get("observed_on")!=DATE or obs.get("direct_page_access")!="HTTP_403_CONFIRMED" or obs.get("independent_review") is not False: errors.append(f"source access/review boundary mismatch for {word}")
   if obs.get("capture_method")!="PUBLISHER_OWNED_SEARCH_RESULT_EXTRACT": errors.append(f"capture method mismatch for {word}")
   if not obs.get("search_extract") or not obs.get("sense_level_observations"): errors.append(f"exact-sense extract missing for {word}")
   for sense in obs.get("sense_level_observations",[]):
    labels.add(sense.get("cefr_label"))
   urls.add(obs.get("source_url"))
  if labels!=expected_labels: errors.append(f"CEFR sense-label set mismatch for {word}: {labels}")
  if task:
   task_urls=set(task.get("source_evidence_urls",[]))
   if not urls.issubset(task_urls): errors.append(f"task URLs do not cover packet observations for {word}")
   if not task_urls: errors.append(f"task source URLs missing for {word}")
  if record.get("independent_review_status")!="NOT_REVIEWED" or record.get("independent_reviewer") is not None or record.get("independent_signoff") is not False or record.get("release_approval") is not False: errors.append(f"independent review must not be claimed for {word}")
 if seen!=set(EXPECTED): errors.append("packet does not cover exact expected eight headwords")
 limitations=packet.get("source_access_limitations",{})
 if "HTTP 403" not in limitations.get("cambridge",""): errors.append("Cambridge HTTP 403 limitation must remain explicit")
 if packet.get("historical_wordnet",{}).get("status")!="UNRESOLVED" or packet.get("historical_wordnet",{}).get("synset_mapping_performed") is not False: errors.append("historical WordNet provenance must remain unresolved")
 if packet.get("named_entity_screen",{}).get("status")!="NOT_A_COMPREHENSIVE_MANUAL_SCREEN": errors.append("named-entity screen must not be overstated")
 boundary=packet.get("release_boundary",{})
 expected_boundary={"editorial_hold":True,"independent_approvals":0,"shortlist_modified":False,"review_tasks_review_fields_modified":False,"audio_generated":False,"audio_listened":False,"physical_iphone_safari_review":False,"production_deployment":False}
 if boundary!=expected_boundary: errors.append("release boundary must remain fully blocked")
 return errors
def main()->int:
 for path,expected in ((SHORTLIST_PATH,SHORTLIST_SHA),(TASKS_PATH,TASKS_SHA),(PACKET_PATH,PACKET_SHA)):
  if not path.exists() or git_blob_sha(path)!=expected:
   print(f"FAIL: frozen blob SHA mismatch: {path.relative_to(ROOT)}")
   return 1
 errors=validate_data(load(SHORTLIST_PATH),load(TASKS_PATH),load(PACKET_PATH))
 if errors:
  print("FAIL: A2 core-sense tranche audit")
  for error in errors: print(" - "+error)
  return 1
 print("PASS: eight A2 author-side source records, exact task linkage, frozen shortlist, provenance and no-approval boundary")
 print("NOT independent review; NOT release approval.")
 return 0
if __name__=="__main__": raise SystemExit(main())
