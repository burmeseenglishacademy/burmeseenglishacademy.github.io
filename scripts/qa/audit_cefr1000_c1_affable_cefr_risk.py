#!/usr/bin/env python3
"""Fail-closed author-side provenance audit; never grants review or approval."""
import hashlib, json, pathlib, sys
R=pathlib.Path(__file__).resolve().parents[2]
P=R/"draft/CEFR-1000-EVIDENCE-2026-12-04-C1-AFFABLE-CEFR-RISK.json"
S=R/"draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
T=R/"draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
def blob(b): return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
def main():
 e=[]
 p=json.loads(P.read_text()); sb=S.read_bytes(); tb=T.read_bytes()
 if blob(sb)!="475e68ae17ab97bd937e73e5ce4794e0dcd76551": e.append("shortlist frozen SHA mismatch")
 if blob(tb)!="8fb630b6f75fa96262c249baf0afb794ec472169": e.append("review-task frozen SHA mismatch")
 s=json.loads(sb); t=json.loads(tb)
 rows=[x for x in s["entries"] if x.get("word")=="affable" and x.get("level")=="C1"]
 tasks=[x for x in t["tasks"] if x.get("task_id")=="CEFR1000-C1-0999"]
 if len(rows)!=1 or len(tasks)!=1: e.append("expected one exact frozen entry and task")
 else:
  x,y=rows[0],tasks[0]
  for k,v in {"part_of_speech":"adjective","english_definition":"Friendly and easy to speak to.","burmese_meaning":"ဖော်ရွေပြီး စကားပြောဆက်ဆံရလွယ်ကူသော","example_sentence":"Despite his senior position, the director remained affable with new staff."}.items():
   if x.get(k)!=v: e.append("frozen shortlist value mismatch: "+k)
  if x.get("editorial_hold") is not True or x.get("release_approved") is not False: e.append("shortlist hold/approval boundary changed")
  if y.get("review_status")!="PENDING_INDEPENDENT_REVIEW" or y.get("approval") is not False: e.append("task review/approval boundary changed")
  for k in ("english_definition_review","myanmar_meaning_review","original_example_review","exact_sense_cefr_review","pronunciation_review","named_entity_review","legacy_wordnet_provenance_review","cross_level_conflict_review","unsubstantiated_cefr_risk_review"):
   if y.get(k)!="PENDING": e.append("review dimension not pending: "+k)
  if y.get("reviewer_identity") is not None or y.get("reviewer_signed_at") is not None: e.append("reviewer signoff must remain empty")
 if p.get("task_id")!="CEFR1000-C1-0999" or p.get("headword")!="affable": e.append("wrong task binding")
 if p.get("status")!="AUTHOR_SIDE_RESEARCH_ONLY_NOT_INDEPENDENT_REVIEW": e.append("packet must remain author-side only")
 labels={z.get("cefr_label") for z in p.get("evidence",[])}
 if not {"NOT_STATED","C2_TOPIC_MARKER_NOT_WORD_LEVEL","FRAMEWORK_SCOPE"}.issubset(labels): e.append("missing CEFR scope distinction")
 if "not substantiated" not in p["editorial_findings"]["cefr"].lower(): e.append("C1 evidence risk not documented")
 if not any("Cambridge" in z.get("publisher","") for z in p["evidence"]): e.append("Cambridge evidence missing")
 if not any("Oxford" in z.get("publisher","") for z in p["evidence"]): e.append("Oxford evidence missing")
 if "No historical WordNet" not in p["editorial_findings"]["wordnet"]: e.append("WordNet limitation missing")
 if "No exhaustive" not in p["editorial_findings"]["named_entities"]: e.append("named-entity limitation missing")
 if e: print("\n".join(e)); return 1
 print("PASS: affable source binding, publisher CEFR-scope distinction and no-approval boundary verified.")
 return 0
if __name__=="__main__": sys.exit(main())
