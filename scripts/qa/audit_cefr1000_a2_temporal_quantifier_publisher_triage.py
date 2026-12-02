#!/usr/bin/env python3
"""Fail-closed author-side audit for the A2 temporal/quantifier tranche."""
from __future__ import annotations
import hashlib, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
SHORTLIST_PATH=ROOT/"draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH=ROOT/"draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
PACKET_PATH=ROOT/"draft/CEFR-1000-EVIDENCE-2026-12-03-A2-TEMPORAL-QUANTIFIER-PUBLISHER-TRIAGE.json"
SHORTLIST_SHA="475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA="b69eb17ce4bef363c774024439c2e2f928e68500"
SOURCE_SHA="b04dd85db5cfae131c25aa4c73109778991b6fdc"
DATE="2026-12-03"
OXFORD_URL="https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/The_Oxford_3000_by_CEFR_level.pdf"
EXPECTED={
 "ago":("CEFR1000-A2-0246","adverb","A2","A1",1,22,"ago adv."),
 "maybe":("CEFR1000-A2-0237","adverb","A2","A1",2,473,"maybe adv."),
 "less":("CEFR1000-A2-0234","determiner","A2","A2",5,1367,"less det./pron., adv."),
 "hope":("CEFR1000-A2-0240","verb","A2","A1",2,379,"hope v."),
 "local":("CEFR1000-A2-0243","adjective","B1","A1",2,453,"local adj."),
 "video":("CEFR1000-A2-0245","noun","A2","A1",3,858,"video n."),
}
REVIEW_FIELDS=("english_definition_review","myanmar_meaning_review","original_example_review","exact_sense_cefr_review","pronunciation_review","named_entity_review","legacy_wordnet_provenance_review","cross_level_conflict_review","unsubstantiated_cefr_risk_review")
def read(p): return json.loads(p.read_text(encoding="utf-8"))
def blob_sha(p):
 data=p.read_bytes()
 return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\\0"+data).hexdigest()
