#!/usr/bin/env python3
"""Read-only fail-closed audit for the A2 change exact-sense research packet."""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
PACKET = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-04-A2-CHANGE-EXACT-SENSE.json"
SHORTLIST = ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS = ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
URLS = [
    "https://dictionary.cambridge.org/dictionary/learner-english/change",
    "https://dictionary.cambridge.org/dictionary/english/change",
    "https://www.oxfordlearnersdictionaries.com/wordlists/oxford3000-5000",
    "https://www.oxfordlearnersdictionaries.com/about/wordlists/cefr.html",
]

def main():
    p = json.loads(PACKET.read_text(encoding="utf-8"))
    s = json.loads(SHORTLIST.read_text(encoding="utf-8"))
    t = json.loads(TASKS.read_text(encoding="utf-8"))
    entry = next(x for x in s["entries"] if x["word"] == "change" and x["level"] == "A2" and x["part_of_speech"] == "verb")
    task = next(x for x in t["tasks"] if x["task_id"] == "CEFR1000-A2-0217")
    assert p["task_id"] == task["task_id"]
    assert p["shortlist_blob_sha"] == "475e68ae17ab97bd937e73e5ce4794e0dcd76551"
    assert p["review_tasks_blob_sha"] == "65eba56ded2367065c69c0aaf7e7a07a5eff2d72"
    for key in ("level", "english_definition", "burmese_meaning", "example_sentence", "editorial_hold", "release_approved"):
        source_key = {"level":"level"}.get(key, key)
        assert p["shortlist_snapshot"].get(key) == entry.get(source_key), key
    assert entry["editorial_hold"] is True and entry["release_approved"] is False
    assert task["review_status"] == "PENDING_INDEPENDENT_REVIEW"
    assert task["reviewer_identity"] is None and task["reviewer_signed_at"] is None and task["approval"] is False
    for field in ("english_definition_review","myanmar_meaning_review","original_example_review","exact_sense_cefr_review","pronunciation_review","named_entity_review","legacy_wordnet_provenance_review","cross_level_conflict_review","unsubstantiated_cefr_risk_review"):
        assert task[field] == "PENDING", field
    assert task["source_evidence_urls"] == ["https://dictionary.cambridge.org/dictionary/learner-english/change", "https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/The_Oxford_3000_by_CEFR_level.pdf"] and task["source_observed_on"] == "2026-12-02"
    assert len(p["evidence"]) == 4 and {x["url"] for x in p["evidence"]} == set(URLS)
    assert p["status"] == "AUTHOR_SIDE_RESEARCH_ONLY_NOT_INDEPENDENT_REVIEW"
    assert "A2_FOR_DIFFERENT_SENSE" in p["evidence"][0]["cefr_label"]
    assert "A1_HEADWORD_POS_LIST_PLACEMENT" in p["evidence"][2]["cefr_label"]
    assert "No historical WordNet" in p["editorial_findings"]["wordnet"]
    assert "No exhaustive named-entity" in p["editorial_findings"]["named_entities"]
    print("PASS: A2 change exact-sense packet, frozen sources, pending independent-review state and hold are intact.")

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise
