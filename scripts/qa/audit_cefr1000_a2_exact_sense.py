#!/usr/bin/env python3
"""Fail-closed integrity audit for the A2 author-side exact-sense packet."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
SHORTLIST_PATH = ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH = ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-01-A2-EXACT-SENSE-TRIAGE.json"
SHORTLIST_SHA = "475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA = "d9b5dc04b3632ee263a6332b53f9c0d7b5990726"
OBSERVED = "2026-12-01"
EXPECTED_RECORDS = 10
REVIEW_FLAGS = ("reviewed_english", "reviewed_burmese", "reviewed_example",
                "reviewed_level", "reviewed_pronunciation", "release_approved")


def read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"{path.name} must contain a JSON object")
    return value


def git_blob_sha(path: Path) -> str:
    raw = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()


def validate_data(shortlist: dict[str, Any], tasks: dict[str, Any],
                  packet: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    frozen = packet.get("frozen_inputs", {})
    provenance = packet.get("provenance", {})
    if packet.get("scope") != "CEFR-1000 ONLY":
        errors.append("packet scope mismatch")
    if packet.get("status") != "AUTHOR_SIDE_RESEARCH_LEADS_ONLY_NOT_INDEPENDENT_VERIFICATION":
        errors.append("packet must remain author-side research only")
    if packet.get("created_on") != OBSERVED or provenance.get("observed_on") != OBSERVED:
        errors.append("observation date mismatch")
    if frozen.get("shortlist_blob_sha") != SHORTLIST_SHA or frozen.get("review_tasks_blob_sha") != TASKS_SHA:
        errors.append("frozen input blob pin mismatch")
    if provenance.get("independent_reviewer") is not None:
        errors.append("author-side packet must not name an independent reviewer")
    if provenance.get("independent_signoff") is not False or provenance.get("author_side_only") is not True:
        errors.append("author-side packet must explicitly deny independent signoff")

    entries = shortlist.get("entries", [])
    task_list = tasks.get("tasks", [])
    entry_by_key = {(x.get("level"), x.get("word"), x.get("part_of_speech"),
                     x.get("source_path"), x.get("source_index"), x.get("source_blob_sha")): x
                    for x in entries}
    task_by_id = {x.get("task_id"): x for x in task_list}
    records = packet.get("records", [])
    if len(records) != EXPECTED_RECORDS:
        errors.append(f"expected {EXPECTED_RECORDS} A2 records, got {len(records)}")
    seen_ids: set[str] = set()
    seen_words: set[str] = set()
    challenged = 0
    aligned = 0

    for rec in records:
        word = rec.get("headword")
        task_id = rec.get("task_id")
        if word in seen_words or task_id in seen_ids:
            errors.append(f"duplicate A2 record: {word}/{task_id}")
        seen_words.add(word)
        seen_ids.add(task_id)
        if rec.get("candidate_level") != "A2":
            errors.append(f"{word}: candidate level changed")
        if rec.get("source_observed_on") != OBSERVED:
            errors.append(f"{word}: source observation date missing")
        if rec.get("provenance") != "AUTHOR_SIDE_CAMBRIDGE_SEARCH_INDEX_RESEARCH_ONLY":
            errors.append(f"{word}: provenance changed")
        if rec.get("independent_review_status") != "NOT_REVIEWED" or rec.get("independent_reviewer") is not None:
            errors.append(f"{word}: reviewer status/identity fabricated")
        if rec.get("independent_signoff") is not False:
            errors.append(f"{word}: independent signoff must remain false")
        if rec.get("editorial_hold") is not True or rec.get("release_approval") is not False:
            errors.append(f"{word}: editorial hold or approval boundary changed")

        src = rec.get("shortlist_source", {})
        key = ("A2", word, rec.get("part_of_speech"), src.get("source_path"),
               src.get("source_index"), src.get("source_blob_sha"))
        entry = entry_by_key.get(key)
        if entry is None:
            errors.append(f"{word}: shortlist pointer does not resolve")
        else:
            if entry.get("editorial_hold") is not True:
                errors.append(f"{word}: shortlist editorial hold removed")
            for flag in REVIEW_FLAGS:
                if entry.get(flag) is not False:
                    errors.append(f"{word}: shortlist flag {flag} is not false")

        task = task_by_id.get(task_id)
        if task is None:
            errors.append(f"{word}: review task missing")
        else:
            if task.get("headword") != word or task.get("level") != "A2" or task.get("part_of_speech") != rec.get("part_of_speech"):
                errors.append(f"{word}: task headword/level/POS mismatch")
            for field in ("source_path", "source_index", "source_blob_sha"):
                if task.get(field) != src.get(field):
                    errors.append(f"{word}: task {field} mismatch")
            if task.get("shortlist_blob_sha") != SHORTLIST_SHA:
                errors.append(f"{word}: task shortlist pin mismatch")
            if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW":
                errors.append(f"{word}: review task is not pending")

        observations = rec.get("source_observations", [])
        urls = rec.get("source_urls", [])
        if not observations or not urls:
            errors.append(f"{word}: publisher source observations and URLs required")
        observed_urls = set()
        for source in observations:
            url = source.get("source_url", "")
            if not isinstance(url, str) or not url.startswith("https://dictionary.cambridge.org/"):
                errors.append(f"{word}: source must be an official Cambridge HTTPS URL")
            observed_urls.add(url)
            if source.get("publisher") != "Cambridge University Press":
                errors.append(f"{word}: unexpected publisher")
            if source.get("cefr_label") not in {"A1", "A2", "B1", "B2"}:
                errors.append(f"{word}: invalid or missing CEFR label")
            if not source.get("exact_sense_summary") or not source.get("capture_method"):
                errors.append(f"{word}: exact-sense summary or capture provenance missing")
        if observed_urls != set(urls):
            errors.append(f"{word}: source URL index does not match observations")

        assessment = rec.get("editorial_assessment")
        if assessment in {"CHALLENGED_A1_SENSE_IN_A2_LANE", "CHALLENGED_B1_WORK_SENSE_AND_EXAMPLE",
                          "AMBIGUOUS_A2_TRUTH_AND_B1_SURPRISE_SENSES", "CHALLENGED_B1_NOUN_SENSE",
                          "CHALLENGED_B1_NOUN_SENSE", "CHALLENGED_B2_CONTROL_SENSE",
                          "AMBIGUOUS_B1_EXPERIENCE_VS_B2_EXISTENCE"}:
            challenged += 1
        elif assessment in {"ALIGNS_A2_BUSINESS_SENSE", "ALIGNS_A2_NECESSITY_SENSE",
                            "ALIGNS_A2_CONTRAST_SENSE"}:
            aligned += 1
        else:
            errors.append(f"{word}: unrecognised editorial assessment")

        editorial = rec.get("editorial_qa_observations", {})
        for field in ("english_definition_prompt", "myanmar_meaning_prompt",
                      "example_grammar_observation", "review_boundary"):
            if not isinstance(editorial.get(field), str) or not editorial[field].strip():
                errors.append(f"{word}: missing editorial prompt {field}")

    counts = packet.get("counts", {})
    if counts.get("records") != len(records):
        errors.append("record count metadata mismatch")
    if counts.get("challenged_or_ambiguous") != challenged:
        errors.append("challenged/ambiguous count metadata mismatch")
    if counts.get("clear_a2_sense_alignments") != aligned:
        errors.append("clear A2 alignment count metadata mismatch")
    if counts.get("independent_approvals") != 0:
        errors.append("independent approval count must remain zero")
    return errors


def audit() -> list[str]:
    for path in (SHORTLIST_PATH, TASKS_PATH, PACKET_PATH):
        if not path.is_file():
            return [f"required file missing: {path.relative_to(ROOT)}"]
    packet = read_json(PACKET_PATH)
    errors = validate_data(read_json(SHORTLIST_PATH), read_json(TASKS_PATH), packet)
    frozen = packet.get("frozen_inputs", {})
    if git_blob_sha(SHORTLIST_PATH) != frozen.get("shortlist_blob_sha"):
        errors.append("actual shortlist Git blob hash does not match packet pin")
    if git_blob_sha(TASKS_PATH) != frozen.get("review_tasks_blob_sha"):
        errors.append("actual review-task Git blob hash does not match packet pin")
    return errors


if __name__ == "__main__":
    failures = audit()
    if failures:
        for item in failures:
            print("FAIL:", item)
        raise SystemExit(1)
    print("PASS: 10 A2 source records resolve to frozen shortlist entries and pending review tasks.")
    print("PASS: Cambridge exact-sense labels, URLs and observation provenance are retained.")
    print("PASS: all records remain author-side, on hold and unapproved.")
