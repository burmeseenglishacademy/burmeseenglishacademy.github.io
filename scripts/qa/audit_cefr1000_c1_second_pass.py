#!/usr/bin/env python3
"""Fail-closed integrity audit for the second C1 author-side source packet.

This audit verifies source provenance and pending-state preservation. It never
turns author-side research into independent review or changes project data.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
SHORTLIST_PATH = ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH = ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-CROSS-PUBLISHER-TRIAGE-02.json"
EXPECTED_SHORTLIST_SHA = "475e68ae17ab97bd937e73e5ce4794e0dcd76551"
EXPECTED_TASKS_SHA = "d9b5dc04b3632ee263a6332b53f9c0d7b5990726"
OBSERVED = "2026-12-01"
EXPECTED_RECORDS = 11
LEVELS = {"A1", "A2", "B1", "B2", "C1"}
SHORTLIST_REVIEW_FLAGS = (
    "reviewed_english", "reviewed_burmese", "reviewed_example",
    "reviewed_level", "reviewed_pronunciation", "release_approved",
)
TASK_PENDING_FIELDS = (
    "english_definition_review", "myanmar_meaning_review",
    "original_example_review", "exact_sense_cefr_review",
)


def read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"{path.name} must contain a JSON object")
    return value


def git_blob_sha(path: Path) -> str:
    raw = path.read_bytes()
    header = b"blob " + str(len(raw)).encode("ascii") + b"\0"
    return hashlib.sha1(header + raw).hexdigest()


def validate_data(shortlist: dict[str, Any], tasks: dict[str, Any],
                  packet: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    frozen = packet.get("frozen_inputs", {})
    if packet.get("scope") != "CEFR-1000 ONLY":
        errors.append("packet scope must remain CEFR-1000 ONLY")
    if packet.get("status") != "AUTHOR_SIDE_RESEARCH_LEADS_ONLY_NOT_INDEPENDENT_VERIFICATION":
        errors.append("packet status must remain author-side research only")
    if packet.get("created_on") != OBSERVED:
        errors.append("packet creation date mismatch")
    if frozen.get("shortlist_blob_sha") != EXPECTED_SHORTLIST_SHA:
        errors.append("shortlist blob pin changed")
    if frozen.get("review_tasks_blob_sha") != EXPECTED_TASKS_SHA:
        errors.append("review-task blob pin changed")
    provenance = packet.get("provenance", {})
    if provenance.get("observed_on") != OBSERVED:
        errors.append("provenance observation date missing")
    if provenance.get("independent_reviewer") is not None:
        errors.append("author-side packet must not name an independent reviewer")
    if provenance.get("independent_signoff") is not False or provenance.get("author_side_only") is not True:
        errors.append("author-side provenance must explicitly deny independent signoff")

    shortlist_entries = shortlist.get("entries", [])
    task_entries = tasks.get("tasks", [])
    entry_by_key = {
        (x.get("level"), x.get("word"), x.get("part_of_speech"),
         x.get("source_path"), x.get("source_index"), x.get("source_blob_sha")): x
        for x in shortlist_entries
    }
    task_by_id = {x.get("task_id"): x for x in task_entries}
    records = packet.get("records", [])
    if len(records) != EXPECTED_RECORDS:
        errors.append(f"expected {EXPECTED_RECORDS} research records, got {len(records)}")

    seen_tasks: set[str] = set()
    seen_words: set[str] = set()
    cross_publisher_disagreements = 0
    records_with_non_c1_label = 0

    for record in records:
        task_id = record.get("task_id")
        word = record.get("headword")
        if task_id in seen_tasks:
            errors.append(f"duplicate task id: {task_id}")
        if word in seen_words:
            errors.append(f"duplicate headword in tranche: {word}")
        seen_tasks.add(task_id)
        seen_words.add(word)

        if record.get("candidate_level") != "C1":
            errors.append(f"{word}: candidate level must remain C1")
        if record.get("source_observed_on") != OBSERVED:
            errors.append(f"{word}: missing observation date")
        if record.get("provenance") != "AUTHOR_SIDE_SEARCH_INDEX_AND_OFFICIAL_OXFORD_PDF_RESEARCH_ONLY":
            errors.append(f"{word}: provenance label changed")
        if record.get("independent_review_status") != "NOT_REVIEWED":
            errors.append(f"{word}: author-side research cannot set reviewed status")
        if record.get("independent_reviewer") is not None:
            errors.append(f"{word}: no independent reviewer is recorded")
        if record.get("independent_signoff") is not False:
            errors.append(f"{word}: independent signoff must remain false")
        if record.get("editorial_hold") is not True or record.get("release_approval") is not False:
            errors.append(f"{word}: editorial hold / release approval boundary changed")

        src = record.get("shortlist_source", {})
        key = ("C1", word, record.get("part_of_speech"), src.get("source_path"),
               src.get("source_index"), src.get("source_blob_sha"))
        entry = entry_by_key.get(key)
        if entry is None:
            errors.append(f"{word}: shortlist source pointer does not resolve")
        else:
            if entry.get("editorial_hold") is not True:
                errors.append(f"{word}: shortlist editorial hold was removed")
            for flag in SHORTLIST_REVIEW_FLAGS:
                if entry.get(flag) is not False:
                    errors.append(f"{word}: shortlist flag {flag} is not false")

        task = task_by_id.get(task_id)
        if task is None:
            errors.append(f"{word}: task id does not resolve")
        else:
            if task.get("headword") != word or task.get("level") != "C1":
                errors.append(f"{word}: task headword/level binding mismatch")
            if task.get("part_of_speech") != record.get("part_of_speech"):
                errors.append(f"{word}: task POS binding mismatch")
            for field in ("source_path", "source_index", "source_blob_sha"):
                if task.get(field) != src.get(field):
                    errors.append(f"{word}: task {field} binding mismatch")
            if task.get("shortlist_blob_sha") != EXPECTED_SHORTLIST_SHA:
                errors.append(f"{word}: task shortlist pin mismatch")
            if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW":
                errors.append(f"{word}: task is not pending independent review")
            for field in TASK_PENDING_FIELDS:
                if task.get(field) != "PENDING":
                    errors.append(f"{word}: task field {field} is not PENDING")

        urls = record.get("source_urls", [])
        observations = record.get("source_observations", [])
        if not urls or not observations:
            errors.append(f"{word}: source URLs and observations are required")
        observed_urls = set()
        labels = set()
        publishers = set()
        for observation in observations:
            url = observation.get("source_url", "")
            if not isinstance(url, str) or not url.startswith("https://"):
                errors.append(f"{word}: invalid publisher URL")
            observed_urls.add(url)
            publishers.add(observation.get("publisher"))
            label = observation.get("cefr_label")
            if label is not None:
                if label not in {"A1", "A2", "B1", "B2", "C1", "C2"}:
                    errors.append(f"{word}: invalid CEFR label {label}")
                labels.add(label)
            if not observation.get("exact_sense_summary"):
                errors.append(f"{word}: source sense summary is empty")
            if not observation.get("capture_method"):
                errors.append(f"{word}: source capture method is missing")
            if observation.get("publisher") == "Oxford University Press":
                if observation.get("resource") != "The Oxford 5000 by CEFR level":
                    errors.append(f"{word}: Oxford resource mismatch")
                if observation.get("cefr_label") == "B2" and not observation.get("locator"):
                    errors.append(f"{word}: Oxford B2 locator is missing")
        if not set(urls).issubset(observed_urls) or not observed_urls.issubset(set(urls)):
            errors.append(f"{word}: source URL index does not match observations")
        if not labels:
            errors.append(f"{word}: no publisher CEFR label observed")
        if any(label != "C1" for label in labels):
            records_with_non_c1_label += 1
        if len(publishers) > 1 and len(labels) > 1:
            cross_publisher_disagreements += 1

        editorial = record.get("editorial_qa_observations", {})
        for field in ("english_definition_prompt", "myanmar_meaning_prompt",
                      "example_grammar_observation", "review_boundary"):
            if not isinstance(editorial.get(field), str) or not editorial[field].strip():
                errors.append(f"{word}: missing editorial observation {field}")

    counts = packet.get("counts", {})
    if counts.get("records") != len(records):
        errors.append("packet record count metadata mismatch")
    if counts.get("cross_publisher_label_disagreements") != cross_publisher_disagreements:
        errors.append("cross-publisher disagreement count metadata mismatch")
    if counts.get("records_with_non_c1_label") != records_with_non_c1_label:
        errors.append("non-C1 publisher label count metadata mismatch")
    if counts.get("independent_approvals") != 0:
        errors.append("packet must report zero independent approvals")
    return errors


def audit() -> list[str]:
    for path in (SHORTLIST_PATH, TASKS_PATH, PACKET_PATH):
        if not path.is_file():
            return [f"required file missing: {path.relative_to(ROOT)}"]
    packet = read_json(PACKET_PATH)
    actual_shortlist_sha = git_blob_sha(SHORTLIST_PATH)
    actual_tasks_sha = git_blob_sha(TASKS_PATH)
    frozen = packet.get("frozen_inputs", {})
    errors = validate_data(read_json(SHORTLIST_PATH), read_json(TASKS_PATH), packet)
    if actual_shortlist_sha != frozen.get("shortlist_blob_sha"):
        errors.append(f"shortlist file hash mismatch: {actual_shortlist_sha}")
    if actual_tasks_sha != frozen.get("review_tasks_blob_sha"):
        errors.append(f"review-task file hash mismatch: {actual_tasks_sha}")
    return errors


if __name__ == "__main__":
    failures = audit()
    if failures:
        for failure in failures:
            print("FAIL:", failure)
        raise SystemExit(1)
    print("PASS: 11 C1 source records resolve to the frozen shortlist and pending review tasks.")
    print("PASS: publisher URLs, exact-sense notes, observation dates and Oxford B2 locators are retained.")
    print("PASS: author-side provenance remains explicit; no reviewer, independent signoff or approval is fabricated.")
