#!/usr/bin/env python3
"""Read-only author-side source audit for C1 dignity and harassment."""
from __future__ import annotations
import hashlib, json, unicodedata
from pathlib import Path
from urllib.parse import urlparse

ROOT=Path(__file__).resolve().parents[1]
PACKET="draft/CEFR-1000-EVIDENCE-2026-12-01-C1-DIGNITY-HARASSMENT-CEFR-TRIAGE.json"
NOTE="draft/CEFR-1000-EVIDENCE-2026-12-01-C1-DIGNITY-HARASSMENT-CEFR-TRIAGE.md"
SHORTLIST="draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS="draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
OBSERVED="2026-12-01"
SHORTLIST_SHA="475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA="d9b5dc04b3632ee263a6332b53f9c0d7b5990726"
LEVELS=("A1","A2","B1","B2","C1")
REVIEW_FLAGS=("reviewed_english","reviewed_burmese","reviewed_example","reviewed_level","reviewed_pronunciation","release_approved")
TASK_FIELDS=("english_definition_review","myanmar_meaning_review","original_example_review","exact_sense_cefr_review","pronunciation_review")
EXPECTED={
 "CEFR1000-C1-0889":{"word":"dignity","pos":"noun","disposition":"C1_CHALLENGED_BY_CAMBRIDGE_C2_ENTRY_LEVEL_NOUN_LABEL; NO_OXFORD_CEFR_LABEL_OBSERVED","sources":{
  "https://dictionary.cambridge.org/dictionary/english/dignity":("noun","C2","ENTRY_LEVEL_CEFR_LABEL_NOT_SENSE_LOCAL"),
  "https://dictionary.cambridge.org/dictionary/learner-english/dignity":("noun",None,"NO_EXPLICIT_CEFR_LABEL_OBSERVED"),
  "https://www.oxfordlearnersdictionaries.com/definition/english/dignity":("noun",None,"NO_EXPLICIT_CEFR_LABEL_OBSERVED")}},
 "CEFR1000-C1-0896":{"word":"harassment","pos":"noun","disposition":"CAMBRIDGE_C1_VS_OXFORD_3000_B2_ENTRY_TAG_CONFLICT; NEITHER_TAG_IS_SENSE_LOCAL","sources":{
  "https://dictionary.cambridge.org/us/dictionary/english/harassment":("noun","C1","ENTRY_LEVEL_CEFR_LABEL_NOT_SENSE_LOCAL"),
  "https://dictionary.cambridge.org/dictionary/learner-english/harassment":("noun",None,"NO_EXPLICIT_CEFR_LABEL_OBSERVED"),
  "https://www.oxfordlearnersdictionaries.com/us/definition/english/harassment":("noun","B2","OXFORD_3000_HEADWORD_TAG_NOT_SENSE_LOCAL")}}
}
def blob_sha(path:Path)->str:
 raw=path.read_bytes()
 return hashlib.sha1(b"blob "+str(len(raw)).encode("ascii")+b"\0"+raw).hexdigest()
def load(root:Path,path:str):
 return json.loads((root/path).read_text(encoding="utf-8"))
def allowed_url(url):
 if not isinstance(url,str) or any(c.isspace() for c in url): return False
 try:
  p=urlparse(url)
  return p.scheme=="https" and p.hostname in ("dictionary.cambridge.org","www.oxfordlearnersdictionaries.com") and not p.username and not p.password
 except ValueError: return False
