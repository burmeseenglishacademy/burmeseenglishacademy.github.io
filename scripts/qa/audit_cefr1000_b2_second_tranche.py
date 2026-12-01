#!/usr/bin/env python3
"""Fail-closed integrity audit for B2 CEFR-1000 second-tranche author-side leads."""
from __future__ import annotations
import hashlib, json
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[2]
SHORTLIST_PATH = ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH = ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-01-B2-SECOND-TRANCHE-EXACT-SENSE-TRIAGE.json"
SHORTLIST_SHA = "475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA = "ef4ae8b6008b84c5565e2c5c16565a330f7c65a4"
DATE = "2026-12-01"
ALLOWED_HOSTS = {"dictionary.cambridge.org", "www.oxfordlearnersdictionaries.com"}
REVIEW_FIELDS = ("english_definition_review","myanmar_meaning_review","original_example_review",
 "exact_sense_cefr_review","pronunciation_review","named_entity_review",
 "legacy_wordnet_provenance_review","cross_level_conflict_review","unsubstantiated_cefr_risk_review")
EXPECTED = {
 "client":("CEFR1000-B2-0613","noun"),
 "incident":("CEFR1000-B2-0616","noun"),
 "expansion":("CEFR1000-B2-0614","noun"),
 "significantly":("CEFR1000-B2-0620","adverb"),
 "widely":("CEFR1000-B2-0621","adverb"),
 "sight":("CEFR1000-B2-0619","noun"),
 "manage":("CEFR1000-B2-0617","verb"),
 "quit":("CEFR1000-B2-0618","verb"),
 "attractive":("CEFR1000-B2-0624","adjective"),
 "height":("CEFR1000-B2-0634","noun"),
}
EXPECTED_OBSERVATIONS = {
 "client":{("Cambridge University Press","https://dictionary.cambridge.org/dictionary/learner-english/client","B2","EXACT_SENSE_CEFR","NOT_CONFIRMED")},
 "incident":{("Cambridge University Press","https://dictionary.cambridge.org/dictionary/learner-english/incident","B2","EXACT_SENSE_CEFR","NOT_CONFIRMED")},
 "expansion":{
  ("Cambridge University Press","https://dictionary.cambridge.org/dictionary/learner-english/expansion","B2","EXACT_SENSE_CEFR","NOT_CONFIRMED"),
  ("Oxford University Press","https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/The_Oxford_5000_by_CEFR_level.pdf","B2","HEADWORD_POS_ONLY","CONFIRMED")},
 "significantly":{
  ("Cambridge University Press","https://dictionary.cambridge.org/dictionary/english/significantly","B2","EXACT_SENSE_CEFR","NOT_CONFIRMED"),
  ("Oxford University Press","https://www.oxfordlearnersdictionaries.com/wordlists/oxford3000-5000?dataset=english&level=b2&list=ox3000","B2","HEADWORD_POS_ONLY","NOT_CONFIRMED")},
 "widely":{("Cambridge University Press","https://dictionary.cambridge.org/dictionary/learner-english/widely","B2","EXACT_SENSE_CEFR","NOT_CONFIRMED")},
 "sight":{
  ("Cambridge University Press","https://dictionary.cambridge.org/dictionary/learner-english/sight","B1","EXACT_SENSE_CEFR","NOT_CONFIRMED"),
  ("Oxford University Press","https://www.oxfordlearnersdictionaries.com/wordlists/oxford3000-5000?dataset=english&level=b1&list=ox3000","B1","HEADWORD_POS_ONLY","NOT_CONFIRMED")},
 "manage":{("Cambridge University Press","https://dictionary.cambridge.org/dictionary/english/manage","B1","EXACT_SENSE_CEFR","NOT_CONFIRMED")},
 "quit":{
  ("Cambridge University Press","https://dictionary.cambridge.org/dictionary/learner-english/quit","B1","EXACT_SENSE_CEFR","NOT_CONFIRMED"),
  ("Oxford University Press","https://www.oxfordlearnersdictionaries.com/wordlists/oxford3000-5000?dataset=english&level=b1&list=ox3000","B1","HEADWORD_POS_ONLY","NOT_CONFIRMED")},
 "attractive":{
  ("Cambridge University Press","https://dictionary.cambridge.org/dictionary/learner-english/attractive","A2","EXACT_SENSE_CEFR_SELECTED_VISUAL_SENSE","NOT_CONFIRMED"),
  ("Cambridge University Press","https://dictionary.cambridge.org/dictionary/learner-english/attractive","B2","SEPARATE_SENSE_CEFR_NOT_SELECTED_EXAMPLE","NOT_CONFIRMED"),
  ("Oxford University Press","https://www.oxfordlearnersdictionaries.com/definition/english/attractive","A2","TOPIC_CEFR_TAG_ON_APPEARANCE_SENSE","NOT_CONFIRMED")},
 "height":{("Oxford University Press","https://www.oxfordlearnersdictionaries.com/definition/english/height","A2","TOPIC_CEFR_TAG_ON_MEASUREMENT_SENSE","NOT_CONFIRMED")}
}
LOWER_LEVEL = {"sight","manage","quit","attractive","height"}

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
 if packet.get("created_on")!=DATE or packet.get("provenance",{}).get("observed_on")!=DATE: errors.append("packet date mismatch")
 frozen=packet.get("frozen_inputs",{})
 if frozen.get("shortlist_blob_sha")!=SHORTLIST_SHA or frozen.get("review_tasks_blob_sha")!=TASKS_SHA: errors.append("frozen input blob SHA mismatch")
 if shortlist.get("scope_target")!={x:200 for x in ("A1","A2","B1","B2","C1")} or len(shortlist.get("entries",[]))!=1000: errors.append("frozen 1,000 shortlist scope changed")
 if len(tasks.get("tasks",[]))!=1000 or tasks.get("source_shortlist_blob_sha")!=SHORTLIST_SHA: errors.append("review task manifest scope/provenance changed")
 records=packet.get("records",[])
 if not isinstance(records,list) or len(records)!=10: return errors+["packet must contain exactly ten records"]
 by_word={r.get("headword"):r for r in records if isinstance(r,dict)}
 if set(by_word)!=set(EXPECTED) or len(by_word)!=len(records): errors.append("packet headword set/uniqueness mismatch")
 entries=[e for e in shortlist.get("entries",[]) if isinstance(e,dict)]
 task_by_id={t.get("task_id"):t for t in tasks.get("tasks",[]) if isinstance(t,dict)}
 for word,(task_id,pos) in EXPECTED.items():
  r=by_word.get(word)
  if not r: continue
  if (r.get("task_id"),r.get("part_of_speech"))!=(task_id,pos): errors.append(f"{word}: task/POS pin mismatch")
  matches=[e for e in entries if e.get("word")==word and e.get("level")=="B2" and e.get("part_of_speech")==pos]
  if len(matches)!=1: errors.append(f"{word}: expected one B2 shortlist entry"); continue
  e=matches[0]
  expected_snapshot={"english_definition":e.get("english_definition"),"burmese_meaning":e.get("burmese_meaning"),"example_sentence":e.get("example_sentence")}
  if r.get("shortlist_snapshot")!=expected_snapshot: errors.append(f"{word}: shortlist snapshot mismatch")
  if e.get("editorial_hold") is not True: errors.append(f"{word}: editorial hold removed")
  for flag in ("reviewed_english","reviewed_burmese","reviewed_example","reviewed_level","reviewed_pronunciation","release_approved"):
   if e.get(flag) is not False: errors.append(f"{word}: {flag} must remain false")
  t=task_by_id.get(task_id)
  if not t or t.get("headword")!=word or t.get("level")!="B2" or t.get("part_of_speech")!=pos: errors.append(f"{word}: review task linkage mismatch"); continue
  if t.get("review_status")!="PENDING_INDEPENDENT_REVIEW" or t.get("approval") is not False: errors.append(f"{word}: task is not pending/unapproved")
  if any(t.get(k) is not None for k in ("reviewer_assigned","reviewer_identity","reviewer_signed_at")): errors.append(f"{word}: reviewer/signature must remain unset")
  for f in REVIEW_FIELDS:
   if t.get(f)!="PENDING": errors.append(f"{word}: {f} must remain PENDING")
  if t.get("source_observed_on")!=DATE: errors.append(f"{word}: author-side source date mismatch")
  observations=r.get("source_observations",[])
  observed={(o.get("publisher"),o.get("source_url"),o.get("cefr_label"),o.get("label_scope"),o.get("direct_page_access")) for o in observations if isinstance(o,dict)}
  if observed!=EXPECTED_OBSERVATIONS[word]: errors.append(f"{word}: pinned publisher observation set mismatch")
  urls={o.get("source_url") for o in observations if isinstance(o,dict)}
  if not urls.issubset(set(t.get("source_evidence_urls",[]))): errors.append(f"{word}: packet source URL missing from task lead list")
  for o in observations:
   if not isinstance(o,dict): errors.append(f"{word}: malformed source observation"); continue
   p=urlparse(str(o.get("source_url","")))
   if p.scheme!="https" or p.hostname not in ALLOWED_HOSTS: errors.append(f"{word}: non-official publisher URL")
   if o.get("direct_page_access") not in ("NOT_CONFIRMED","CONFIRMED"): errors.append(f"{word}: invalid direct-access provenance")
   if o.get("direct_page_access")=="CONFIRMED" and o.get("publisher")!="Oxford University Press": errors.append(f"{word}: Cambridge direct access cannot be claimed")
   if o.get("label_scope")=="HEADWORD_POS_ONLY" and o.get("sense_alignment")=="MATCHES_SHORTLIST_SENSE": errors.append(f"{word}: headword/POS tag must not be described as exact-sense proof")
  if r.get("status")!="AUTHOR_SIDE_OBSERVATION_NOT_REVIEWED" or r.get("independent_review_status")!="NOT_REVIEWED": errors.append(f"{word}: author-side pending status changed")
  if r.get("independent_reviewer") is not None or r.get("independent_signoff") is not False or r.get("release_approval") is not False: errors.append(f"{word}: fabricated reviewer/signoff/approval")
  expected_candidate=("B2_CHALLENGED_" if word in LOWER_LEVEL else "B2_")
  if not str(r.get("candidate_level_assessment","")).startswith(expected_candidate): errors.append(f"{word}: challenge/alignment assessment mismatch")
 wordnet=packet.get("legacy_wordnet_context",{})
 if wordnet.get("status")!="NOT_MAPPED_REFERENCE_ONLY" or wordnet.get("headword_synset_mapping_performed") is not False or wordnet.get("synset_ids")!=[]: errors.append("WordNet mapping must remain unclaimed")
 named=packet.get("named_entity_screening",{})
 if named.get("status")!="NOT_PERFORMED_INDEPENDENT_REVIEW_REQUIRED": errors.append("named-entity screening cannot be claimed complete")
 for key in ("cross_level_conflict_screening","unsubstantiated_cefr_risk_screening"):
  if packet.get(key,{}).get("status")!="PENDING_INDEPENDENT_REVIEW": errors.append(f"{key} must remain pending")
 boundary=packet.get("global_review_boundary",{})
 if boundary.get("independent_reviewer") is not None or boundary.get("independent_signoff") is not False or boundary.get("all_records_not_reviewed") is not True or boundary.get("all_release_approvals_false") is not True or boundary.get("editorial_hold_must_remain") is not True: errors.append("global review boundary must remain fail-closed")
 counts=packet.get("counts",{})
 if counts.get("records")!=10 or counts.get("cambridge_exact_sense_b2_alignments")!=5 or counts.get("lower_level_or_sense_conflict_challenges")!=5 or counts.get("independent_approvals")!=0: errors.append("packet summary counts mismatch")
 return errors

def main():
 shortlist=read(SHORTLIST_PATH); tasks=read(TASKS_PATH); packet=read(PACKET_PATH)
 errors=[]
 if blob_sha(SHORTLIST_PATH)!=SHORTLIST_SHA: errors.append("shortlist Git blob SHA mismatch")
 # Shared review-task inventory is append-only; target task rows are checked field-by-field.
 errors.extend(validate_data(shortlist,tasks,packet))
 if errors:
  for e in errors: print("FAIL:",e)
  return 1
 print("PASS: B2 second-tranche publisher provenance, exact task links, 10 snapshots, 5 B2 alignment leads, 5 lower-level/sense challenges; all human-review and approval states remain pending.")
 return 0

if __name__=="__main__":
 raise SystemExit(main())
