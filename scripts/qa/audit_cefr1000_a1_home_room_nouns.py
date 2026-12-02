#!/usr/bin/env python3
"""Fail-closed integrity audit for A1 CEFR-1000 home/room noun research leads."""
from __future__ import annotations
import hashlib, json
from pathlib import Path
from urllib.parse import urlparse
ROOT=Path(__file__).resolve().parents[2]
SHORTLIST_PATH=ROOT/"draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH=ROOT/"draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
PACKET_PATH=ROOT/"draft/CEFR-1000-EVIDENCE-2026-12-02-A1-HOME-AND-ROOM-NOUNS-EXACT-SENSE-TRIAGE.json"
SHORTLIST_SHA="475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA="2a86e300f5dcb5d63dd4d3250113305c600853e8"
PACKET_SHA="e0a90a9e13b63a4d69001470419fb26832726549"
DATE="2026-12-02"
OXFORD_URL="https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/The_Oxford_3000_by_CEFR_level.pdf"
EXPECTED={
 "table":("CEFR1000-A1-0094","https://dictionary.cambridge.org/us/dictionary/learner-english/table?q=table_1",767,3),
 "chair":("CEFR1000-A1-0095","https://dictionary.cambridge.org/us/dictionary/learner-english/chair",137,1),
 "door":("CEFR1000-A1-0096","https://dictionary.cambridge.org/us/dictionary/learner-english/door",219,1),
 "window":("CEFR1000-A1-0097","https://dictionary.cambridge.org/us/dictionary/learner-english/window",893,3),
 "bed":("CEFR1000-A1-0164","https://dictionary.cambridge.org/us/dictionary/learner-english/bed",70,1),
 "room":("CEFR1000-A1-0165","https://dictionary.cambridge.org/dictionary/learner-english/room",667,3),
 "kitchen":("CEFR1000-A1-0166","https://dictionary.cambridge.org/dictionary/learner-english/kitchen",426,2),
 "bathroom":("CEFR1000-A1-0167","https://dictionary.cambridge.org/dictionary/learner-english/bathroom",64,1),
 "clock":("CEFR1000-A1-0168","https://dictionary.cambridge.org/dictionary/learner-english/clock",153,1),
 "desk":("CEFR1000-A1-0169","https://dictionary.cambridge.org/us/dictionary/learner-english/desk",202,1)
}
REVIEW_FIELDS=("english_definition_review","myanmar_meaning_review","original_example_review","exact_sense_cefr_review","pronunciation_review","named_entity_review","legacy_wordnet_provenance_review","cross_level_conflict_review","unsubstantiated_cefr_risk_review")
LEVELS=("A1","A2","B1","B2","C1")
def read_json(path):
 value=json.loads(path.read_text(encoding="utf-8"))
 if not isinstance(value,dict): raise ValueError(f"{path.name} must be an object")
 return value
def git_blob_sha(path):
 raw=path.read_bytes()
 return hashlib.sha1(b"blob "+str(len(raw)).encode("ascii")+b"\0"+raw).hexdigest()