def validate_data(shortlist,tasks,packet):
 errors=[]
 if packet.get("scope")!="CEFR-1000 ONLY": errors.append("wrong project scope")
 if packet.get("status")!="AUTHOR_SIDE_RESEARCH_LEADS_ONLY_NOT_INDEPENDENT_VERIFICATION": errors.append("packet must remain author-side only")
 frozen=packet.get("frozen_inputs",{})
 if frozen.get("shortlist_blob_sha")!=SHORTLIST_SHA or frozen.get("review_tasks_blob_sha")!=TASKS_SHA: errors.append("frozen input blob SHA mismatch")
 if frozen.get("source_blob_sha")!=SOURCE_SHA: errors.append("source starter blob SHA mismatch")
 if packet.get("provenance",{}).get("author_side_only") is not True or packet.get("provenance",{}).get("independent_signoff") is not False or packet.get("provenance",{}).get("independent_reviewer") is not None: errors.append("packet provenance cannot claim independent review")
 if blob_sha(SHORTLIST_PATH)!=SHORTLIST_SHA: errors.append("shortlist blob SHA mismatch")
 if blob_sha(TASKS_PATH)!=TASKS_SHA: errors.append("review-task blob SHA mismatch")
 if packet.get("created_on")!=DATE or packet.get("provenance",{}).get("observed_on")!=DATE: errors.append("observation date mismatch")
 if packet.get("legacy_wordnet_context",{}).get("status")!="NOT_MAPPED": errors.append("legacy WordNet status must remain NOT_MAPPED")
 if packet.get("named_entity_screening",{}).get("status")!="SURFACE_SCAN_ONLY_NOT_EXHAUSTIVE": errors.append("named-entity scan must remain explicitly non-exhaustive")
 if len(packet.get("records",[]))!=len(EXPECTED): errors.append("packet must contain exactly six records")
 entries={(e.get("word"),e.get("level")):e for e in shortlist.get("entries",[])}
 tasks_by_id={t.get("task_id"):t for t in tasks.get("tasks",[])}
 seen=set()
 for r in packet.get("records",[]):
  word=r.get("headword")
  if word not in EXPECTED: errors.append(f"unknown headword: {word}"); continue
  if word in seen: errors.append(f"{word}: duplicate record")
  seen.add(word)
  tid,pos,cam_level,ox_level,page,line,ox_text=EXPECTED[word]
  if (r.get("task_id"),r.get("level"),r.get("part_of_speech"))!=(tid,"A2",pos): errors.append(f"{word}: task/level/POS mismatch")
  entry=entries.get((word,"A2")); task=tasks_by_id.get(tid)
  if entry is None or task is None: errors.append(f"{word}: missing shortlist entry/task"); continue
  if entry.get("editorial_hold") is not True or entry.get("release_approved") is not False: errors.append(f"{word}: hold/approval boundary changed")
  for f in ("reviewed_english","reviewed_burmese","reviewed_example","reviewed_level","reviewed_pronunciation"):
   if entry.get(f) is not False: errors.append(f"{word}: {f} must remain false")
  for f in ("english_definition","burmese_meaning","example_sentence"):
   key={"english_definition":"english_definition","burmese_meaning":"burmese_meaning","example_sentence":"example_sentence"}[f]
   if r.get("shortlist_snapshot",{}).get(f)!=entry.get(key): errors.append(f"{word}: shortlist snapshot mismatch ({f})")
  src=r.get("shortlist_source",{})
  if (src.get("source_path"),src.get("source_index"),src.get("source_blob_sha"))!=(entry.get("source_path"),entry.get("source_index"),entry.get("source_blob_sha")): errors.append(f"{word}: original source pointer mismatch")
  if task.get("review_status")!="PENDING_INDEPENDENT_REVIEW" or task.get("reviewer_assigned") is not None or task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None or task.get("approval") is not False: errors.append(f"{word}: task cannot be reviewed or approved by this packet")
  for f in REVIEW_FIELDS:
   if task.get(f)!="PENDING": errors.append(f"{word}: {f} must remain PENDING")
  if r.get("status")!="AUTHOR_SIDE_OBSERVATION_NOT_REVIEWED" or r.get("independent_review_status")!="NOT_REVIEWED" or r.get("independent_reviewer") is not None or r.get("independent_signoff") is not False or r.get("release_approval") is not False: errors.append(f"{word}: packet cannot claim review/signoff/approval")
  obs=r.get("source_observations",[])
  cam=[o for o in obs if o.get("publisher")=="Cambridge University Press"]
  ox=[o for o in obs if o.get("publisher")=="Oxford University Press"]
  if len(cam)!=1 or len(ox)!=1: errors.append(f"{word}: requires one Cambridge and one Oxford observation"); continue
  c,o=cam[0],ox[0]
  if c.get("cefr_label")!=cam_level or c.get("label_scope")!="EXACT_SENSE_CEFR": errors.append(f"{word}: Cambridge exact-sense label mismatch")
  if c.get("observed_on")!=DATE or c.get("direct_page_access")!="NOT_CONFIRMED" or c.get("independent_review") is not False: errors.append(f"{word}: Cambridge provenance/access mismatch")
  cu=c.get("source_url","")
  if not cu.startswith("https://dictionary.cambridge.org/"): errors.append(f"{word}: untrusted Cambridge URL")
  if o.get("cefr_label")!=ox_level or o.get("label_scope")!="HEADWORD_POS_ONLY": errors.append(f"{word}: Oxford evidence scope/level mismatch")
  if o.get("observed_on")!=DATE or o.get("direct_page_access")!="CONFIRMED" or o.get("independent_review") is not False: errors.append(f"{word}: Oxford provenance/access mismatch")
  if o.get("source_url")!=OXFORD_URL or (o.get("pdf_page"),o.get("pdf_line"),o.get("search_extract"))!=(page,line,ox_text): errors.append(f"{word}: Oxford PDF locator/text mismatch")
  if not r.get("myanmar_qa",{}).get("review_prompt") or not r.get("example_grammar_qa",{}).get("review_prompt"): errors.append(f"{word}: missing independent reviewer prompts")
 if seen!=set(EXPECTED): errors.append("record set incomplete")
 return errors
def main():
 s=read(SHORTLIST_PATH); t=read(TASKS_PATH); p=read(PACKET_PATH)
 errors=validate_data(s,t,p)
 if errors:
  print("FAIL"); print("\\n".join(errors)); raise SystemExit(1)
 print("PASS: six A2 source packets, frozen snapshots and no-approval boundary verified")
if __name__=="__main__": main()
