#!/usr/bin/env python3
"""Fail-closed audit for the 2026-12-02 A2 lexical-conflict research tranche."""
from __future__ import annotations
import hashlib, json, sys
from pathlib import Path
from urllib.parse import urlparse

ROOT=Path(__file__).resolve().parents[2]
DRAFT=ROOT/"draft"
SHORTLIST_PATH=DRAFT/"CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH=DRAFT/"CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
PACKET_PATH=DRAFT/"CEFR-1000-EVIDENCE-2026-12-02-A2-LEXICAL-CONFLICT-TRANCHE.json"
SHORTLIST_SHA="475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA="2a4a098a23910ebdf56d1507fe69e5d822848477"  # packet-era task snapshot
CURRENT_TASKS_SHA="b69eb17ce4bef363c774024439c2e2f928e68500"
PACKET_SHA="77ac930e0bc1c2cef985e956664f9180017fda50"
DATE="2026-12-02"
EXPECTED={
 "idea":("CEFR1000-A2-0256","noun","A1","CAMBRIDGE_A2_SUGGESTION_SENSE_VS_OXFORD_A1_HEADWORD_POS_DIFFERENCE",{"A2","B1","B2"}),
 "community":("CEFR1000-A2-0257","noun","A2","CAMBRIDGE_B2_AREA_AND_INTEREST_SENSES_VS_OXFORD_A2_HEADWORD_POS_DIFFERENCE",{"B2"}),
 "general":("CEFR1000-A2-0260","adjective","A2","CAMBRIDGE_B1_NOT_DETAILED_SENSE_VS_OXFORD_A2_HEADWORD_POS_DIFFERENCE",{"B1","B2"}),
 "history":("CEFR1000-A2-0261","noun","A1","CAMBRIDGE_A2_PAST_AND_SUBJECT_SENSE_VS_OXFORD_A1_HEADWORD_POS_DIFFERENCE",{"A2"}),
 "reason":("CEFR1000-A2-0267","noun",None,"CAMBRIDGE_A2_EXPLANATION_SENSE_LEAD",{"A2","B2",None}),
 "within":("CEFR1000-A2-0268","preposition","B1","CAMBRIDGE_B1_TIME_AND_DISTANCE_SENSES_OXFORD_B1_HEADWORD_POS_ALIGNMENT",{"B1","B2",None}),
 "human":("CEFR1000-A2-0273","adjective","A2","CAMBRIDGE_B1_RELATING_TO_PEOPLE_SENSE_VS_OXFORD_A2_HEADWORD_POS_DIFFERENCE",{"B1"}),
 "special":("CEFR1000-A2-0274","adjective","A2","CAMBRIDGE_B1_DIFFERENT_SENSE_VS_A2_VERY_GOOD_SENSE_OXFORD_A2_HEADWORD_POS_DIFFERENCE",{"A2","B1","B2"}),
}
def blob_sha(path):
 data=path.read_bytes()
 return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()