def audit(root:Path=ROOT)->list[str]:
 root=Path(root); errors=[]
 try:
  packet=load(root,PACKET); shortlist=load(root,SHORTLIST); task_data=load(root,TASKS); note=(root/NOTE).read_text(encoding="utf-8")
 except (OSError,UnicodeError,ValueError,TypeError) as exc:
  return [f"cannot load packet or frozen inputs: {exc}"]
 meta={"schema_version":1,"project":"Burmese English Academy CEFR 1000","scope":"USER-APPROVED CEFR-1000 ONLY",
  "branch":"cefr-5000-bilingual-qa-staging","status":"AUTHOR_SIDE_PUBLISHER_RESEARCH_ONLY_NOT_INDEPENDENT_SIGNOFF",
  "author_side_only":True,"independent_review":False,"approval":False,"observed_on":OBSERVED,
  "shortlist_path":SHORTLIST,"shortlist_blob_sha":SHORTLIST_SHA,"review_tasks_path":TASKS,"review_tasks_blob_sha":TASKS_SHA,
  "review_task_linkage":"DATED_AUTHOR_SIDE_SOURCE_URLS_AND_OBSERVATION_DATES_RECORDED_IN_TASK_ROWS; ALL_REVIEW_DIMENSIONS_PENDING",
  "release_effect":"NO_SHORTLIST_CHANGE_NO_REVIEW_STATUS_CHANGE_NO_APPROVAL_NO_DEPLOYMENT"}
 for k,v in meta.items():
  if packet.get(k)!=v: errors.append(f"packet metadata/provenance mismatch: {k}")
 if blob_sha(root/SHORTLIST)!=SHORTLIST_SHA: errors.append("frozen shortlist blob SHA mismatch")
 # Review tasks are an append-only queue; meta above preserves the historical SHA.
 # Referenced task identities and pending states are checked individually below.
 if task_data.get("source_shortlist_blob_sha")!=SHORTLIST_SHA: errors.append("review-task inventory is not bound to frozen shortlist")
 rows=shortlist.get("entries"); tasks=task_data.get("tasks")
 if not isinstance(rows,list) or len(rows)!=1000: return errors+["frozen shortlist must contain exactly 1000 entries"]
 if not isinstance(tasks,list) or len(tasks)!=1000: return errors+["review-task inventory must contain exactly 1000 tasks"]
 for level in LEVELS:
  if sum(1 for x in rows if isinstance(x,dict) and x.get("level")==level)!=200: errors.append(f"{level}: frozen shortlist count is not 200")
  if sum(1 for x in tasks if isinstance(x,dict) and x.get("level")==level)!=200: errors.append(f"{level}: review-task count is not 200")
 norm=[unicodedata.normalize("NFKC",x["word"]).casefold().strip() for x in rows if isinstance(x,dict) and isinstance(x.get("word"),str)]
 if len(norm)!=1000 or len(set(norm))!=1000: errors.append("frozen shortlist is not 1000 unique normalized headwords")
 summary={"entries":2,"publisher_source_records":6,"observed_cefr_label_records":3,"entry_level_cefr_label_records":3,
  "sense_local_cefr_label_records":0,"cross_publisher_label_conflicts":1,"c1_placement_challenges":2,
  "direct_publisher_page_inspections":0,"independent_approvals":0}
 if packet.get("summary")!=summary: errors.append("research summary or zero-approval count mismatch")
 if "HTTP 403" not in str(packet.get("access_limit","")): errors.append("publisher direct-page access limitation must remain explicit")
 by_task={x.get("task_id"):x for x in tasks if isinstance(x,dict)}
 by_word={(x.get("level"),x.get("word")):x for x in rows if isinstance(x,dict)}
 packet_rows=packet.get("entries")
 if not isinstance(packet_rows,list) or len(packet_rows)!=2: return errors+["exactly two C1 research entries are required"]
 seen=set(); source_count=0
 for row in packet_rows:
  if not isinstance(row,dict): errors.append("packet entry is not an object"); continue
  tid=row.get("task_id")
  if tid in seen: errors.append(f"duplicate task ID: {tid}"); continue
  seen.add(tid); spec=EXPECTED.get(tid)
  if spec is None: errors.append(f"unexpected task ID: {tid}"); continue
  word,pos=spec["word"],spec["pos"]
  if (row.get("headword"),row.get("level"),row.get("part_of_speech"),row.get("cefr_disposition"))!=(word,"C1",pos,spec["disposition"]):
   errors.append(f"{tid}: headword/POS/level/disposition mismatch")
  frozen=by_word.get(("C1",word)); task=by_task.get(tid)
  if not isinstance(frozen,dict) or not isinstance(task,dict): errors.append(f"{tid}: frozen shortlist or task missing"); continue
  snap={"english_definition":frozen.get("english_definition"),"burmese_meaning":frozen.get("burmese_meaning"),"example_sentence":frozen.get("example_sentence")}
  if row.get("shortlist_snapshot")!=snap: errors.append(f"{tid}: frozen bilingual/example snapshot mismatch")
  for field in ("source_path","source_index","source_blob_sha"):
   if row.get(field)!=frozen.get(field) or task.get(field)!=frozen.get(field): errors.append(f"{tid}: {field} differs from frozen shortlist")
  if task.get("headword")!=word or task.get("level")!="C1" or task.get("part_of_speech")!=pos: errors.append(f"{tid}: canonical task identity mismatch")
  if frozen.get("editorial_hold") is not True or any(frozen.get(f) is not False for f in REVIEW_FLAGS): errors.append(f"{tid}: shortlist hold/review flags changed")
  if frozen.get("status")!="PROVISIONAL_SHORTLIST_INDEPENDENT_REVIEW_PENDING": errors.append(f"{tid}: shortlist is no longer provisional")
  if task.get("review_status")!="PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False: errors.append(f"{tid}: task is not pending/unapproved")
  if any(task.get(f)!="PENDING" for f in TASK_FIELDS): errors.append(f"{tid}: a review dimension was changed")
  if task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None: errors.append(f"{tid}: reviewer identity/signature must remain unset")
  expected_task_urls=set(spec["sources"])
  if set(task.get("source_evidence_urls",[]))!=expected_task_urls or task.get("source_observed_on")!=OBSERVED:
   errors.append(f"{tid}: task JSON source URLs/date do not match packet evidence")
  sources=row.get("source_evidence"); expected=spec["sources"]
  if not isinstance(sources,list) or len(sources)!=len(expected): errors.append(f"{tid}: publisher source count mismatch"); continue
  urls=set()
  for src in sources:
   if not isinstance(src,dict): errors.append(f"{tid}: malformed source record"); continue
   url=src.get("url")
   if url in urls: errors.append(f"{tid}: duplicate source URL"); continue
   urls.add(url); target=expected.get(url)
   if target is None: errors.append(f"{tid}: unexpected publisher URL"); continue
   if (src.get("exact_part_of_speech"),src.get("cefr_label"),src.get("cefr_scope"))!=target: errors.append(f"{tid}: exact POS/CEFR/sense-scope mismatch for {url}")
   if src.get("exact_headword")!=word or src.get("surface_form")!=word: errors.append(f"{tid}: publisher source headword mismatch")
   if not allowed_url(url): errors.append(f"{tid}: publisher URL is not HTTPS/allowlisted")
   if src.get("observed_on")!=OBSERVED or src.get("retrieval_method")!="WEB_SEARCH_RESULT_EXTRACT": errors.append(f"{tid}: source date/retrieval provenance mismatch")
   if src.get("direct_page_opened") is not False or src.get("direct_open_status")!="HTTP_403_FORBIDDEN": errors.append(f"{tid}: search extract must not claim direct-page inspection")
   if src.get("publisher_source") is not True or not str(src.get("source_role","")).startswith("PUBLISHER_"): errors.append(f"{tid}: publisher source role is misclassified")
   for field in ("source_search_result_ref","direct_open_result_ref"):
    if not isinstance(src.get(field),str) or not src[field].startswith("turn"): errors.append(f"{tid}: {field} missing")
   if url not in note: errors.append(f"{tid}: source URL missing from note")
  if urls!=set(expected): errors.append(f"{tid}: source URL set incomplete")
  for field in ("english_example_triage","myanmar_editorial_triage_unapproved","reviewer_task"):
   if not isinstance(row.get(field),str) or not row[field].strip(): errors.append(f"{tid}: missing {field}")
  if "independent human reviewer" not in row.get("reviewer_task","").lower(): errors.append(f"{tid}: independent reviewer requirement missing")
  prov=row.get("wordnet_and_named_entity_provenance")
  if (not isinstance(prov,dict) or prov.get("wordnet_version") is not None or prov.get("wordnet_synset_id") is not None
      or prov.get("wordnet_derived_cefr") is not False or prov.get("historical_wordnet_audit")!="NOT_PERFORMED"
      or not str(prov.get("named_entity_sense_review","")).strip()):
   errors.append(f"{tid}: WordNet/named-entity risk boundary changed")
  if row.get("editorial_hold") is not True or row.get("independent_review_pending") is not True or row.get("independent_approval") is not False:
   errors.append(f"{tid}: author-side row must remain held and unapproved")
  if tid not in note: errors.append(f"{tid}: task ID missing from note")
  source_count+=len(sources)
 if seen!=set(EXPECTED): errors.append("packet task set does not match expected C1 tasks")
 if source_count!=6: errors.append("exactly six publisher source records are required")
 if "not independent signoff" not in note.lower(): errors.append("note must disclaim independent signoff")
 if "STAGING ONLY" not in note: errors.append("note must retain staging-only disposition")
 return errors

if __name__=="__main__":
 errors=audit()
 if errors:
  for e in errors: print("C1 dignity/harassment source audit FAILED:",e)
  raise SystemExit(1)
 print("PASS: two C1 exact-sense research rows and six dated publisher source records are source-bound.")
 print("PASS: C1/C2 and Cambridge/Oxford 3000 B2 disagreements remain entry-level, not false sense-local labels.")
 print("PASS: English/Myanmar/example triage is author-side only; WordNet and named-entity limitations remain explicit.")
 print("RESEARCH ONLY: 0 independent approvals; no direct publisher inspection, audio, iPhone or release signoff.")
