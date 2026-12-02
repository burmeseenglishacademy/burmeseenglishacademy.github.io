#!/usr/bin/env python3
"""Read-only audit of four C1 source-research records; never grants approval."""
from __future__ import annotations
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
PACKET = "draft/CEFR-1000-EVIDENCE-2026-11-30-C1-TENTH-4-OXFORD-TOPIC-C2-CONFLICTS.json"
NOTE = "draft/CEFR-1000-EVIDENCE-2026-11-30-C1-TENTH-4-OXFORD-TOPIC-C2-CONFLICTS.md"
SHORTLIST = "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS = "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
SOURCE_BATCH = "draft/A2-C1-SOURCE-RECOVERY-EDITORIAL-BATCH59.json"
HISTORICAL_TASKS_SHA = "d9b5dc04b3632ee263a6332b53f9c0d7b5990726"
CURRENT_TASKS_SHA = "b69eb17ce4bef363c774024439c2e2f928e68500"
EXPECTED = {
    "CEFR1000-C1-0996": ("abstruse", "adjective", "UNSUBSTANTIATED_C1"),
    "CEFR1000-C1-0997": ("acrimonious", "adjective", "CONFLICT_C1_VS_C2"),
    "CEFR1000-C1-0998": ("adulation", "noun", "UNSUBSTANTIATED_C1"),
    "CEFR1000-C1-0999": ("affable", "adjective", "CONFLICT_C1_VS_C2"),
}
REVIEW_FLAGS = ("reviewed_english", "reviewed_burmese", "reviewed_example",
                "reviewed_level", "reviewed_pronunciation", "release_approved")
TASK_REVIEW_FIELDS = ("english_definition_review", "myanmar_meaning_review",
                      "original_example_review", "exact_sense_cefr_review",
                      "pronunciation_review")

def git_blob_sha(path: Path) -> str:
    raw = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()

def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))

def valid_https(url: object) -> bool:
    if not isinstance(url, str) or any(ch.isspace() for ch in url):
        return False
    try:
        parsed = urlparse(url)
        return parsed.scheme == "https" and bool(parsed.hostname) and not parsed.username and not parsed.password
    except ValueError:
        return False

