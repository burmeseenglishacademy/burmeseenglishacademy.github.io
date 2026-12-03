#!/usr/bin/env python3
"""Fail-closed integrity audit for the 2026-12-03 A2 degree-word research packet."""
import json, hashlib, pathlib, sys
ROOT=pathlib.Path(__file__).resolve().parents[2]
P=ROOT/"draft/CEFR-1000-EVIDENCE-2026-12-03-A2-DEGREE-ADVERBS-QUANTIFIER-TRIAGE.json"
S=ROOT/"draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
T=ROOT/"draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
def blob_sha(path):
    return hashlib.sha1(b"blob "+str(path.stat().st_size).encode()+b"\\0"+path.read_bytes()).hexdigest()
def main():
    p=json.loads(P.read_text()); s=json.loads(S.read_text()); t=json.loads(T.read_text())
    errors=[]
    if p.get("source_shortlist_blob_sha")!=blob_sha(S): errors.append("shortlist SHA mismatch")
    if p.get("source_task_blob_sha")!=blob_sha(T): errors.append("task SHA mismatch")
    if len(p.get("records",[]))!=4: errors.append("expected four records")
    for r in p.get("records",[]):
        matches=[e for e in s["entries"] if e["word"]==r["word"] and e["level"]=="A2" and e["part_of_speech"]==r["pos"]]
        tasks=[x for x in t["tasks"] if x["task_id"]==r["task_id"]]
        if len(matches)!=1 or len(tasks)!=1: errors.append(r["word"]+": shortlist/task cardinality")
        elif (matches[0]["english_definition"],matches[0]["burmese_meaning"],matches[0]["example_sentence"])!=(r["shortlist_definition"],r["burmese"],r["example"]): errors.append(r["word"]+": snapshot mismatch")
        elif tasks[0]["headword"]!=r["word"] or tasks[0]["review_status"]!="PENDING_INDEPENDENT_REVIEW" or tasks[0]["approval"] is not False: errors.append(r["word"]+": review state changed")
        if not r.get("oxford",{}).get("url") or not r.get("cambridge",{}).get("url"): errors.append(r["word"]+": missing publisher URL")
    if errors:
        print("\n".join(errors)); return 1
    print("PASS: four frozen A2 snapshots, publisher URLs and pending/no-approval boundaries intact.")
    return 0
if __name__=="__main__": sys.exit(main())