def validate_data(shortlist,tasks,packet):
 errors=[]
 if packet.get("scope")!="CEFR-1000 ONLY" or packet.get("status")!="AUTHOR_SIDE_RESEARCH_LEADS_ONLY_NOT_INDEPENDENT_VERIFICATION": errors.append("packet scope/status mismatch")
 if packet.get("created_on")!=DATE or packet.get("provenance",{}).get("observed_on")!=DATE: errors.append("packet observation date mismatch")
 frozen=packet.get("frozen_inputs",{})
 if frozen.get("shortlist_blob_sha")!=SHORTLIST_SHA or frozen.get("review_tasks_blob_sha")!=TASKS_SHA: errors.append("frozen shortlist/task SHA mismatch")
 if shortlist.get("scope_target")!={level:200 for level in LEVELS} or len(shortlist.get("entries",[]))!=1000: errors.append("shortlist must remain 1,000 entries / 200 per level")
 if len(tasks.get("tasks",[]))!=1000 or tasks.get("source_shortlist_blob_sha")!=SHORTLIST_SHA: errors.append("review task manifest scope/provenance changed")
 prov=packet.get("provenance",{})
 if prov.get("independent_reviewer") is not None or prov.get("independent_signoff") is not False or prov.get("author_side_only") is not True: errors.append("packet must remain unsigned author-side research")
 if prov.get("direct_page_access")!="CAMBRIDGE_NOT_CONFIRMED_HTTP_403_OXFORD_PDF_OPENED": errors.append("publisher access provenance mismatch")
 if packet.get("legacy_wordnet_context",{}).get("headword_synset_mapping_performed") is not False: errors.append("WordNet mapping cannot be claimed")
 if packet.get("named_entity_screening",{}).get("status")!="NOT_PERFORMED": errors.append("comprehensive named-entity screening cannot be claimed")
 if packet.get("cross_level_conflict_screening",{}).get("status")!="PARTIAL_SENSE_NOTES_ONLY": errors.append("project-wide cross-level audit cannot be claimed")
 records=packet.get("records",[])
 if not isinstance(records,list) or len(records)!=10: return errors+["packet must contain exactly ten records"]
 by_word={r.get("headword"):r for r in records if isinstance(r,dict)}
 if set(by_word)!=set(EXPECTED) or len(by_word)!=len(records): errors.append("packet headword set/uniqueness mismatch")
 entries=[e for e in shortlist.get("entries",[]) if isinstance(e,dict)]
 task_by_id={t.get("task_id"):t for t in tasks.get("tasks",[]) if isinstance(t,dict)}
 for word,(task_id,cam_url,pdf_line,pdf_page) in EXPECTED.items():
  record=by_word.get(word)
  if record is None: continue
  if (record.get("task_id"),record.get("part_of_speech"))!=(task_id,"noun"): errors.append(f"{word}: task/POS mismatch")
  matches=[e for e in entries if e.get("word")==word and e.get("level")=="A1" and e.get("part_of_speech")=="noun"]
  if len(matches)!=1:
   errors.append(f"{word}: expected one A1 noun shortlist row"); continue
  entry=matches[0]
  snap={"english_definition":entry.get("english_definition"),"burmese_meaning":entry.get("burmese_meaning"),"example_sentence":entry.get("example_sentence")}
  if record.get("shortlist_snapshot")!=snap: errors.append(f"{word}: shortlist snapshot mismatch")
  if entry.get("editorial_hold") is not True: errors.append(f"{word}: editorial hold removed")
  for flag in ("reviewed_english","reviewed_burmese","reviewed_example","reviewed_level","reviewed_pronunciation","release_approved"):
   if entry.get(flag) is not False: errors.append(f"{word}: {flag} must remain false")
  task=task_by_id.get(task_id)
  if not task or task.get("headword")!=word or task.get("level")!="A1" or task.get("part_of_speech")!="noun": errors.append(f"{word}: task linkage mismatch"); continue
  if task.get("review_status")!="PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False: errors.append(f"{word}: task must remain pending/unapproved")
  if any(task.get(k) is not None for k in ("reviewer_assigned","reviewer_identity","reviewer_signed_at")): errors.append(f"{word}: reviewer identity/signature must remain null")
  for field in REVIEW_FIELDS:
   if task.get(field)!="PENDING": errors.append(f"{word}: {field} must remain PENDING")
  if task.get("source_evidence_urls")!=[cam_url,OXFORD_URL] or task.get("source_observed_on")!=DATE: errors.append(f"{word}: task source leads/date mismatch")
  obs=record.get("source_observations",[])
  if not isinstance(obs,list) or len(obs)!=2: errors.append(f"{word}: exactly two publisher observations required"); continue
  cam,ox=obs
  if (cam.get("source_url"),cam.get("observed_on"),cam.get("cefr_label"),cam.get("label_scope"),cam.get("direct_page_access"))!=(cam_url,DATE,"A1","EXACT_SENSE_CEFR","NOT_CONFIRMED_HTTP_403"): errors.append(f"{word}: Cambridge exact-sense observation mismatch")
  if cam.get("publisher")!="Cambridge University Press" or cam.get("capture_method")!="OFFICIAL_SEARCH_RESULT_EXTRACT" or not cam.get("search_extract"): errors.append(f"{word}: Cambridge capture provenance incomplete")
  cp=urlparse(str(cam.get("source_url","")))
  if cp.scheme!="https" or cp.hostname!="dictionary.cambridge.org": errors.append(f"{word}: non-official Cambridge host")
  if (ox.get("source_url"),ox.get("observed_on"),ox.get("cefr_label"),ox.get("label_scope"),ox.get("part_of_speech"),ox.get("pdf_text_line"),ox.get("pdf_page"),ox.get("direct_page_access"))!=(OXFORD_URL,DATE,"A1","HEADWORD_POS_ONLY","noun",pdf_line,pdf_page,"CONFIRMED_OPEN_PDF_LINES"): errors.append(f"{word}: Oxford PDF observation mismatch")
  if ox.get("publisher")!="Oxford University Press" or ox.get("capture_method")!="OFFICIAL_PDF_OPEN_AND_LINE_CAPTURE": errors.append(f"{word}: Oxford capture provenance incomplete")
  op=urlparse(str(ox.get("source_url","")))
  if op.scheme!="https" or op.hostname!="www.oxfordlearnersdictionaries.com": errors.append(f"{word}: non-official Oxford host")
  if record.get("status")!="AUTHOR_SIDE_OBSERVATION_NOT_REVIEWED" or record.get("independent_review_status")!="NOT_REVIEWED": errors.append(f"{word}: record must remain not reviewed")
  if record.get("independent_reviewer") is not None or record.get("independent_signoff") is not False or record.get("release_approval") is not False: errors.append(f"{word}: reviewer/signoff/approval cannot be fabricated")
  if record.get("myanmar_qa",{}).get("current_gloss")!=entry.get("burmese_meaning"): errors.append(f"{word}: Myanmar snapshot mismatch")
  if record.get("example_grammar_qa",{}).get("current_example")!=entry.get("example_sentence"): errors.append(f"{word}: example snapshot mismatch")
  if not record.get("cross_level_and_sense_risks") or not record.get("myanmar_qa",{}).get("observation") or not record.get("example_grammar_qa",{}).get("grammar"): errors.append(f"{word}: editorial notes missing")
 return errors
def main():
 shortlist=read_json(SHORTLIST_PATH); tasks=read_json(TASKS_PATH); packet=read_json(PACKET_PATH)
 for label,path,expected in (("shortlist",SHORTLIST_PATH,SHORTLIST_SHA),("tasks",TASKS_PATH,TASKS_SHA),("packet",PACKET_PATH,PACKET_SHA)):
  if git_blob_sha(path)!=expected:
   print(f"ERROR: {label} Git blob SHA mismatch"); return 1
 errors=validate_data(shortlist,tasks,packet)
 if errors:
  for error in errors: print("ERROR:",error)
  return 1
 print("PASS: ten A1 home/room noun source leads; Cambridge exact-sense and Oxford headword/POS provenance pinned; human review and release fields remain pending/unapproved.")
 return 0
if __name__=="__main__":
 raise SystemExit(main())
