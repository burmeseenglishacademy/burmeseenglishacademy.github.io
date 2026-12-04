#!/usr/bin/env python3
from __future__ import annotations
import hashlib,json
from pathlib import Path
from urllib.parse import urlparse
ROOT=Path(__file__).resolve().parents[2]
S=ROOT/"draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"; T=ROOT/"draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"; R=ROOT/"draft/CEFR-1000-AI-REVIEW-REGISTER.json"; P=ROOT/"draft/CEFR-1000-EVIDENCE-2026-12-02-B1-EARLY-TRANCHE-EXACT-SENSE-TRIAGE.json"
PACKET_TASKS_SHA="2a4a098a23910ebdf56d1507fe69e5d822848477"
CURRENT_TASKS_SHA="65eba56ded2367065c69c0aaf7e7a07a5eff2d72"
EXPECTED={"independent":("CEFR1000-B1-0402","B2"),"wonder":("CEFR1000-B1-0404","B1"),"clearly":("CEFR1000-B1-0406","A2"),"imagine":("CEFR1000-B1-0408","B1"),"cancer":("CEFR1000-B1-0410","B1"),"protect":("CEFR1000-B1-0421","B1"),"secret":("CEFR1000-B1-0422","B1"),"address":("CEFR1000-B1-0423","A1"),"learning":("CEFR1000-B1-0425","B2"),"anyway":("CEFR1000-B1-0426","A2")}
FIELDS=("english_definition_review","myanmar_meaning_review","original_example_review","exact_sense_cefr_review","pronunciation_review","named_entity_review","legacy_wordnet_provenance_review","cross_level_conflict_review","unsubstantiated_cefr_risk_review")
def read(p): return json.loads(p.read_text(encoding="utf-8"))
def blob(p):
 b=p.read_bytes(); return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
def validate(s,t,p,r):
 e=[]; prov=p.get("provenance",{}); frozen=p.get("frozen_inputs",{})
 if p.get("scope")!="CEFR-1000 ONLY" or p.get("status")!="AUTHOR_SIDE_RESEARCH_LEADS_ONLY_NOT_INDEPENDENT_VERIFICATION": e.append("packet scope/status")
 if p.get("created_on")!="2026-12-02" or prov.get("observed_on")!="2026-12-02": e.append("observation date")
 if prov.get("independent_reviewer") is not None or prov.get("independent_signoff") is not False: e.append("independent signoff boundary")
 if frozen.get("shortlist_blob_sha")!=blob(S) or frozen.get("review_tasks_blob_sha")!=PACKET_TASKS_SHA or blob(T)!=CURRENT_TASKS_SHA: e.append("packet-era/current shortlist-task SHA boundary")
 rows=p.get("records",[])
 if len(rows)!=10 or {x.get("headword") for x in rows}!=set(EXPECTED): e.append("exact ten-word set")
 ss={(x["level"],x["word"]):x for x in s["entries"]}; tt={x["task_id"]:x for x in t["tasks"]}; rr={x["task_id"]:x for x in r["entries"]}
 for x in rows:
  w=x.get("headword"); tid,label=EXPECTED.get(w,(None,None)); task=tt.get(tid); ai=rr.get(tid); source=ss.get(("B1",w))
  if x.get("task_id")!=tid or not task or not ai or not source: e.append(f"{w}: row linkage"); continue
  if x.get("shortlist_snapshot")!={"english_definition":source["english_definition"],"burmese_meaning":source["burmese_meaning"],"example_sentence":source["example_sentence"]}: e.append(f"{w}: shortlist snapshot")
  if source.get("editorial_hold") is not True or source.get("release_approved") is not False: e.append(f"{w}: canonical hold")
  if any(source.get(k) is not False for k in ("reviewed_english","reviewed_burmese","reviewed_example","reviewed_level","reviewed_pronunciation")): e.append(f"{w}: canonical reviewed flags")
  if task.get("review_status")!="PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False or task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None or task.get("reviewer_assigned") is not None or any(task.get(k)!="PENDING" for k in FIELDS): e.append(f"{w}: independent review fields")
  if x.get("independent_review_status")!="NOT_REVIEWED" or x.get("independent_signoff") is not False or x.get("release_approval") is not False: e.append(f"{w}: packet review status")
  obs=x.get("source_observations",[]); cam=[o for o in obs if o.get("publisher")=="Cambridge University Press"]; ox=[o for o in obs if o.get("publisher")=="Oxford University Press"]
  if not cam or len(ox)!=1: e.append(f"{w}: publisher observations"); continue
  for o in obs:
   u=urlparse(o.get("source_url",""))
   if u.scheme!="https" or u.hostname not in ("dictionary.cambridge.org","www.oxfordlearnersdictionaries.com") or o.get("observed_on")!="2026-12-02" or o.get("independent_review") is not False: e.append(f"{w}: source URL/date/provenance")
  labels={o.get("cefr_label") for o in cam if o.get("label_scope")=="EXACT_SENSE_CEFR"}
  if label not in labels: e.append(f"{w}: Cambridge exact-sense label")
  if any(o.get("direct_page_access")=="CONFIRMED" for o in cam)!=(w=="clearly"): e.append(f"{w}: direct page claim")
  if any(o.get("cefr_label") is not None for o in ox): e.append(f"{w}: Oxford label overclaim")
  # Author-side source URLs live in the frozen packet and AI register; the canonical review-task file remains unchanged.
  aiReview=ai.get("ai_review",{})
  if ai.get("ai_review_status")!="AI_REVIEWED_HOLD" or aiReview.get("overall_verdict")!="HOLD" or aiReview.get("release_eligible") is not False or any(aiReview.get(k) is not False for k in ("independent_review","human_signoff","approval")): e.append(f"{w}: AI HOLD/approval boundary")
  if aiReview.get("source_packet_path")!=P.relative_to(ROOT).as_posix() or aiReview.get("source_packet_blob_sha")!=r.get("frozen_inputs",{}).get("b1_early_tranche_packet_blob_sha") or aiReview.get("source_observations")!=obs: e.append(f"{w}: AI packet binding")
  if not x.get("myanmar_qa",{}).get("review_prompt") or not x.get("example_grammar_qa",{}).get("review_prompt"): e.append(f"{w}: editorial reviewer prompts")
 if p.get("legacy_wordnet_context",{}).get("status")!="NOT_MAPPED" or p.get("named_entity_screening",{}).get("status")!="SURFACE_SCAN_ONLY_NOT_EXHAUSTIVE": e.append("WordNet/entity limitation")
 if r.get("frozen_inputs",{}).get("b1_early_tranche_packet_path")!=P.relative_to(ROOT).as_posix(): e.append("AI frozen packet path")
 return e
def main():
 errors=validate(read(S),read(T),read(P),read(R))
 if errors:
  [print("FAIL:",x) for x in errors]; return 1
 print("PASS: ten B1 source packets and AI-HOLD rows are bound to frozen shortlist/tasks; independent approvals remain zero."); return 0
if __name__=="__main__": raise SystemExit(main())