def validate_data(shortlist,tasks_data,packet):
 errors=[]
 entries=shortlist.get("entries",[]); tasks=tasks_data.get("tasks",[])
 if len(entries)!=1000: errors.append("shortlist must remain exactly 1000")
 if len(tasks)!=1000: errors.append("review-task inventory must remain exactly 1000")
 counts={l:sum(1 for e in entries if e.get("level")==l) for l in ("A1","A2","B1","B2","C1")}
 if counts!={l:200 for l in counts}: errors.append("exactly 200 shortlist entries per level required")
 task_by_id={t.get("task_id"):t for t in tasks if isinstance(t,dict)}
 if len(task_by_id)!=1000: errors.append("review-task IDs must remain unique")
 if packet.get("project_scope")!="USER_APPROVED_1000_TOTAL_A1_C1_NOT_SUPERSEDED_5000": errors.append("approved 1000-total scope mismatch")
 if packet.get("status")!="AUTHOR_SIDE_RESEARCH_ONLY_NOT_INDEPENDENT_REVIEW_OR_APPROVAL": errors.append("packet must remain author-side only")
 if packet.get("observed_on")!=DATE: errors.append("observation date mismatch")
 if packet.get("shortlist_blob_sha")!=SHORTLIST_SHA or packet.get("review_tasks_blob_sha")!=TASKS_SHA: errors.append("frozen shortlist/task provenance SHA mismatch")
 if "canonical review-task file was not modified" not in packet.get("review_task_linkage_note",""): errors.append("canonical task-file non-mutation must be disclosed")
 records=packet.get("records",[])
 if not isinstance(records,list) or len(records)!=8: errors.append("exactly eight A2 lexical-conflict records required"); records=records if isinstance(records,list) else []
 seen=set()
 by_key={(e.get("level"),str(e.get("word","")).casefold(),e.get("part_of_speech")):e for e in entries if isinstance(e,dict)}
 for r in records:
  if not isinstance(r,dict): errors.append("malformed research record"); continue
  word=r.get("headword")
  if word not in EXPECTED or word in seen: errors.append(f"unexpected/duplicate headword {word!r}"); continue
  seen.add(word)
  task_id,pos,ox_level,candidate,cam_levels=EXPECTED[word]
  if r.get("task_id")!=task_id or r.get("level")!="A2" or r.get("part_of_speech")!=pos: errors.append(f"task/level/POS identity mismatch for {word}")
  if r.get("candidate_level_assessment")!=candidate: errors.append(f"candidate disposition mismatch for {word}")
  frozen=by_key.get(("A2",word.casefold(),pos)); snap=r.get("frozen_shortlist",{})
  if not frozen: errors.append(f"frozen shortlist row missing for {word}")
  else:
   for field in ("english_definition","burmese_meaning","example_sentence","source_path","source_index","editorial_hold","reviewed_english","reviewed_burmese","reviewed_example","reviewed_level","reviewed_pronunciation","release_approved"):
    if snap.get(field)!=frozen.get(field): errors.append(f"frozen snapshot mismatch {word}:{field}")
   if frozen.get("editorial_hold") is not True or frozen.get("release_approved") is not False: errors.append(f"editorial hold changed for {word}")
   for flag in ("reviewed_english","reviewed_burmese","reviewed_example","reviewed_level","reviewed_pronunciation"):
    if frozen.get(flag) is not False: errors.append(f"{flag} must remain false for {word}")
  task=task_by_id.get(task_id); state=r.get("task_state",{})
  if not task or task.get("level")!="A2" or task.get("headword")!=word or task.get("part_of_speech")!=pos: errors.append(f"review task identity mismatch for {word}")
  else:
   if task.get("review_status")!="PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False: errors.append(f"review task must remain pending for {word}")
   if task.get("reviewer_identity") or task.get("reviewer_signed_at"): errors.append(f"reviewer signature cannot be fabricated for {word}")
  if state.get("review_status")!="PENDING_INDEPENDENT_REVIEW" or state.get("approval") is not False or state.get("reviewer_identity") or state.get("reviewer_signed_at"): errors.append(f"packet task state must remain unsigned/pending for {word}")
  if not r.get("myanmar_editorial_note") or not r.get("proposed_myanmar_example_translation") or not r.get("example_grammar_note"): errors.append(f"Myanmar/example QA notes missing for {word}")
  obs=r.get("source_observations",[])
  if not isinstance(obs,list) or not obs: errors.append(f"source observations missing for {word}"); continue
  cam=[x for x in obs if x.get("publisher")=="Cambridge University Press"]
  ox=[x for x in obs if x.get("publisher")=="Oxford University Press"]
  if len(cam)!=1: errors.append(f"one Cambridge observation required for {word}")
  else:
   c=cam[0]; u=urlparse(c.get("source_url",""))
   if u.scheme!="https" or u.hostname!="dictionary.cambridge.org" or u.path.rstrip("/").split("/")[-1]!=word: errors.append(f"Cambridge URL mismatch for {word}")
   if c.get("observed_on")!=DATE or c.get("capture_method")!="PUBLISHER_SEARCH_RESULT_EXTRACT" or c.get("direct_page_access")!="HTTP_403_CONFIRMED" or c.get("independent_review") is not False: errors.append(f"Cambridge provenance/access boundary mismatch for {word}")
   labels={x.get("cefr_label") for x in c.get("sense_level_observations",[])}
   if labels!=cam_levels: errors.append(f"Cambridge exact-sense label set mismatch for {word}: {labels}")
  if ox_level is None:
   if ox: errors.append(f"unexpected Oxford label for {word}")
  elif len(ox)!=1: errors.append(f"one Oxford headword/POS observation required for {word}")
  else:
   o=ox[0]; u=urlparse(o.get("source_url",""))
   if u.scheme!="https" or u.hostname!="www.oxfordlearnersdictionaries.com": errors.append(f"Oxford URL mismatch for {word}")
   if o.get("cefr_label")!=ox_level or o.get("label_scope")!="HEADWORD_POS_ONLY_NOT_EXACT_SENSE": errors.append(f"Oxford label/scope mismatch for {word}")
   if o.get("observed_on")!=DATE or o.get("capture_method")!="OFFICIAL_WORDLIST_SEARCH_RESULT_EXTRACT" or o.get("direct_page_access")!="PARTIAL_WORDLIST_OPENED_TARGET_LINE_NOT_CAPTURED" or o.get("independent_review") is not False: errors.append(f"Oxford provenance/access boundary mismatch for {word}")
 if seen!=set(EXPECTED): errors.append("packet must cover the exact eight expected headwords")
 if packet.get("counts_by_level")!={l:200 for l in ("A1","A2","B1","B2","C1")}: errors.append("packet must preserve 200 per level")
 if packet.get("independently_approved_by_level")!={l:0 for l in ("A1","A2","B1","B2","C1")}: errors.append("independent approvals must remain zero")
 limits=packet.get("source_access_limitations",{})
 if "HTTP 403" not in limits.get("cambridge","") or "not exact-sense" not in limits.get("oxford",""): errors.append("source access limitations must remain explicit")
 wn=packet.get("historical_wordnet",{})
 if wn.get("status")!="UNRESOLVED" or wn.get("synset_mapping_performed") is not False: errors.append("historical WordNet provenance must remain unresolved")
 ne=packet.get("named_entity_screen",{})
 if ne.get("status")!="NOT_A_COMPREHENSIVE_MANUAL_SCREEN": errors.append("named-entity screening must not be overstated")
 boundary=packet.get("release_boundary",{})
 expected={"editorial_hold":True,"independent_approvals":0,"shortlist_modified":False,"review_tasks_modified":False,"audio_generated":False,"audio_listened":False,"physical_iphone_safari_review":False,"production_deployment":False}
 for k,v in expected.items():
  if boundary.get(k)!=v: errors.append(f"release boundary {k} must remain {v!r}")
 return errors

def main():
 try:
  for path,expected in ((SHORTLIST_PATH,SHORTLIST_SHA),(TASKS_PATH,CURRENT_TASKS_SHA),(PACKET_PATH,PACKET_SHA)):
   if blob_sha(path)!=expected: raise ValueError(f"Git blob SHA mismatch: {path.name}")
  data=json.loads(SHORTLIST_PATH.read_text(encoding="utf-8"))
  tasks=json.loads(TASKS_PATH.read_text(encoding="utf-8"))
  packet=json.loads(PACKET_PATH.read_text(encoding="utf-8"))
  errors=validate_data(data,tasks,packet)
  if errors:
   for e in errors: print("FAIL:",e)
   print(f"BLOCKED: {len(errors)} research-integrity failure(s); no approval inferred"); return 1
  print("PASS: eight A2 exact-sense records, dated publisher provenance, Myanmar/example QA and pending-state boundaries.")
  print("READ-ONLY: no shortlist, review-task, reviewer, approval, audio, device-QA, hosting or deployment state changed.")
  return 0
 except (OSError,UnicodeError,json.JSONDecodeError,ValueError) as exc:
  print("BLOCKED:",exc); return 1
if __name__=="__main__": sys.exit(main())
