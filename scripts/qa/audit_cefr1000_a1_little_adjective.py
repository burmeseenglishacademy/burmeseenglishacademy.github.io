#!/usr/bin/env python3
"""Fail-closed author-side evidence audit for A1 little adjective SMALL."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PACKET = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-03-A1-LITTLE-ADJECTIVE-EXACT-SENSE.json"
TASKS = ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
SHORTLIST = ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASK_ID = "CEFR1000-A1-0061"
TASK_SHA = "b69eb17ce4bef363c774024439c2e2f928e68500"
SHORTLIST_SHA = "475e68ae17ab97bd937e73e5ce4794e0dcd76551"
URLS = {
    "https://dictionary.cambridge.org/dictionary/learner-english/little",
    "https://dictionary.cambridge.org/dictionary/english/little",
    "https://dictionary.cambridge.org/grammar/british-grammar/little-a-little",
}

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

def main():
    p, td, sd = load(PACKET), load(TASKS), load(SHORTLIST)
    assert p["observed_on"] == "2026-12-03"
    assert p["status"] == "AUTHOR_SIDE_SOURCE_EVIDENCE_ONLY_NOT_INDEPENDENTLY_REVIEWED"
    assert p["source_pins"] == {"shortlist_blob_sha": SHORTLIST_SHA, "review_tasks_blob_sha": TASK_SHA}
    assert len(p["records"]) == 1
    r = p["records"][0]
    assert (r["task_id"], r["headword"], r["level"], r["part_of_speech"]) == (TASK_ID, "little", "A1", "adjective")
    sources = {s["url"] for s in r["cambridge"]}
    assert sources == URLS
    assert all(s["observed_on"] == p["observed_on"] for s in r["cambridge"])
    assert all(s["access"].startswith("search-index extract") for s in r["cambridge"])
    assert any(s["label"] == "A1" and s["sense"] == "adjective (SMALL)" for s in r["cambridge"])
    assert any(s["scope"] == "grammar/disambiguation only; not CEFR evidence" for s in r["cambridge"])
    task = next(x for x in td["tasks"] if x["task_id"] == TASK_ID)
    entry = next(x for x in sd["entries"] if x["word"] == "little" and x["level"] == "A1" and x["part_of_speech"] == "adjective")
    assert task["headword"] == entry["word"] == "little"
    assert task["review_status"] == "PENDING_INDEPENDENT_REVIEW"
    assert task["reviewer_assigned"] is None and task["reviewer_identity"] is None and task["reviewer_signed_at"] is None
    assert task["approval"] is False
    for key in ("english_definition_review","myanmar_meaning_review","original_example_review","exact_sense_cefr_review","pronunciation_review","named_entity_review","legacy_wordnet_provenance_review","cross_level_conflict_review","unsubstantiated_cefr_risk_review"):
        assert task[key] == "PENDING"
    assert entry["editorial_hold"] is True
    for key in ("reviewed_english","reviewed_burmese","reviewed_example","reviewed_level","reviewed_pronunciation","release_approved"):
        assert entry[key] is False
    assert r["shortlist_snapshot"]["example_sentence"] == entry["example_sentence"]
    assert r["risks"]["historical_wordnet_lineage"] == "NOT_RECOVERED"
    assert r["risks"]["named_entity_screening"] == "NOT_EXHAUSTIVE"
    assert r["risks"]["independent_review"] == "NOT_PERFORMED"
    assert r["risks"]["cefr_certification"] == "NOT_CLAIMED"
    print("A1 little adjective evidence integrity PASS: 1 source-bound record; review remains pending; 0 approvals.")

if __name__ == "__main__":
    main()
