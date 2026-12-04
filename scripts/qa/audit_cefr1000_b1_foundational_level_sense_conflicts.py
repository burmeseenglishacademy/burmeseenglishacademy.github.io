#!/usr/bin/env python3
"""Fail-closed B1 foundational exact-sense/source audit."""
import hashlib,json
from pathlib import Path
from urllib.parse import urlparse
ROOT=Path(__file__).resolve().parents[2]
SHORTLIST=ROOT/"draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS=ROOT/"draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
AI=ROOT/"draft/CEFR-1000-AI-REVIEW-REGISTER.json"
SOURCE=ROOT/"draft/CEFR-1000-SOURCE-EVIDENCE-REGISTER.json"
PACKET=ROOT/"draft/CEFR-1000-EVIDENCE-2026-12-02-B1-FOUNDATIONAL-LEVEL-AND-SENSE-CONFLICTS.json"
PACKET_TASKS_SHA="2a4a098a23910ebdf56d1507fe69e5d822848477"
CURRENT_TASKS_SHA="65eba56ded2367065c69c0aaf7e7a07a5eff2d72"
OX="https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/The_Oxford_3000_by_CEFR_level.pdf"
EXPECTED={"direction":("CEFR1000-B1-0401","B1","A2",1141,"direction n.","A2",919),"independent":("CEFR1000-B1-0402","B2","A2",1313,"independent adj.","A2",919),"weekend":("CEFR1000-B1-0403","A1","A1",879,"weekend n.","A1",4),"wonder":("CEFR1000-B1-0404","B1","B2",2611,"wonder v., n.","B2",2514),"cash":("CEFR1000-B1-0405","A2","A2",1041,"cash n.","A2",919),"clearly":("CEFR1000-B1-0406","A2","A2",1063,"clearly adv.","A2",919),"effort":("CEFR1000-B1-0407","B1","B1",2028,"effort n.","B1",1939),"imagine":("CEFR1000-B1-0408","B1","A1",396,"imagine v.","A1",4),"impact":("CEFR1000-B1-0409","B2","B1",2157,"impact n., v.","B1",1939),"cancer":("CEFR1000-B1-0410","B1","B2",2680,"cancer n.","B2",2514)}
FIELDS=("english_definition_review","myanmar_meaning_review","original_example_review","exact_sense_cefr_review","pronunciation_review","named_entity_review","legacy_wordnet_provenance_review","cross_level_conflict_review","unsubstantiated_cefr_risk_review")
def read(p): return json.loads(p.read_text(encoding="utf-8"))
def sha(p):
 b=p.read_bytes()
 return hashlib.sha1(b"blob "+str(len(b)).encode("ascii")+b"\0"+b).hexdigest()
