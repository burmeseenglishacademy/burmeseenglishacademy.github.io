#!/usr/bin/env python3
"""Read-only fail-closed audit for the A2 world exact-sense research packet."""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
PACKET = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-04-A2-WORLD-A1-SENSE-CONFLICT.json"
SHORTLIST = ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS = ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
EXPECTED_URLS = ["https://dictionary.cambridge.org/dictionary/learner-english/world","https://dictionary.cambridge.org/dictionary/english/world","https://www.oxfordlearnersdictionaries.com/wordlists/oxford3000-5000","https://www.oxfordlearnersdictionaries.com/about/wordlists/cefr.html"]
def main():
    p = json.loads(PACKET.read_text(encoding="utf-8"))
    s = json.loads(SHORTLIST.read_text(encoding="utf-8"))
    t = json.loads(TASKS.read_text(encoding="utf-8"))
    e = next(x for x in s["entries"] if x["word"] == "world" and x["level"] == "A2")
    task = next(x for x in t["tasks"] if x["task_id"] == "CEFR1000-A2-0201")
    assert p["task_id"] == task["task_id"]
    assert p["shortlist_blob_sha"] == "475e68ae17ab97bd937e73e5ce4794e0dcd76551"
    assert p["review_tasks_blob_sha"] == "65eba56ded2367065c69c0aaf7e7a07a5eff2d72"
    assert p["shortlist_snapshot"]["english_definition"] == e["english_definition"]
    assert p["shortlist_snapshot"]["burmese_meaning"] == e["burmese_meaning"]
    assert p["shortlist_snapshot"]["example_sentence"] == e["example_sentence"]
    assert p["shortlist_snapshot"]["editorial_hold"] is True and e["editorial_hold"] is True
    assert p["shortlist_snapshot"]["release_approved"] is False and e["release_approved"] is False
    assert task["source_evidence_urls"] == EXPECTED_URLS and task["source_observed_on"] == "2026-12-04"
    assert task["review_status"] == "PENDING_INDEPENDENT_REVIEW"
    assert task["approval"] is False and task["reviewer_identity"] is None and task["reviewer_signed_at"] is None
    for field in ("english_definition_review","myanmar_meaning_review","original_example_review","exact_sense_cefr_review","pronunciation_review","named_entity_review","legacy_wordnet_provenance_review","cross_level_conflict_review","unsubstantiated_cefr_risk_review"):
        assert task[field] == "PENDING", field
    assert len(p["evidence"]) == 4 and all(x.get("url") and x.get("observation") for x in p["evidence"])
    assert p["status"] == "AUTHOR_SIDE_RESEARCH_ONLY_NOT_INDEPENDENT_REVIEW"
    assert "No historical WordNet" in p["editorial_findings"]["wordnet"]
    assert "No exhaustive named-entity" in p["editorial_findings"]["named_entities"]
    print("PASS: A2 world packet/task/source pins match; shortlist hold and all independent-review fields remain unchanged.")
if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise
