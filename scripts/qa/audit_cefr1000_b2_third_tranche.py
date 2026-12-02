#!/usr/bin/env python3
"""Fail-closed integrity audit for B2 CEFR-1000 third-tranche research leads."""
from __future__ import annotations
import hashlib, json
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[2]
SHORTLIST_PATH = ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH = ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-02-B2-THIRD-TRANCHE-EXACT-SENSE-TRIAGE.json"
SHORTLIST_SHA = "475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA = "2a4a098a23910ebdf56d1507fe69e5d822848477"  # packet-era snapshot
CURRENT_TASKS_SHA = "b69eb17ce4bef363c774024439c2e2f928e68500"
DATE = "2026-12-02"
ALLOWED_HOSTS = {"dictionary.cambridge.org", "www.oxfordlearnersdictionaries.com"}
REVIEW_FIELDS = ("english_definition_review","myanmar_meaning_review","original_example_review",
 "exact_sense_cefr_review","pronunciation_review","named_entity_review",
 "legacy_wordnet_provenance_review","cross_level_conflict_review","unsubstantiated_cefr_risk_review")
EXPECTED = {
 "broad":("CEFR1000-B2-0625","adjective","B2_CHALLENGED_"),
 "heavily":("CEFR1000-B2-0626","adverb","B2_CHALLENGED_"),
 "hide":("CEFR1000-B2-0627","verb","B2_CHALLENGED_"),
 "print":("CEFR1000-B2-0628","noun","B2_CHALLENGED_"),
 "reporting":("CEFR1000-B2-0629","noun","B2_UNSUBSTANTIATED_"),
 "closely":("CEFR1000-B2-0630","adverb","B2_CHALLENGED_"),
 "constantly":("CEFR1000-B2-0631","adverb","B2_CAMBRIDGE_B2_"),
 "contest":("CEFR1000-B2-0632","noun","B2_CHALLENGED_"),
 "hardly":("CEFR1000-B2-0633","adverb","B2_CHALLENGED_"),
 "motor":("CEFR1000-B2-0635","noun","B2_CAMBRIDGE_B2_"),
}
CAM = "https://dictionary.cambridge.org"
OXFORD_PDF = "https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/The_Oxford_3000_by_CEFR_level.pdf"
EXPECTED_OBSERVATIONS = {
 "broad": {
  ("Cambridge University Press",CAM+"/dictionary/learner-english/broad","B1","EXACT_SENSE_CEFR_SELECTED_WIDE_RANGE","NOT_CONFIRMED"),
  ("Oxford University Press",OXFORD_PDF,"B2","HEADWORD_POS_ONLY","CONFIRMED")},
 "heavily": {
  ("Cambridge University Press",CAM+"/us/dictionary/english/heavily","B1","EXACT_SENSE_CEFR_SELECTED_DEGREE_AND_FORCE","NOT_CONFIRMED"),
  ("Oxford University Press",OXFORD_PDF,"B1","HEADWORD_POS_ONLY","CONFIRMED")},
 "hide": {
  ("Cambridge University Press",CAM+"/dictionary/learner-english/hide","B1","EXACT_SENSE_CEFR_SELECTED_OBJECT_CONCEALMENT","NOT_CONFIRMED"),
  ("Oxford University Press",OXFORD_PDF,"A2","HEADWORD_POS_ONLY","CONFIRMED")},
 "print": {
  ("Cambridge University Press",CAM+"/dictionary/english/print?topic=photography","C2","EXACT_SENSE_CEFR_SELECTED_TEXT_NOUN","NOT_CONFIRMED"),
  ("Oxford University Press",OXFORD_PDF,"B2","HEADWORD_POS_ONLY","CONFIRMED")},
 "reporting": {
  ("Cambridge University Press",CAM+"/dictionary/english/reporting",None,"NO_CEFR_LABEL_CAPTURED_DIRECT_PAGE_BLOCKED","NOT_CONFIRMED"),
  ("Oxford University Press",OXFORD_PDF,None,"NOT_LISTED_IN_OXFORD_3000_PDF","CONFIRMED")},
 "closely": {
  ("Cambridge University Press",CAM+"/uk/dictionary/english/closely","B2","EXACT_SENSE_CEFR_SEPARATE_RELATIONSHIP_SENSE","NOT_CONFIRMED"),
  ("Cambridge University Press",CAM+"/uk/dictionary/english/closely","C1","EXACT_SENSE_CEFR_SELECTED_CAREFULLY_SENSE","NOT_CONFIRMED"),
  ("Oxford University Press",OXFORD_PDF,"B2","HEADWORD_POS_ONLY","CONFIRMED")},
 "constantly": {
  ("Cambridge University Press",CAM+"/dictionary/english/constantly","B2","EXACT_SENSE_CEFR_ALL_TIME_OR_OFTEN","NOT_CONFIRMED"),
  ("Oxford University Press",OXFORD_PDF,"B2","HEADWORD_POS_ONLY","CONFIRMED")},
 "contest": {
  ("Cambridge University Press",CAM+"/dictionary/english/contest","B1","EXACT_SENSE_CEFR_COMPETITION_NOUN","NOT_CONFIRMED"),
  ("Oxford University Press",OXFORD_PDF,"B2","HEADWORD_POS_ONLY","CONFIRMED")},
 "hardly": {
  ("Cambridge University Press",CAM+"/dictionary/english/hardly","B1","EXACT_SENSE_CEFR_SELECTED_ONLY_JUST_SENSE","NOT_CONFIRMED"),
  ("Oxford University Press",OXFORD_PDF,"B1","HEADWORD_POS_ONLY","CONFIRMED")},
 "motor": {
  ("Cambridge University Press",CAM+"/dictionary/english/motor","B2","EXACT_SENSE_CEFR_SELECTED_DEVICE_NOUN","NOT_CONFIRMED"),
  ("Oxford University Press",OXFORD_PDF,"B2","HEADWORD_POS_ONLY","CONFIRMED")}
}

def read(path):
 value=json.loads(path.read_text(encoding="utf-8"))
 if not isinstance(value,dict): raise ValueError(f"{path.name} must be a JSON object")
 return value

def blob_sha(path):
 raw=path.read_bytes()
 return hashlib.sha1(b"blob "+str(len(raw)).encode("ascii")+b"\0"+raw).hexdigest()

def validate_data(shortlist,tasks,packet):
 errors=[]
 if packet.get("scope")!="CEFR-1000 ONLY": errors.append("packet scope mismatch")
 if packet.get("status")!="AUTHOR_SIDE_RESEARCH_LEADS_ONLY_NOT_INDEPENDENT_VERIFICATION": errors.append("packet must remain author-side only")
 if packet.get("created_on")!=DATE or packet.get("provenance",{}).get("observed_on")!=DATE: errors.append("packet observation date mismatch")
 frozen=packet.get("frozen_inputs",{})
 if frozen.get("shortlist_blob_sha")!=SHORTLIST_SHA or frozen.get("review_tasks_blob_sha")!=TASKS_SHA: errors.append("frozen input SHA mismatch")
 if shortlist.get("scope_target")!={x:200 for x in ("A1","A2","B1","B2","C1")} or len(shortlist.get("entries",[]))!=1000: errors.append("frozen shortlist scope changed")
 if len(tasks.get("tasks",[]))!=1000 or tasks.get("source_shortlist_blob_sha")!=SHORTLIST_SHA: errors.append("review task manifest scope/provenance changed")
 records=packet.get("records",[])
 if not isinstance(records,list) or len(records)!=10: return errors+["packet must contain exactly ten records"]
 by_word={r.get("headword"):r for r in records if isinstance(r,dict)}
 if set(by_word)!=set(EXPECTED) or len(by_word)!=len(records): errors.append("packet headword set/uniqueness mismatch")
 entries=[e for e in shortlist.get("entries",[]) if isinstance(e,dict)]
 task_by_id={t.get("task_id"):t for t in tasks.get("tasks",[]) if isinstance(t,dict)}
 for word,(task_id,pos,prefix) in EXPECTED.items():
  r=by_word.get(word)
  if not r: continue
  if (r.get("task_id"),r.get("level"),r.get("part_of_speech"))!=(task_id,"B2",pos): errors.append(f"{word}: task/level/POS pin mismatch")
  matches=[e for e in entries if e.get("word")==word and e.get("level")=="B2" and e.get("part_of_speech")==pos]
  if len(matches)!=1: errors.append(f"{word}: expected exactly one B2 shortlist entry"); continue
  e=matches[0]
  snapshot={"english_definition":e.get("english_definition"),"burmese_meaning":e.get("burmese_meaning"),"example_sentence":e.get("example_sentence")}
  if r.get("shortlist_snapshot")!=snapshot: errors.append(f"{word}: frozen bilingual/example snapshot mismatch")
  if e.get("editorial_hold") is not True: errors.append(f"{word}: editorial hold removed")
  for flag in ("reviewed_english","reviewed_burmese","reviewed_example","reviewed_level","reviewed_pronunciation","release_approved"):
   if e.get(flag) is not False: errors.append(f"{word}: {flag} must remain false")
  if e.get("status")!="PROVISIONAL_SHORTLIST_INDEPENDENT_REVIEW_PENDING": errors.append(f"{word}: shortlist status changed")
  t=task_by_id.get(task_id)
  if not t or (t.get("headword"),t.get("level"),t.get("part_of_speech"))!=(word,"B2",pos): errors.append(f"{word}: review-task linkage mismatch"); continue
  if t.get("review_status")!="PENDING_INDEPENDENT_REVIEW" or t.get("approval") is not False: errors.append(f"{word}: task not pending/unapproved")
  if any(t.get(k) is not None for k in ("reviewer_assigned","reviewer_identity","reviewer_signed_at")): errors.append(f"{word}: reviewer identity/signature must remain unset")
  for f in REVIEW_FIELDS:
   if t.get(f)!="PENDING": errors.append(f"{word}: {f} must remain PENDING")
  observations=r.get("source_observations",[])
  observed={(o.get("publisher"),o.get("source_url"),o.get("cefr_label"),o.get("label_scope"),o.get("direct_page_access")) for o in observations if isinstance(o,dict)}
  if observed!=EXPECTED_OBSERVATIONS[word]: errors.append(f"{word}: pinned publisher observation set mismatch")
  urls={o.get("source_url") for o in observations if isinstance(o,dict)}
  if r.get("source_urls")!=sorted(urls): errors.append(f"{word}: source URL index mismatch")
  for o in observations:
   if not isinstance(o,dict): errors.append(f"{word}: malformed source observation"); continue
   p=urlparse(str(o.get("source_url","")))
   if p.scheme!="https" or p.hostname not in ALLOWED_HOSTS: errors.append(f"{word}: non-official publisher URL")
   if o.get("observed_on")!=DATE: errors.append(f"{word}: source observation date mismatch")
   if o.get("direct_page_access") not in ("NOT_CONFIRMED","CONFIRMED"): errors.append(f"{word}: invalid direct access state")
   if o.get("direct_page_access")=="CONFIRMED" and o.get("publisher")!="Oxford University Press": errors.append(f"{word}: Cambridge direct page access cannot be claimed")
   if o.get("label_scope")=="HEADWORD_POS_ONLY" and o.get("sense_description","").lower().find("exact-sense certification")>=0: errors.append(f"{word}: Oxford headword marker misrepresented")
  if r.get("status")!="AUTHOR_SIDE_OBSERVATION_NOT_REVIEWED" or r.get("independent_review_status")!="NOT_REVIEWED": errors.append(f"{word}: author-side pending state changed")
  if r.get("independent_reviewer") is not None or r.get("independent_signoff") is not False or r.get("release_approval") is not False: errors.append(f"{word}: fabricated reviewer/signoff/approval")
  if not str(r.get("candidate_level_assessment","")).startswith(prefix): errors.append(f"{word}: candidate assessment class mismatch")
 wordnet=packet.get("legacy_wordnet_context",{})
 if wordnet.get("status")!="NOT_MAPPED_REFERENCE_ONLY" or wordnet.get("headword_synset_mapping_performed") is not False or wordnet.get("synset_ids")!=[]: errors.append("WordNet mapping must remain unclaimed")
 if packet.get("named_entity_screening",{}).get("status")!="NOT_PERFORMED_INDEPENDENT_REVIEW_REQUIRED": errors.append("named-entity screening cannot be claimed complete")
 for key in ("cross_level_conflict_screening","unsubstantiated_cefr_risk_screening"):
  if packet.get(key,{}).get("status")!="PENDING_INDEPENDENT_REVIEW": errors.append(f"{key} must remain pending")
 boundary=packet.get("global_review_boundary",{})
 if boundary.get("independent_reviewer") is not None or boundary.get("independent_signoff") is not False or boundary.get("all_records_not_reviewed") is not True or boundary.get("all_release_approvals_false") is not True or boundary.get("editorial_hold_must_remain") is not True: errors.append("global review boundary must remain fail-closed")
 counts=packet.get("counts",{})
 if counts.get("records")!=10 or counts.get("cambridge_exact_sense_b2_alignments")!=2 or counts.get("lower_level_or_selected_sense_conflict_challenges")!=7 or counts.get("cross_publisher_cefr_disagreements")!=5 or counts.get("unsubstantiated_cefr_risks")!=1 or counts.get("independent_approvals")!=0: errors.append("packet summary counts mismatch")
 return errors

def main():
 shortlist=read(SHORTLIST_PATH); tasks=read(TASKS_PATH); packet=read(PACKET_PATH)
 errors=[]
 if blob_sha(SHORTLIST_PATH)!=SHORTLIST_SHA: errors.append("shortlist Git blob SHA mismatch")
 if blob_sha(TASKS_PATH)!=CURRENT_TASKS_SHA: errors.append("review-task Git blob SHA mismatch")
 errors.extend(validate_data(shortlist,tasks,packet))
 if errors:
  for error in errors: print("FAIL:",error)
  return 1
 print("PASS: B2 third-tranche source provenance, 10 frozen task/sense links, Cambridge/Oxford scope distinctions, bilingual/example notes and no-approval boundary.")
 return 0

if __name__=="__main__":
 raise SystemExit(main())