def validate_data(s,t,p,a,sr):
 e=[]; f=p.get("frozen_inputs",{})
 for k,path in (("shortlist_blob_sha",SHORTLIST),):
  if f.get(k)!=sha(path): e.append(k+" mismatch")
 # AI/source-register hashes are immutable packet-era provenance anchors, not pins to mutable current registers.
 for k in ("ai_review_register_blob_sha","source_evidence_register_blob_sha"):
  if not isinstance(f.get(k),str) or len(f.get(k,""))!=40: e.append(k+" packet-era provenance SHA malformed")
 if f.get("review_tasks_blob_sha")!=PACKET_TASKS_SHA or sha(TASKS)!=CURRENT_TASKS_SHA: e.append("packet-era/current review-task SHA boundary mismatch")
 if f.get("source_blob_sha")!="b04dd85db5cfae131c25aa4c73109778991b6fdc": e.append("starter SHA mismatch")
 if p.get("scope")!="CEFR-1000 ONLY" or p.get("status")!="AUTHOR_SIDE_RESEARCH_LEADS_ONLY_NOT_INDEPENDENT_VERIFICATION": e.append("scope/status mismatch")
 v=p.get("provenance",{})
 if v.get("observed_on")!="2026-12-02" or v.get("author_side_only") is not True or v.get("independent_reviewer") is not None or v.get("independent_signoff") is not False or v.get("direct_page_access")!="PARTIAL_DIRECT_INSPECTION": e.append("provenance boundary mismatch")
 es=s.get("entries",[]); ts=t.get("tasks",[]); ars=a.get("entries",[])
 if len(es)!=1000 or len(ts)!=1000 or len(ars)!=1000: e.append("1,000-row inventory changed")
 if {l:sum(x.get("level")==l for x in es) for l in ("A1","A2","B1","B2","C1")}!={l:200 for l in ("A1","A2","B1","B2","C1")}: e.append("200-per-level count mismatch")
 keys=[(x.get("level"),str(x.get("word","")).casefold(),str(x.get("part_of_speech","")).casefold()) for x in es]
 if len(keys)!=len(set(keys)): e.append("duplicate level/headword/POS")
 sb={(x.get("level"),x.get("word"),x.get("part_of_speech"),x.get("source_index")):x for x in es}; tb={x.get("task_id"):x for x in ts}; ab={x.get("task_id"):x for x in ars}
 recs=p.get("records",[])
 if len(recs)!=10 or {x.get("headword") for x in recs}!=set(EXPECTED): e.append("ten-record headword set mismatch")
 for r in recs:
  w=r.get("headword")
  if w not in EXPECTED: continue
  tid,cl,ol,line,ot,section,heading=EXPECTED[w]
  if r.get("task_id")!=tid or r.get("level")!="B1": e.append(w+": task/level mismatch")
  src=r.get("shortlist_source",{}); row=sb.get(("B1",w,r.get("part_of_speech"),src.get("source_index")))
  if not row or src.get("source_path")!=row.get("source_path") or src.get("source_blob_sha")!=row.get("source_blob_sha"): e.append(w+": shortlist pointer mismatch"); continue
  snap={"english_definition":row.get("english_definition"),"burmese_meaning":row.get("burmese_meaning"),"example_sentence":row.get("example_sentence")}
  if r.get("shortlist_snapshot")!=snap or r.get("shortlist_sense")!=row.get("english_definition") or r.get("shortlist_myanmar_meaning")!=row.get("burmese_meaning") or r.get("shortlist_example")!=row.get("example_sentence"): e.append(w+": snapshot mismatch")
  if row.get("editorial_hold") is not True or row.get("release_approved") is not False or any(row.get(x) is not False for x in ("reviewed_english","reviewed_burmese","reviewed_example","reviewed_level","reviewed_pronunciation")): e.append(w+": shortlist hold/review flags changed")
  task=tb.get(tid,{})
  if task.get("review_status")!="PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False or task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None or any(task.get(x)!="PENDING" for x in FIELDS): e.append(w+": human task not pending")
  ai=ab.get(tid,{})
  early_ids={"CEFR1000-B1-0402","CEFR1000-B1-0404","CEFR1000-B1-0406","CEFR1000-B1-0408","CEFR1000-B1-0410"}
  if tid in early_ids:
   review=ai.get("ai_review") or {}
   if ai.get("ai_review_status")!="AI_REVIEWED_HOLD" or review.get("overall_verdict")!="HOLD" or review.get("release_eligible") is not False: e.append(w+": early-tranche AI row must remain HOLD")
   if review.get("source_packet_path")!="draft/CEFR-1000-EVIDENCE-2026-12-02-B1-EARLY-TRANCHE-EXACT-SENSE-TRIAGE.json" or review.get("source_packet_blob_sha")!=a.get("frozen_inputs",{}).get("b1_early_tranche_packet_blob_sha"): e.append(w+": early-tranche AI packet binding mismatch")
   if any(review.get(k) is not False for k in ("independent_review","human_signoff","approval")): e.append(w+": AI row cannot claim independent signoff")
  elif ai.get("ai_review_status")!="PENDING_AI_REVIEW" or ai.get("ai_review") is not None:
   e.append(w+": AI row not pending")
  obs=r.get("source_observations",[])
  if len(obs)!=2: e.append(w+": expected two publisher observations"); continue
  c=next((x for x in obs if x.get("publisher")=="Cambridge University Press"),None); o=next((x for x in obs if x.get("publisher")=="Oxford University Press"),None)
  if not c or not o: e.append(w+": missing publisher observation"); continue
  if c.get("cefr_label")!=cl or c.get("label_scope")!="EXACT_SENSE_CEFR" or c.get("observed_on")!="2026-12-02" or c.get("independent_review") is not False: e.append(w+": Cambridge label/date mismatch")
  u=urlparse(c.get("source_url",""))
  if u.scheme!="https" or u.hostname!="dictionary.cambridge.org" or not c.get("retrieval_ref"): e.append(w+": Cambridge URL/ref invalid")
  want="CONFIRMED_DIRECT_PAGE_OPEN" if w=="cancer" else "NOT_CONFIRMED_DIRECT_PAGE_OPEN"
  if c.get("direct_page_access")!=want: e.append(w+": Cambridge direct-access claim mismatch")
  if w=="cancer" and c.get("direct_page_ref")!="turn116946view9": e.append("cancer direct-page ref missing")
  if o.get("cefr_label")!=ol or o.get("label_scope")!="HEADWORD_POS_ONLY" or o.get("source_url")!=OX or o.get("observed_on")!="2026-12-02" or o.get("direct_page_access")!="CONFIRMED_DIRECT_PDF_OPEN": e.append(w+": Oxford source/level/scope mismatch")
  if o.get("pdf_line")!=line or o.get("search_extract")!=ot or o.get("section_cefr_level")!=section or o.get("section_heading_line")!=heading: e.append(w+": Oxford PDF line mismatch")
  if r.get("status")!="AUTHOR_SIDE_OBSERVATION_NOT_REVIEWED" or r.get("independent_review_status")!="NOT_REVIEWED" or r.get("independent_reviewer") is not None or r.get("independent_signoff") is not False or r.get("release_approval") is not False: e.append(w+": packet approval boundary changed")
  if not r.get("candidate_level_assessment") or not r.get("myanmar_qa",{}).get("review_prompt") or not r.get("example_grammar_qa",{}).get("review_prompt"): e.append(w+": reviewer prompts missing")
 if p.get("counts",{}).get("publisher_level_disagreements")!=6 or p.get("counts",{}).get("provisional_b1_placements_challenged")!=9 or p.get("counts",{}).get("independent_approvals")!=0: e.append("summary count mismatch")
 if p.get("legacy_wordnet_context",{}).get("headword_synset_mapping_performed") is not False: e.append("WordNet mapping claim")
 if p.get("named_entity_screening",{}).get("status")!="NOT_PERFORMED" or p.get("named_entity_screening",{}).get("exhaustive_scan") is not False: e.append("named-entity completion claim")
 if p.get("cross_level_conflict_screening",{}).get("status")!="PARTIAL_SENSE_NOTES_ONLY": e.append("project-wide cross-level claim")
 b=p.get("release_boundary",{})
 for k,val in {"editorial_hold":True,"independent_approvals":0,"shortlist_or_task_fields_changed":False,"audio_generated_or_listened":False,"physical_iphone_safari_review":False,"production_deployment":False}.items():
  if b.get(k)!=val: e.append("release boundary "+k)
 return e
def main():
 s=read(SHORTLIST); t=read(TASKS); p=read(PACKET); a=read(AI); sr=read(SOURCE); errors=validate_data(s,t,p,a,sr)
 if errors:
  for x in errors: print("FAIL:",x)
  return 1
 print("PASS: 10 B1 author-side source snapshots, exact-sense labels, Oxford headword/POS placements and no-approval boundaries.")
 return 0
if __name__=="__main__": raise SystemExit(main())
