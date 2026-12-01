#!/usr/bin/env python3
"""Read-only provenance audit for four C1 exact-sense leads without visible CEFR labels.

This checks source/task binding and fail-closed editorial holds. It never grants
independent review, CEFR approval, audio signoff or release permission.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
PACKET = "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-FOUR-UNLABELLED-CEFR-TRIAGE.json"
NOTE = "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-FOUR-UNLABELLED-CEFR-TRIAGE.md"
SHORTLIST = "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS = "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
HISTORICAL_TASKS_SHA = "d9b5dc04b3632ee263a6332b53f9c0d7b5990726"
CURRENT_TASKS_SHA = "83f03b8586f633df3a7252695d97b05ad354e47e"

EXPECTED = {
    "CEFR1000-C1-0933": {
        "word": "circumspect", "pos": "adjective",
        "sources": {
            "https://dictionary.cambridge.org/dictionary/english/circumspect": ("Cambridge University Press & Assessment", "turn283323search2", "turn611796view2"),
            "https://www.oxfordlearnersdictionaries.com/definition/english/circumspect": ("Oxford University Press — Oxford Learner's Dictionaries", "turn317354search0", "turn611796view5"),
        },
    },
    "CEFR1000-C1-0984": {
        "word": "equanimity", "pos": "noun",
        "sources": {
            "https://dictionary.cambridge.org/dictionary/english/equanimity": ("Cambridge University Press & Assessment", "turn713824search1", "turn611796view3"),
            "https://www.oxfordlearnersdictionaries.com/us/definition/english/equanimity": ("Oxford University Press — Oxford Learner's Dictionaries", "turn317354search1", "turn611796view6"),
        },
    },
    "CEFR1000-C1-0963": {
        "word": "tenacious", "pos": "adjective",
        "sources": {
            "https://dictionary.cambridge.org/dictionary/english/tenacious": ("Cambridge University Press & Assessment", "turn283323search3", "turn611796view4"),
            "https://www.oxfordlearnersdictionaries.com/us/definition/english/tenacious": ("Oxford University Press — Oxford Learner's Dictionaries", "turn317354search3", "turn611796view7"),
        },
    },
    "CEFR1000-C1-0964": {
        "word": "ubiquitous", "pos": "adjective",
        "sources": {
            "https://dictionary.cambridge.org/dictionary/learner-english/ubiquitous": ("Cambridge University Press & Assessment", "turn699370search3", "turn752643view0"),
            "https://www.oxfordlearnersdictionaries.com/us/definition/english/ubiquitous": ("Oxford University Press — Oxford Learner's Dictionaries", "turn317354search4", "turn611796view8"),
        },
    },
}
REVIEW_FLAGS = ("reviewed_english", "reviewed_burmese", "reviewed_example", "reviewed_level", "reviewed_pronunciation", "release_approved")
TASK_REVIEW_FIELDS = ("english_definition_review", "myanmar_meaning_review", "original_example_review", "exact_sense_cefr_review", "pronunciation_review")


def git_blob_sha(path: Path) -> str:
    raw = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + bytes([0]) + raw).hexdigest()


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def audit(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    try:
        packet = load_json(root / PACKET)
        shortlist = load_json(root / SHORTLIST)
        tasks_data = load_json(root / TASKS)
        note = (root / NOTE).read_text(encoding="utf-8")
    except (OSError, ValueError, TypeError, json.JSONDecodeError) as exc:
        return [f"cannot load packet or frozen inputs: {exc}"]

    if packet.get("schema_version") != 1 or packet.get("project") != "Burmese English Academy CEFR 1000":
        errors.append("unexpected packet schema or project")
    if packet.get("branch") != "cefr-5000-bilingual-qa-staging":
        errors.append("packet branch scope mismatch")
    if packet.get("status") != "AUTHOR_SIDE_RESEARCH_ONLY_NOT_APPROVAL" or packet.get("author_side_only") is not True:
        errors.append("packet must remain author-side research only")
    if packet.get("independent_review") is not False or packet.get("approval") is not False:
        errors.append("packet cannot claim independent review or approval")
    if packet.get("observed_on") != "2026-12-01":
        errors.append("unexpected or missing observation date")

    for key, path in (("shortlist_blob_sha", SHORTLIST),):
        try:
            actual = git_blob_sha(root / path)
        except OSError:
            actual = ""
        if packet.get(key) != actual:
            errors.append(f"{key} does not match actual frozen file blob")
    if packet.get("review_tasks_blob_sha") != HISTORICAL_TASKS_SHA:
        errors.append("historical review-task snapshot SHA mismatch")
    if git_blob_sha(root / TASKS) != CURRENT_TASKS_SHA:
        errors.append("review_tasks_blob_sha does not match actual frozen file blob")
    if tasks_data.get("source_shortlist_blob_sha") != git_blob_sha(root / SHORTLIST):
        errors.append("review-task inventory is not bound to the frozen shortlist")

    methods = packet.get("methodology_sources")
    if not isinstance(methods, list) or not any(
        isinstance(m, dict)
        and m.get("url") == "https://www.oxfordlearnersdictionaries.com/about/wordlists/cefr"
        and m.get("observed_on") == packet.get("observed_on")
        and m.get("source_search_result_ref") == "turn713824search5"
        and m.get("direct_open_attempt_ref") == "turn611796view9"
        and m.get("direct_open_status") == "HTTP_403_FORBIDDEN"
        for m in methods
    ):
        errors.append("dated Oxford CEFR methodology source and access limitation are missing")

    task_rows = tasks_data.get("tasks")
    shortlist_rows = shortlist.get("entries")
    if not isinstance(task_rows, list) or not isinstance(shortlist_rows, list):
        return errors + ["shortlist entries and review tasks must be arrays"]
    task_by_id = {r.get("task_id"): r for r in task_rows if isinstance(r, dict)}
    shortlist_by_key = {(r.get("level"), r.get("word")): r for r in shortlist_rows if isinstance(r, dict)}
    rows = packet.get("entries")
    if not isinstance(rows, list) or len(rows) != 4:
        return errors + ["exactly four C1 research rows are required"]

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
        spec = EXPECTED.get(task_id)
        if spec is None:
            errors.append(f"unexpected task ID: {task_id}")
            continue
        word, pos = spec["word"], spec["pos"]
        if (row.get("headword"), row.get("level"), row.get("part_of_speech"), row.get("cefr_disposition")) != (
            word, "C1", pos, "UNSUBSTANTIATED_C1_NO_VISIBLE_PUBLISHER_CEFR_LABEL"
        ):
            errors.append(f"{task_id}: headword/POS/level/disposition mismatch")

        task = task_by_id.get(task_id)
        entry = shortlist_by_key.get(("C1", word))
        if not isinstance(task, dict) or not isinstance(entry, dict):
            errors.append(f"{task_id}: frozen shortlist entry or review task missing")
            continue
        if sum(1 for r in shortlist_rows if isinstance(r, dict) and str(r.get("word", "")).strip().casefold() == word.casefold()) != 1:
            errors.append(f"{task_id}: same-headword cross-level uniqueness check failed")
        for field in ("source_path", "source_index", "source_blob_sha"):
            if row.get(field) != entry.get(field) or task.get(field) != entry.get(field):
                errors.append(f"{task_id}: {field} differs from frozen shortlist")
        if task.get("headword") != word or task.get("level") != "C1" or task.get("part_of_speech") != pos:
            errors.append(f"{task_id}: task identity does not match exact headword/POS")
        expected_snapshot = {
            "english_definition": entry.get("english_definition"),
            "burmese_meaning": entry.get("burmese_meaning"),
            "example_sentence": entry.get("example_sentence"),
        }
        if row.get("shortlist_snapshot") != expected_snapshot:
            errors.append(f"{task_id}: frozen English/Myanmar/example snapshot mismatch")
        if entry.get("editorial_hold") is not True or any(entry.get(flag) is not False for flag in REVIEW_FLAGS):
            errors.append(f"{task_id}: shortlist editorial hold/review flags changed")
        if entry.get("status") != "PROVISIONAL_SHORTLIST_INDEPENDENT_REVIEW_PENDING":
            errors.append(f"{task_id}: shortlist is no longer provisional")
        if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False:
            errors.append(f"{task_id}: review task is no longer pending")
        if any(task.get(field) != "PENDING" for field in TASK_REVIEW_FIELDS):
            errors.append(f"{task_id}: a review dimension was changed")
        if task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None or task.get("reviewer_assigned") is not None:
            errors.append(f"{task_id}: reviewer identity, assignment or signature must remain unset")
        expected_task_urls = (
            [
                "https://dictionary.cambridge.org/us/dictionary/learner-english/ubiquitous",
                "https://www.oxfordlearnersdictionaries.com/definition/english/ubiquitous",
                "https://dictionary.cambridge.org/dictionary/english-chinese-simplified/ubiquitously",
            ]
            if task_id == "CEFR1000-C1-0964" else []
        )
        expected_task_date = "2026-12-01" if task_id == "CEFR1000-C1-0964" else None
        if task.get("source_evidence_urls") != expected_task_urls or task.get("source_observed_on") != expected_task_date:
            errors.append(f"{task_id}: frozen task-level source fields differ from their pre-existing dated evidence")
        if row.get("editorial_hold") is not True or row.get("independent_review_pending") is not True or row.get("independent_approval") is not False:
            errors.append(f"{task_id}: research row must remain held and unapproved")

        sources = row.get("source_evidence")
        expected_sources = spec["sources"]
        if not isinstance(sources, list) or len(sources) != 2:
            errors.append(f"{task_id}: exactly two publisher source records are required")
            continue
        seen_urls: set[str] = set()
        for source in sources:
            if not isinstance(source, dict):
                errors.append(f"{task_id}: malformed source record")
                continue
            url = source.get("url")
            if url in seen_urls:
                errors.append(f"{task_id}: duplicate source URL")
                continue
            seen_urls.add(url)
            expected_source = expected_sources.get(url)
            if expected_source is None:
                errors.append(f"{task_id}: unexpected publisher URL")
                continue
            publisher, search_ref, open_ref = expected_source
            parsed = urlparse(url)
            if parsed.scheme != "https" or parsed.hostname not in {"dictionary.cambridge.org", "www.oxfordlearnersdictionaries.com"}:
                errors.append(f"{task_id}: publisher host is not allowlisted")
            if source.get("publisher") != publisher or source.get("source_role") != "PUBLISHER_DICTIONARY_ENTRY":
                errors.append(f"{task_id}: publisher/source-role mismatch")
            if source.get("exact_headword") != word or source.get("surface_form") != word or source.get("exact_part_of_speech") != pos:
                errors.append(f"{task_id}: source exact headword/POS mismatch")
            if source.get("source_search_result_ref") != search_ref or source.get("direct_open_attempt_ref") != open_ref:
                errors.append(f"{task_id}: source search/open provenance reference mismatch")
            if source.get("cefr_label") is not None or source.get("cefr_scope") != "EXACT_SENSE_ONLY_NO_VISIBLE_CEFR_LABEL":
                errors.append(f"{task_id}: a CEFR label was invented or its missing status misrepresented")
            if source.get("observed_on") != packet.get("observed_on") or source.get("retrieval_method") != "WEB_SEARCH_RESULT_EXTRACT":
                errors.append(f"{task_id}: source date/retrieval method mismatch")
            if source.get("direct_page_opened") is not False or source.get("direct_open_status") != "HTTP_403_FORBIDDEN" or source.get("publisher_source") is not True:
                errors.append(f"{task_id}: publisher access limitation/status misrepresented")
            if not isinstance(source.get("sense_or_level_note"), str) or len(source.get("sense_or_level_note", "").strip()) < 30:
                errors.append(f"{task_id}: exact-sense observation note missing")
            if url not in note or task_id not in note:
                errors.append(f"{task_id}: source URL/task ID absent from human-readable note")
        if seen_urls != set(expected_sources):
            errors.append(f"{task_id}: required publisher sources are incomplete")

        wn = row.get("wordnet_and_named_entity_provenance")
        if not isinstance(wn, dict) or wn.get("wordnet_version") is not None or wn.get("wordnet_synset_id") is not None or wn.get("wordnet_derived_cefr") is not False:
            errors.append(f"{task_id}: WordNet must not supply a CEFR label")
        if not row.get("reviewer_task") or "independent human reviewer" not in row.get("reviewer_task", "").lower():
            errors.append(f"{task_id}: independent human review handoff is missing")
        if not row.get("english_example_triage") or not row.get("myanmar_editorial_triage_unapproved"):
            errors.append(f"{task_id}: English/example or Myanmar editorial triage is missing")

    if seen != set(EXPECTED):
        errors.append("research packet does not cover the four expected C1 tasks exactly")
    for phrase in ("not direct-page verification", "not independent signoff", "HTTP 403", "STAGING ONLY", "does not establish that any of these four headwords appears in Oxford 5000"):
        if phrase.lower() not in note.lower():
            errors.append(f"human-readable note must retain disclaimer: {phrase}")
    if packet.get("summary") != {
        "entries": 4, "publisher_dictionary_extracts": 8,
        "explicit_word_level_cefr_labels": 0, "direct_publisher_page_inspections": 0,
        "independent_approvals": 0
    }:
        errors.append("packet summary must report four entries, eight extracts and zero CEFR/approval/direct inspections")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    errors = audit(args.root.resolve())
    if errors:
        for error in errors:
            print("FAIL:", error)
        print(f"BLOCKED: {len(errors)} C1 research packet check(s); no approval inferred")
        return 1
    print("PASS: four held C1 exact-sense records bind to eight dated publisher extracts; no visible CEFR labels; 0 independent approvals.")
    print("AUTHOR-SIDE ONLY: all shortlist/task review flags remain unchanged; release remains blocked.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
