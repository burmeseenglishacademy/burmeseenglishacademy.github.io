#!/usr/bin/env python3
"""Fail-closed integrity audit for the 2026-12-03 A2 degree-word research packet."""
import hashlib, json, pathlib, sys
ROOT=pathlib.Path(__file__).resolve().parents[2]
P=ROOT/"draft/CEFR-1000-EVIDENCE-2026-12-03-A2-DEGREE-ADVERBS-QUANTIFIER-TRIAGE.json"
S=ROOT/"draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
T=ROOT/"draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
def blob_sha(path):
    data=path.read_bytes()
    return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\\0"+data).hexdigest()
def main():
    p=json.loads(P.read_text()); s=json.loads(S.read_text()); t=json.loads(T.read_text())
    errors=[]
    if p.get("source_shortlist_blob_sha")!=blob_sha(S): errors.append("shortlist SHA mismatch")
    if p.get("source_task_blob_sha")!=blob_sha(T): errors.append("task SHA mismatch")
    if len(p.get("records",[]))!=4: errors.append("expected four records")
    for r in p.get("records",[]):
        matches=[e for e in s["entries"] if e["word"]==r["word"] and e["level"]=="A2" and e["part_of_speech"]==r["pos"]]
        tasks=[x for x in t["tasks"] if x["task_id"]==r["task_id"]]
        if len(matches)!=1 or len(tasks)!=1:
            errors.append(r["word"]+": shortlist/task cardinality")
            continue
        e,task=matches[0],tasks[0]
        if (e["english_definition"],e["burmese_meaning"],e["example_sentence"])!=(r["shortlist_definition"],r["burmese"],r["example"]):
            errors.append(r["word"]+": frozen snapshot mismatch")
        if task["headword"]!=r["word"] or task["review_status"]!="PENDING_INDEPENDENT_REVIEW" or task["approval"] is not False:
            errors.append(r["word"]+": review state/approval boundary changed")
        if any(task.get(k)!="PENDING" for k in ("english_definition_review","myanmar_meaning_review","original_example_review","exact_sense_cefr_review","named_entity_review","legacy_wordnet_provenance_review","cross_level_conflict_review","unsubstantiated_cefr_risk_review")):
            errors.append(r["word"]+": one or more independent dimensions no longer pending")
        if task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None:
            errors.append(r["word"]+": reviewer identity/signature must remain absent")
        if not r.get("oxford",{}).get("url") or not r.get("cambridge",{}).get("url"):
            errors.append(r["word"]+": missing publisher URL")
    if errors:
        print("\\n".join(errors)); return 1
    print("PASS: four frozen A2 snapshots, exact source URLs and all independent review/approval boundaries intact.")
    return 0
if __name__=="__main__": sys.exit(main())
