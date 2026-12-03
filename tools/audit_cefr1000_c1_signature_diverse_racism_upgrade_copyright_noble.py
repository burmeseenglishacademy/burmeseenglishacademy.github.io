#!/usr/bin/env python3
"""Read-only audit of one dated CEFR-1000 C1 publisher-evidence packet.

This validates source metadata and frozen-task bindings only. It cannot approve
language, Myanmar translations, examples, CEFR placement, or release readiness.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

SHORTLIST_SHA = "475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA = "d9b5dc04b3632ee263a6332b53f9c0d7b5990726"
CURRENT_TASKS_SHA = "b69eb17ce4bef363c774024439c2e2f928e68500"
PACKET_PATH = "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-SIGNATURE-DIVERSE-RACISM-UPGRADE-COPYRIGHT-NOBLE.json"
EXPECTED = {
    "CEFR1000-C1-0804": (3, "signature", "noun", "C1"),
    "CEFR1000-C1-0809": (8, "diverse", "adjective", "C1"),
    "CEFR1000-C1-0803": (2, "racism", "noun", "C1"),
    "CEFR1000-C1-0823": (22, "upgrade", "verb", "C1"),
    "CEFR1000-C1-0808": (7, "copyright", "noun", "C1"),
    "CEFR1000-C1-0819": (18, "noble", "adjective", "C1"),
}
LEVELS = {"A1", "A2", "B1", "B2", "C1", "C2"}
PUBLISHERS = {
    "Cambridge University Press": "cambridge.org",
    "Oxford University Press": "oxfordlearnersdictionaries.com",
}
DIRECT_STATES = {"HTTP_200", "HTTP_403", "NOT_ATTEMPTED"}
RETRIEVAL = {"search_indexed_extract", "direct_page_open"}
EVIDENCE_KINDS = {
    "dictionary_entry_cefr", "oxford_topic_tag", "oxford_wordlist", "definition_only"
}
SENSE_RELATIONS = {"exact", "headword_pos_only", "related_pos_only"}


def _valid_observed_date(value: object) -> bool:
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        return False
    try:
        parsed = date.fromisoformat(value)
        return parsed.isoformat() == value and parsed <= date.today()
    except ValueError:
        return False


def _load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def audit_data(packet: dict, shortlist: dict, tasks: dict) -> list[str]:
    errors: list[str] = []
    if packet.get("schema") != 1:
        errors.append("packet schema must be 1")
    if packet.get("project") != "BEA user-approved CEFR-1000 A1-C1":
        errors.append("packet scope/project mismatch")
    if packet.get("batch_id") != "C1-POS-SENSE-LEVEL-CHALLENGE-2026-12-01":
        errors.append("unexpected packet batch id")
    if packet.get("observed_on") != "2026-12-01" or not _valid_observed_date(packet.get("observed_on")):
        errors.append("packet observation date invalid")
    if packet.get("frozen_shortlist_blob_sha") != SHORTLIST_SHA:
        errors.append("frozen shortlist blob SHA mismatch")
    if packet.get("frozen_review_tasks_blob_sha") != TASKS_SHA:
        errors.append("frozen review-task blob SHA mismatch")
    if packet.get("approval_state") != "NO_REVIEW_OR_APPROVAL_CREATED":
        errors.append("packet must explicitly record that no review/approval was created")
    if packet.get("release_state") != "EDITORIAL_HOLD_ALL_1000":
        errors.append("packet must preserve the 1,000-entry editorial hold")
    if "author-side" not in str(packet.get("scope", "")).lower():
        errors.append("packet scope must identify author-side research only")

    entries = shortlist.get("entries")
    task_rows = tasks.get("tasks")
    if not isinstance(entries, list) or len(entries) != 1000:
        return errors + ["frozen shortlist must contain exactly 1000 entries"]
    if not isinstance(task_rows, list) or len(task_rows) != 1000:
        return errors + ["independent review task file must contain exactly 1000 tasks"]
    # Packet shortlist_index is zero-based within the C1 200-entry slice, not
    # the global 1,000-entry array. Resolve against that level-specific slice.
    c1_entries = [row for row in entries if isinstance(row, dict) and row.get("level") == "C1"]
    if len(c1_entries) != 200:
        return errors + ["frozen C1 shortlist slice must contain exactly 200 entries"]

    by_task = {row.get("task_id"): row for row in task_rows if isinstance(row, dict)}
    records = packet.get("records")
    if not isinstance(records, list) or len(records) != len(EXPECTED):
        return errors + [f"packet must contain exactly {len(EXPECTED)} records"]

    seen_ids: set[str] = set()
    seen_words: set[str] = set()
    for record in records:
        if not isinstance(record, dict):
            errors.append("record must be an object")
            continue
        task_id = record.get("task_id")
        if task_id not in EXPECTED:
            errors.append(f"unexpected task id: {task_id}")
            continue
        if task_id in seen_ids:
            errors.append(f"duplicate task id: {task_id}")
        seen_ids.add(task_id)
        expected_index, expected_word, expected_pos, expected_level = EXPECTED[task_id]
        if record.get("shortlist_index") != expected_index:
            errors.append(f"{task_id}: shortlist index mismatch")
            continue
        if record.get("headword") != expected_word:
            errors.append(f"{task_id}: headword mismatch")
        if record.get("part_of_speech") != expected_pos:
            errors.append(f"{task_id}: part of speech mismatch")
        if record.get("provisional_level") != expected_level:
            errors.append(f"{task_id}: provisional level mismatch")
        if expected_word in seen_words:
            errors.append(f"duplicate headword in packet: {expected_word}")
        seen_words.add(expected_word)

        entry = c1_entries[expected_index]
        if (entry.get("word"), entry.get("part_of_speech"), entry.get("level")) != (
            expected_word, expected_pos, expected_level
        ):
            errors.append(f"{task_id}: frozen shortlist binding mismatch")
        if entry.get("editorial_hold") is not True:
            errors.append(f"{task_id}: editorial hold removed")
        for flag in ("reviewed_english", "reviewed_burmese", "reviewed_example",
                     "reviewed_level", "reviewed_pronunciation", "release_approved"):
            if entry.get(flag) is not False:
                errors.append(f"{task_id}: frozen shortlist flag {flag} must remain false")
        if record.get("editorial_triage", {}).get("frozen_example") != entry.get("example_sentence"):
            errors.append(f"{task_id}: editorial triage example is not the frozen example")

        task = by_task.get(task_id)
        if not isinstance(task, dict):
            errors.append(f"{task_id}: independent review task missing")
        else:
            if (task.get("headword"), task.get("part_of_speech"), task.get("level")) != (
                expected_word, expected_pos, expected_level
            ):
                errors.append(f"{task_id}: review task binding mismatch")
            if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False:
                errors.append(f"{task_id}: review task must remain pending and unapproved")
            if task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None:
                errors.append(f"{task_id}: reviewer identity/signature must remain unset")
            for field in ("english_definition_review", "myanmar_meaning_review",
                          "original_example_review", "exact_sense_cefr_review",
                          "pronunciation_review"):
                if task.get(field) != "PENDING":
                    errors.append(f"{task_id}: {field} must remain PENDING")

        triage = record.get("editorial_triage")
        if not isinstance(triage, dict) or triage.get("status") != "EDITORIAL_TRIAGE_ONLY_NOT_APPROVED":
            errors.append(f"{task_id}: editorial triage must not be represented as approval")
        elif not all(isinstance(triage.get(k), str) and triage[k].strip()
                      for k in ("english_definition", "myanmar_note", "frozen_example",
                                "example_grammar", "optional_example_for_review")):
            errors.append(f"{task_id}: incomplete English/Myanmar/example triage")
        if not isinstance(record.get("disposition"), str) or not record["disposition"].strip():
            errors.append(f"{task_id}: missing editorial disposition")

        sources = record.get("sources")
        if not isinstance(sources, list) or len(sources) < 2:
            errors.append(f"{task_id}: at least two source records required")
            continue
        for source in sources:
            if not isinstance(source, dict):
                errors.append(f"{task_id}: source must be an object")
                continue
            publisher = source.get("publisher")
            expected_host = PUBLISHERS.get(publisher)
            parsed = urlparse(source.get("url", ""))
            if not expected_host or parsed.scheme != "https" or not parsed.hostname or not (
                parsed.hostname == expected_host or parsed.hostname.endswith("." + expected_host)
            ):
                errors.append(f"{task_id}: untrusted or invalid publisher URL")
            if not _valid_observed_date(source.get("observed_on")):
                errors.append(f"{task_id}: source observation date invalid")
            if source.get("retrieval_method") not in RETRIEVAL:
                errors.append(f"{task_id}: unknown retrieval method")
            if source.get("direct_open_status") not in DIRECT_STATES:
                errors.append(f"{task_id}: unknown direct-open status")
            if source.get("evidence_kind") not in EVIDENCE_KINDS:
                errors.append(f"{task_id}: unknown evidence kind")
            if source.get("sense_relation") not in SENSE_RELATIONS:
                errors.append(f"{task_id}: unknown POS/sense relation")
            if source.get("cefr_label") not in LEVELS | {None}:
                errors.append(f"{task_id}: invalid CEFR label")
            if not isinstance(source.get("claim"), str) or not source["claim"].strip():
                errors.append(f"{task_id}: source claim missing")
            if source.get("direct_open_status") == "HTTP_200":
                line_range = source.get("line_range")
                if not (isinstance(line_range, list) and len(line_range) == 2
                        and all(isinstance(x, int) and x > 0 for x in line_range)
                        and line_range[0] <= line_range[1]):
                    errors.append(f"{task_id}: HTTP 200 source needs a valid inspected line range")
            elif source.get("line_range") is not None:
                errors.append(f"{task_id}: line range cannot be claimed without HTTP 200 inspection")
            if source.get("sense_relation") == "related_pos_only" and source.get("cefr_label") is None:
                errors.append(f"{task_id}: related-POS contrast should retain its observed label")

            # Guard the known copyright noun/adjective trap against silent POS transfer.
            if (expected_word == "copyright"
                    and parsed.hostname
                    and parsed.hostname.endswith("oxfordlearnersdictionaries.com")
                    and source.get("cefr_label") == "C1"
                    and source.get("sense_relation") != "related_pos_only"):
                errors.append("copyright: Oxford C1 adjective tag must not be transferred to the noun")

    if seen_ids != set(EXPECTED):
        errors.append("packet task ID set does not match the six pinned records")
    methodology = packet.get("methodology_caveat")
    if not isinstance(methodology, dict) or methodology.get("url") != (
        "https://www.oxfordlearnersdictionaries.com/about/wordlists/cefr"
    ) or methodology.get("observed_on") != "2026-12-01":
        errors.append("Oxford CEFR methodology caveat/source missing")
    return errors


def git_blob_sha(path: Path) -> str:
    raw = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()


def audit(root: Path) -> list[str]:
    try:
        packet = _load_json(root / PACKET_PATH)
        shortlist = _load_json(root / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json")
        tasks = _load_json(root / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json")
    except (OSError, ValueError) as exc:
        return [f"unreadable evidence inputs: {exc}"]
    errors = audit_data(packet, shortlist, tasks)
    if git_blob_sha(root / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json") != CURRENT_TASKS_SHA:
        errors.append("current review-task queue blob SHA mismatch")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    errors = audit(args.root.resolve())
    if errors:
        for error in errors:
            print("C1 EVIDENCE BLOCKED:", error)
        print(f"C1 EVIDENCE BLOCKED: {len(errors)} integrity issue(s); no review or approval inferred.")
        return 1
    print("C1 evidence packet integrity passed: 6 held records; author-side sources only; no approval inferred.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
