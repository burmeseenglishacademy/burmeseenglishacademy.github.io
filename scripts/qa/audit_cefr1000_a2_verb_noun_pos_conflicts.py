#!/usr/bin/env python3
"""Fail-closed author-side audit for the 2026-12-02 A2 POS/sense tranche."""
from __future__ import annotations
import hashlib,json
from pathlib import Path
from urllib.parse import urlparse
ROOT=Path(__file__).resolve().parents[2]; DRAFT=ROOT/"draft"
SHORTLIST_PATH=DRAFT/"CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH=DRAFT/"CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
PACKET_PATH=DRAFT/"CEFR-1000-EVIDENCE-2026-12-02-A2-VERB-NOUN-POS-AND-EXACT-SENSE-CONFLICTS.json"
SHORTLIST_SHA="475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA="2a4a098a23910ebdf56d1507fe69e5d822848477"  # packet-era snapshot
CURRENT_TASKS_SHA="65eba56ded2367065c69c0aaf7e7a07a5eff2d72"
PACKET_SHA="8e351742859cd710c41549d5c1956f3eaa469768"; DATE="2026-12-02"; LEVELS=("A1","A2","B1","B2","C1")
EXPECTED={
"believe":("CEFR1000-A2-0221","verb",{"A2","B1"},{"A1"}),
"order":("CEFR1000-A2-0226","noun",{"A2","B1"},{"A1"}),
"course":("CEFR1000-A2-0244","noun",{"A1","B1"},{"A1"}),
"fact":("CEFR1000-A2-0247","noun",{"A2","B1","B2"},{"A1"}),
"mind":("CEFR1000-A2-0250","noun",{"A2","B1"},{"A2"}),
"become":("CEFR1000-A2-0251","verb",{"A2"},{"A1"}),
"cause":("CEFR1000-A2-0258","verb",{"B2"},{"A2"}),
"set":("CEFR1000-A2-0278","verb",{"A2","B1","B2"},{"A2","B1"}),
"mean":("CEFR1000-A2-0281","verb",{"A2","B1"},{"A1"}),
"matter":("CEFR1000-A2-0291","noun",{"A2","B2"},{"A2"})}
SNAP=("english_definition","burmese_meaning","example_sentence","source_path","source_index","editorial_hold","reviewed_english","reviewed_burmese","reviewed_example","reviewed_level","reviewed_pronunciation","release_approved")
REVIEW=("english_definition_review","myanmar_meaning_review","original_example_review","exact_sense_cefr_review","pronunciation_review","named_entity_review","legacy_wordnet_provenance_review","cross_level_conflict_review","unsubstantiated_cefr_risk_review")
PDF="https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/The_Oxford_3000_by_CEFR_level.pdf"
LIST="https://www.oxfordlearnersdictionaries.com/wordlists/oxford3000-5000"
def blob_sha(path):
 data=path.read_bytes()
 return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
