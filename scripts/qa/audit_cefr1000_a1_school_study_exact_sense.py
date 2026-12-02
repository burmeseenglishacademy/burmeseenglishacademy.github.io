#!/usr/bin/env python3
"""Fail-closed audit for the author-side A1 school/study evidence packet."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PACKET = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-03-A1-SCHOOL-STUDY-EXACT-SENSE-TRIAGE.json"
TASKS = ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
SHORTLIST = ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
EXPECTED = {
    "CEFR1000-A1-0027": ("school", "noun"),
    "CEFR1000-A1-0028": ("teacher", "noun"),
    "CEFR1000-A1-0029": ("student", "noun"),
    "CEFR1000-A1-0030": ("book", "noun"),
}

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

def main():
    packet, tasks_doc, shortlist_doc = map(load, (PACKET, TASKS, SHORTLIST))
    tasks = {t["task_id"]: t for t in tasks_doc["tasks"]}
    entries = {(e["word"], e["level"], e["part_of_speech"]): e for e in shortlist_doc["entries"]}
    records = {r["task_id"]: r for r in packet["records"]}
    assert packet["observed_on"] == "2026-12-03"
    assert packet["status"] == "AUTHOR_SIDE_SOURCE_EVIDENCE_ONLY_NOT_INDEPENDENTLY_REVIEWED"
    assert set(records) == set(EXPECTED)
    for task_id, (word, pos) in EXPECTED.items():
        task = tasks[task_id]
        record = records[task_id]
        assert task["headword"] == record["headword"] == word
        assert task["level"] == "A1" and task["part_of_speech"] == pos
        assert task["review_status"] == "PENDING_INDEPENDENT_REVIEW"
        assert task["reviewer_assigned"] is None and task["reviewer_identity"] is None
        assert task["reviewer_signed_at"] is None and task["approval"] is False
        assert all(task[k] == "PENDING" for k in (
            "english_definition_review", "myanmar_meaning_review",
            "original_example_review", "exact_sense_cefr_review",
            "pronunciation_review", "named_entity_review",
            "legacy_wordnet_provenance_review", "cross_level_conflict_review",
            "unsubstantiated_cefr_risk_review"))
        entry = entries[(word, "A1", pos)]
        assert entry["editorial_hold"] is True
        assert all(entry[k] is False for k in (
            "reviewed_english", "reviewed_burmese", "reviewed_example",
            "reviewed_level", "reviewed_pronunciation", "release_approved"))
        urls = task["source_evidence_urls"]
        assert len(urls) >= 3 and set(urls).issuperset(
            {r["oxford"]["url"], *(s["url"] for s in r["cambridge"])})
        assert task["source_observed_on"] == packet["observed_on"]
        assert record["oxford"]["scope"] == "headword/POS level only"
        assert record["cambridge"] and all(s["observed_on"] == packet["observed_on"] for s in record["cambridge"])
    assert "Cambridge school exact selected-sense level remains unresolved; no level change proposed." in packet["limitations"]
    print("A1 school/study source integrity PASS: 4 records; 4 tasks still pending; 0 approvals.")

if __name__ == "__main__":
    main()
