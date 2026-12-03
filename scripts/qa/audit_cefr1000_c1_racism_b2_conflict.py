#!/usr/bin/env python3
"""Fail-closed author-side audit for the C1 racism B2 conflict packet."""
import hashlib, json, pathlib, sys
ROOT=pathlib.Path(__file__).resolve().parents[2]
P=ROOT/"draft/CEFR-1000-EVIDENCE-2026-12-04-C1-RACISM-B2-LEVEL-CONFLICT.json"
S=ROOT/"draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
T=ROOT/"draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
EXPECTED_SHORTLIST="475e68ae17ab97bd937e73e5ce4794e0dcd76551"
EXPECTED_TASKS="8fb630b6f75fa96262c249baf0afb794ec472169"
def git_blob_sha(data):
    return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\\0"+data).hexdigest()
def main():
    errors=[]
    packet=json.loads(P.read_text(encoding="utf-8"))
    sb=S.read_bytes(); tb=T.read_bytes()
    if git_blob_sha(sb)!=EXPECTED_SHORTLIST: errors.append("frozen shortlist blob SHA mismatch")
    if git_blob_sha(tb)!=EXPECTED_TASKS: errors.append("frozen review-task blob SHA mismatch")
    shortlist=json.loads(sb); tasks=json.loads(tb)
    entries=[x for x in shortlist["entries"] if x.get("word")=="racism" and x.get("level")=="C1" and x.get("part_of_speech")=="noun"]
    task=[x for x in tasks["tasks"] if x.get("task_id")=="CEFR1000-C1-0803"]
    if len(entries)!=1 or len(task)!=1: errors.append("expected exactly one frozen shortlist entry and task")
    else:
        e,t=entries[0],task[0]; snap=packet["shortlist_snapshot"]
        for k in ("level","english_definition","burmese_meaning","example_sentence"):
            if e.get(k)!=snap.get(k): errors.append("shortlist snapshot mismatch: "+k)
        if e.get("editorial_hold") is not True or e.get("release_approved") is not False: errors.append("shortlist hold/approval boundary changed")
        if t.get("review_status")!="PENDING_INDEPENDENT_REVIEW" or t.get("approval") is not False: errors.append("task review/approval boundary changed")
        for k in ("english_definition_review","myanmar_meaning_review","original_example_review","exact_sense_cefr_review","pronunciation_review","named_entity_review","legacy_wordnet_provenance_review","cross_level_conflict_review","unsubstantiated_cefr_risk_review"):
            if t.get(k)!="PENDING": errors.append("review dimension not pending: "+k)
        if t.get("reviewer_identity") is not None or t.get("reviewer_signed_at") is not None: errors.append("reviewer identity/signature must remain empty")
    if packet.get("status")!="AUTHOR_SIDE_RESEARCH_ONLY_NOT_INDEPENDENT_REVIEW": errors.append("packet status invalid")
    if packet.get("observed_on")!="2026-12-04": errors.append("observation date invalid")
    if packet.get("task_id")!="CEFR1000-C1-0803" or packet.get("headword")!="racism": errors.append("wrong task binding")
    labels={x.get("cefr_label") for x in packet.get("evidence",[])}
    if not {"B2","B2_TOPIC_MARKERS"}.issubset(labels): errors.append("missing B2 publisher evidence")
    if len(packet.get("evidence",[]))<4: errors.append("insufficient publisher evidence records")
    if not packet.get("limitations"): errors.append("limitations missing")
    if "belief" not in packet["editorial_findings"]["english"].lower(): errors.append("English sense-scope issue not documented")
    if "WordNet" not in packet["editorial_findings"]["wordnet"]: errors.append("WordNet limitation missing")
    if "named-entity" not in packet["editorial_findings"]["named_entities"]: errors.append("named-entity limitation missing")
    if errors:
        print("\\n".join(errors)); return 1
    print("PASS: frozen source bindings, C1 racism task, B2 evidence and pending/no-approval boundaries verified.")
    return 0
if __name__=="__main__": sys.exit(main())