def load(path): return json.loads(path.read_text(encoding="utf-8"))
def validate_data(shortlist,tasks_data,packet):
 errors=[]; entries=shortlist.get("entries",[]); tasks=tasks_data.get("tasks",[])
 if len(entries)!=1000: errors.append("shortlist must contain 1000 entries")
 if {l:sum(e.get("level")==l for e in entries) for l in LEVELS}!={l:200 for l in LEVELS}: errors.append("shortlist must contain 200 per level")
 if len(tasks)!=1000: errors.append("review tasks must contain 1000 tasks")
 taskmap={x.get("task_id"):x for x in tasks if isinstance(x,dict)}
 if len(taskmap)!=1000: errors.append("task IDs must be unique")
 keys=[(e.get("level"),str(e.get("word","")).casefold(),e.get("part_of_speech")) for e in entries]
 if len(keys)!=1000 or len(set(keys))!=1000: errors.append("shortlist level/headword/POS keys must be unique")
 if packet.get("project_scope")!="USER_APPROVED_1000_TOTAL_A1_C1_NOT_SUPERSEDED_5000": errors.append("wrong project scope")
 if packet.get("status")!="AUTHOR_SIDE_RESEARCH_ONLY_NOT_INDEPENDENT_REVIEW_OR_APPROVAL": errors.append("packet must remain author-side only")
 if packet.get("observed_on")!=DATE: errors.append("observation date mismatch")
 if packet.get("shortlist_blob_sha")!=SHORTLIST_SHA or packet.get("review_tasks_blob_sha")!=TASKS_SHA: errors.append("frozen source SHA mismatch")
 if "canonical shortlist and review-task files are frozen inputs" not in packet.get("review_task_linkage_note",""): errors.append("canonical input immutability missing")
 if packet.get("counts_by_level")!={l:200 for l in LEVELS}: errors.append("packet counts must be 200 per level")
 if packet.get("independently_approved_by_level")!={l:0 for l in LEVELS}: errors.append("approvals must remain zero")
 records=packet.get("records",[])
 if not isinstance(records,list) or len(records)!=10: errors.append("exactly ten records required"); records=records if isinstance(records,list) else []
 entrymap={(e.get("level"),e.get("word"),e.get("part_of_speech")):e for e in entries}; seen=set()
 for r in records:
  if not isinstance(r,dict): errors.append("malformed record"); continue
  w=r.get("headword")
  if w not in EXPECTED or w in seen: errors.append(f"unexpected/duplicate headword {w!r}"); continue
  seen.add(w); taskid,pos,camlabels,oxlabels=EXPECTED[w]
  if (r.get("task_id"),r.get("level"),r.get("part_of_speech"))!=(taskid,"A2",pos): errors.append(f"task/level/POS mismatch {w}")
  frozen=entrymap.get(("A2",w,pos)); snap=r.get("frozen_shortlist",{})
  if not frozen: errors.append(f"missing shortlist row {w}")
  else:
   for f in SNAP:
    if snap.get(f)!=frozen.get(f): errors.append(f"snapshot mismatch {w}:{f}")
   if frozen.get("editorial_hold") is not True or frozen.get("release_approved") is not False: errors.append(f"hold must remain {w}")
   for f in ("reviewed_english","reviewed_burmese","reviewed_example","reviewed_level","reviewed_pronunciation"):
    if frozen.get(f) is not False: errors.append(f"{f} must remain false {w}")
  task=taskmap.get(taskid); state=r.get("task_state",{})
  if not task or task.get("headword")!=w or task.get("level")!="A2" or task.get("part_of_speech")!=pos: errors.append(f"task linkage mismatch {w}")
  else:
   if task.get("review_status")!="PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False: errors.append(f"task pending state mismatch {w}")
   if task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None or task.get("reviewer_assigned") is not None: errors.append(f"reviewer fields must be empty {w}")
   for f in REVIEW:
    if task.get(f)!="PENDING": errors.append(f"{f} must be pending {w}")
  if state.get("review_status")!="PENDING_INDEPENDENT_REVIEW" or state.get("approval") is not False or state.get("reviewer_identity") is not None or state.get("reviewer_signed_at") is not None: errors.append(f"packet task state mismatch {w}")
  if not r.get("myanmar_editorial_note") or not r.get("proposed_myanmar_example_translation") or not r.get("example_grammar_note") or not r.get("cross_level_and_sense_risks"): errors.append(f"bilingual/grammar/risk notes missing {w}")
  camseen=set(); oxseen=set(); camfound=False; oxfound=False
  for o in r.get("source_observations",[]):
   u=urlparse(o.get("source_url",""))
   if u.scheme!="https" or o.get("observed_on")!=DATE or o.get("independent_review") is not False: errors.append(f"source/date/review boundary invalid {w}")
   if o.get("publisher")=="Cambridge University Press":
    camfound=True
    if u.hostname!="dictionary.cambridge.org" or o.get("capture_method")!="PUBLISHER_OWNED_SEARCH_RESULT_EXTRACT" or o.get("direct_page_access")!="NOT_DIRECTLY_OPENED_THIS_RUN" or not o.get("search_extract"): errors.append(f"Cambridge provenance invalid {w}")
    for x in o.get("sense_level_observations",[]): camseen.add(x.get("cefr_label"))
    if o.get("unlabelled_sense_observations") and w!="set": errors.append(f"unexpected unlabelled sense note {w}")
   elif o.get("publisher")=="Oxford University Press":
    oxfound=True
    if u.hostname!="www.oxfordlearnersdictionaries.com": errors.append(f"Oxford host invalid {w}")
    for x in o.get("sense_level_observations",[]): oxseen.add(x.get("cefr_label"))
    if w=="set":
     if o.get("source_url")!=LIST or o.get("direct_page_access")!="HTTP_403_ON_OPEN_SEARCH_EXTRACT_ONLY" or o.get("capture_method")!="PUBLISHER_OWNED_SEARCH_RESULT_EXTRACT": errors.append("set Oxford provenance invalid")
    else:
     if o.get("source_url")!=PDF or o.get("direct_page_access")!="PDF_OPENED_AND_LINE_INSPECTED" or o.get("capture_method")!="DIRECT_PDF_LINE_INSPECTION": errors.append(f"Oxford PDF provenance invalid {w}")
     if o.get("line_range_start")!=o.get("line_range_end") or not isinstance(o.get("line_range_start"),int): errors.append(f"Oxford PDF line range invalid {w}")
     heading=4 if w in {"believe","order","course","fact","become","mean"} else 919
     if o.get("section_heading_line")!=heading: errors.append(f"Oxford section heading mismatch {w}")
   else: errors.append(f"unknown publisher {w}")
  if not camfound or not oxfound: errors.append(f"both publishers required {w}")
  if camseen!=camlabels: errors.append(f"Cambridge label mismatch {w}: {camseen}")
  if oxseen!=oxlabels: errors.append(f"Oxford label mismatch {w}: {oxseen}")
  if r.get("independent_review_status")!="NOT_REVIEWED" or r.get("independent_reviewer") is not None or r.get("independent_signoff") is not False or r.get("release_approval") is not False: errors.append(f"independent approval must not be claimed {w}")
 if seen!=set(EXPECTED): errors.append("exact ten headwords not covered")
 limits=packet.get("source_access_limitations",{})
 if "not directly opened" not in limits.get("cambridge","").lower(): errors.append("Cambridge access limitation missing")
 if "HTTP 403" not in limits.get("oxford",""): errors.append("Oxford 403 limitation missing")
 if packet.get("historical_wordnet",{}).get("status")!="UNRESOLVED" or packet.get("historical_wordnet",{}).get("synset_mapping_performed") is not False: errors.append("WordNet must remain unresolved/unmapped")
 if packet.get("named_entity_screen",{}).get("status")!="NOT_A_COMPREHENSIVE_MANUAL_SCREEN": errors.append("named-entity screening overstated")
 boundary={"editorial_hold":True,"independent_approvals":0,"shortlist_modified":False,"review_tasks_review_fields_modified":False,"audio_generated":False,"audio_listened":False,"physical_iphone_safari_review":False,"production_deployment":False}
 if packet.get("release_boundary")!=boundary: errors.append("release boundary must remain blocked")
 return errors
def main():
 for path,sha in ((SHORTLIST_PATH,SHORTLIST_SHA),(TASKS_PATH,CURRENT_TASKS_SHA),(PACKET_PATH,PACKET_SHA)):
  if not path.exists() or blob_sha(path)!=sha: print(f"FAIL: frozen blob SHA mismatch: {path.relative_to(ROOT)}"); return 1
 errors=validate_data(load(SHORTLIST_PATH),load(TASKS_PATH),load(PACKET_PATH))
 if errors:
  print("FAIL: A2 verb/noun POS and exact-sense audit")
  for e in errors: print(" - "+e)
  return 1
 print("PASS: ten A2 author-side records, Cambridge/Oxford provenance, bilingual/example notes and no-approval boundary")
 print("NOT independent review; NOT release approval.")
 return 0
if __name__=="__main__": raise SystemExit(main())
