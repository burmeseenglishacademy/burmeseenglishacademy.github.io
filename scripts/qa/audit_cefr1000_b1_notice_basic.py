#!/usr/bin/env python3
"""Fail-closed provenance/state audit for the 2026-12-03 B1 notice/basic tranche."""
import json, pathlib, sys
ROOT=pathlib.Path(__file__).resolve().parents[2]
P=ROOT/"draft/CEFR-1000-EVIDENCE-2026-12-03-B1-NOTICE-BASIC-SENSE-CONFLICTS.json"
SHORT="475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS="b69eb17ce4bef363c774024439c2e2f928e68500"
EXPECTED={"notice":"CEFR1000-B1-0443","basic":"CEFR1000-B1-0445"}
def audit():
 d=json.loads(P.read_text(encoding="utf-8"))
 assert d["shortlist_blob_sha"]==SHORT
 assert d["review_tasks_blob_sha"]==TASKS
 assert d["observed_on"]=="2026-12-03"
 assert d["status"]=="AUTHOR_SIDE_SOURCE_TRIAGE_ONLY_NOT_INDEPENDENT_REVIEW"
 assert {x["headword"]:x["task_id"] for x in d["records"]}==EXPECTED
 for x in d["records"]:
  assert x["shortlist_level"]=="B1" and x["publisher_evidence"]
  assert all(e["url"].startswith("https://dictionary.cambridge.org/") and e["observation_date"]=="2026-12-03" for e in x["publisher_evidence"])
  assert x["author_example"] and x["grammar_note"] and x["myanmar_note"]
  assert x["unresolved"] and "Independent" in " ".join(x["unresolved"])
  assert x["originality"].startswith("Newly authored")
  assert "approval" not in x or x["approval"] is False
 assert d["global_limitations"]["independence"].startswith("No reviewer")
 assert d["global_limitations"]["editorial_hold"].startswith("Both entries remain on hold")
 return True
if __name__=="__main__":
 try: audit(); print("B1 notice/basic evidence audit PASS (author-side only; no approval)")
 except Exception as e: print(f"FAIL: {e}",file=sys.stderr); sys.exit(1)