def audit(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    try:
        packet = load_json(root / PACKET)
        shortlist = load_json(root / SHORTLIST)
        tasks_data = load_json(root / TASKS)
        tasks_rows = tasks_data.get("tasks")
        shortlist_rows = shortlist.get("entries")
        if not isinstance(tasks_rows, list) or not isinstance(shortlist_rows, list):
            return ["shortlist entries and review tasks must be arrays"]
        task_by_id = {row.get("task_id"): row for row in tasks_rows if isinstance(row, dict)}
        shortlist_by_key = {(row.get("level"), row.get("word")): row for row in shortlist_rows if isinstance(row, dict)}
        note_text = (root / NOTE).read_text(encoding="utf-8")
        source_path = root / SOURCE_BATCH
        if not source_path.is_file():
            return ["pinned source batch is missing"]
    except (OSError, ValueError, TypeError, json.JSONDecodeError) as exc:
        return [f"cannot load research packet or pinned inputs: {exc}"]

    if packet.get("schema_version") != 1 or packet.get("project") != "Burmese English Academy CEFR 1000":
        errors.append("unexpected packet schema or project")
    if packet.get("branch") != "cefr-5000-bilingual-qa-staging":
        errors.append("packet branch scope mismatch")
    if packet.get("status") != "AUTHOR_SIDE_RESEARCH_ONLY_NOT_APPROVAL" or packet.get("author_side_only") is not True:
        errors.append("packet must remain explicitly author-side research")
    if packet.get("independent_review") is not False or packet.get("approval") is not False:
        errors.append("author-side packet cannot claim independent review or approval")
    observed = packet.get("observed_on")
    if observed != "2026-11-30":
        errors.append("unexpected or missing observation date")
    for key, rel in (("shortlist_blob_sha", SHORTLIST), ("source_batch_blob_sha", SOURCE_BATCH)):
        try:
            actual = git_blob_sha(root / rel)
        except OSError:
            actual = ""
        if packet.get(key) != actual:
            errors.append(f"{key} does not match the actual pinned file blob")
    # Preserve the historical task-file SHA in the packet and pin the current
    # review-task queue separately after the append-only evidence update.
    if packet.get("review_tasks_blob_sha") != HISTORICAL_TASKS_SHA:
        errors.append("historical review-task snapshot SHA mismatch")
    if git_blob_sha(root / TASKS) != CURRENT_TASKS_SHA:
        errors.append("review_tasks_blob_sha does not match actual pinned file blob")
    if tasks_data.get("source_shortlist_blob_sha") != git_blob_sha(root / SHORTLIST):
        errors.append("review-task inventory is not bound to the frozen shortlist blob")
    if not isinstance(packet.get("methodology_sources"), list) or not packet["methodology_sources"]:
        errors.append("Oxford CEFR methodology URLs are missing")
    else:
        for source in packet["methodology_sources"]:
            if not valid_https(source.get("url")) or source.get("observed_on") != observed:
                errors.append("invalid Oxford methodology source URL or observation date")
    rows = packet.get("entries")
    if not isinstance(rows, list) or len(rows) != 4:
        return errors + ["exactly four research rows are required"]
    seen: set[str] = set()
    for row in rows:
        if not isinstance(row, dict):
            errors.append("research row is not an object")
            continue
        task_id = row.get("task_id")
        if task_id in seen:
            errors.append(f"duplicate research task: {task_id}")
            continue
        seen.add(task_id)
        expected = EXPECTED.get(task_id)
        if expected is None:
            errors.append(f"unexpected task ID: {task_id}")
            continue
        word, pos, disposition = expected
        if (row.get("headword"), row.get("part_of_speech"), row.get("level"), row.get("cefr_disposition")) != (word, pos, "C1", disposition):
            errors.append(f"{task_id}: headword/POS/level/disposition mismatch")
        task = task_by_id.get(task_id)
        entry = shortlist_by_key.get(("C1", word))
        if not isinstance(task, dict) or not isinstance(entry, dict):
            errors.append(f"{task_id}: task or frozen shortlist entry missing")
            continue
        for field in ("headword", "part_of_speech", "source_path", "source_index", "source_blob_sha"):
            expected_value = {"headword": word, "part_of_speech": pos}.get(field, entry.get(field))
            if task.get(field) != expected_value:
                errors.append(f"{task_id}: task {field} differs from frozen shortlist")
        if row.get("source_path") != entry.get("source_path") or row.get("source_index") != entry.get("source_index") or row.get("source_blob_sha") != entry.get("source_blob_sha"):
            errors.append(f"{task_id}: research provenance differs from shortlist")
        for field in ("english_definition", "burmese_meaning", "example_sentence"):
            if row.get(field) != entry.get(field):
                errors.append(f"{task_id}: copied {field} differs from the frozen first-pass entry")
        if entry.get("editorial_hold") is not True or any(entry.get(flag) is not False for flag in REVIEW_FLAGS):
            errors.append(f"{task_id}: shortlist hold/review flags were altered")
        if entry.get("status") != "PROVISIONAL_SHORTLIST_INDEPENDENT_REVIEW_PENDING":
            errors.append(f"{task_id}: shortlist status is no longer provisional")
        if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False:
            errors.append(f"{task_id}: independent review task is no longer pending")
        if any(task.get(field) != "PENDING" for field in TASK_REVIEW_FIELDS):
            errors.append(f"{task_id}: review dimension status was altered")
        if task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None:
            errors.append(f"{task_id}: reviewer identity/signature must remain unset")
        sources = row.get("source_evidence")
        if not isinstance(sources, list) or not sources:
            errors.append(f"{task_id}: source evidence list is missing")
            continue
        topic_c2 = False
        publisher_exact_level = False
        for source in sources:
            if not isinstance(source, dict):
                errors.append(f"{task_id}: malformed source record")
                continue
            if not valid_https(source.get("url")) or source.get("observed_on") != observed:
                errors.append(f"{task_id}: invalid source URL or observation date")
            if source.get("exact_headword") != word or source.get("exact_part_of_speech") != pos:
                errors.append(f"{task_id}: source headword/POS does not match the reviewed task")
            role = source.get("source_role")
            if source.get("publisher_source") is True and source.get("cefr_label") == "C1":
                publisher_exact_level = True
            if role == "OXFORD_TOPIC_CEFR":
                if source.get("publisher") != "Oxford Topic Dictionaries" and not str(source.get("publisher", "")).startswith("Oxford Topic Dictionaries"):
                    errors.append(f"{task_id}: topic-level CEFR source is not identified as Oxford Topic Dictionaries")
                if source.get("cefr_scope") != "TOPIC_DICTIONARY_WORD_LEVEL":
                    errors.append(f"{task_id}: Oxford topic CEFR scope is not word-level")
                if source.get("cefr_label") == "C2":
                    topic_c2 = True
                else:
                    errors.append(f"{task_id}: expected exact-word Oxford topic C2 signal missing")
            elif role == "PUBLISHER_DICTIONARY_ENTRY":
                if source.get("publisher_source") is not True or source.get("cefr_label") is not None:
                    errors.append(f"{task_id}: dictionary sense evidence is misclassified as a CEFR label")
            elif role == "SECONDARY_CURATED_LEVEL_LIST":
                if source.get("publisher_source") is not False:
                    errors.append(f"{task_id}: secondary list must not be represented as publisher evidence")
            else:
                errors.append(f"{task_id}: unrecognized source role")
        if disposition == "CONFLICT_C1_VS_C2" and not topic_c2:
            errors.append(f"{task_id}: C2 conflict has no exact-word Oxford topic evidence")
        if disposition == "UNSUBSTANTIATED_C1" and publisher_exact_level:
            errors.append(f"{task_id}: unsupported C1 row has publisher CEFR evidence")
        related = row.get("related_form_evidence")
        if word == "adulation":
            if not isinstance(related, dict) or related.get("headword") == word or related.get("part_of_speech") == pos or related.get("transfer_allowed") is not False:
                errors.append("adulation: related adjective evidence must remain POS/headword-separated and non-transferable")
        elif related is not None:
            errors.append(f"{task_id}: unexpected derivative evidence")
        notes = row.get("editorial_notes")
        if not isinstance(notes, dict) or notes.get("myanmar_review") != "PENDING_INDEPENDENT_FLUENT_REVIEW" or notes.get("example_review") != "PENDING_INDEPENDENT_REVIEW":
            errors.append(f"{task_id}: editorial suggestions cannot be marked independently reviewed")
        if row.get("editorial_hold") is not True or row.get("independent_review_pending") is not True or row.get("independent_approval") is not False:
            errors.append(f"{task_id}: research row must remain held and unapproved")
        if task_id not in note_text:
            errors.append(f"{task_id}: human-readable note does not reference task")
        for source in sources:
            if source.get("url") not in note_text:
                errors.append(f"{task_id}: source URL is absent from the human-readable note")
    if seen != set(EXPECTED):
        errors.append("research packet does not cover the four expected C1 tasks exactly")
    return errors

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    errors = audit(args.root.resolve())
    if errors:
        for error in errors:
            print("FAIL:", error)
        print(f"BLOCKED: {len(errors)} C1 source-research packet check(s); no approval inferred")
        return 1
    print("PASS: four C1 source records bind to exact held shortlist/tasks, source batch blobs and URLs; two Oxford C2 conflicts and two unsubstantiated C1 placements; 0 independent approvals.")
    print("READ-ONLY: no shortlist, task, review, audio, device, hosting or release fields changed.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
