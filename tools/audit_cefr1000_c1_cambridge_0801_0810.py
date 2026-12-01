#!/usr/bin/env python3
"""Read-only audit for ten C1 Cambridge exact-sense and CEFR triage records."""
from __future__ import annotations
import argparse
import hashlib
import json
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
PACKET = "draft/CEFR-1000-EVIDENCE-2026-11-30-C1-CAMBRIDGE-0801-0810-LEVEL-CONFLICTS.json"
NOTE = "draft/CEFR-1000-EVIDENCE-2026-11-30-C1-CAMBRIDGE-0801-0810-LEVEL-CONFLICTS.md"
SHORTLIST = "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS = "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
HISTORICAL_TASKS_SHA = "d9b5dc04b3632ee263a6332b53f9c0d7b5990726"
CURRENT_TASKS_SHA = "83f03b8586f633df3a7252695d97b05ad354e47e"
SOURCE_BATCH = "draft/A2-C1-EDITORIAL-STARTER.json"
EXPECTED = {
    "CEFR1000-C1-0801": ("tribute", "noun", "CONFLICT_C1_VS_C2", "C2", "EXACT_SENSE_WORD_LEVEL"),
    "CEFR1000-C1-0802": ("trigger", "verb", "UNSUBSTANTIATED_C1_NO_EXACT_LEVEL_LABEL", None, "EXACT_SENSE_ONLY_NO_LEVEL_MARKER"),
    "CEFR1000-C1-0803": ("racism", "noun", "CONFLICT_C1_VS_B2", "B2", "EXACT_SENSE_WORD_LEVEL"),
    "CEFR1000-C1-0804": ("signature", "noun", "CONFLICT_C1_VS_B1", "B1", "EXACT_SENSE_WORD_LEVEL"),
    "CEFR1000-C1-0805": ("abortion", "noun", "SUPPORTED_C1_EXACT_SENSE", "C1", "EXACT_SENSE_WORD_LEVEL"),
    "CEFR1000-C1-0806": ("consistently", "adverb", "CONFLICT_C1_VS_C2", "C2", "EXACT_SENSE_WORD_LEVEL"),
    "CEFR1000-C1-0807": ("conversion", "noun", "CONFLICT_C1_VS_C2", "C2", "EXACT_SENSE_WORD_LEVEL"),
    "CEFR1000-C1-0808": ("copyright", "noun", "UNSUBSTANTIATED_C1_NO_EXACT_LEVEL_LABEL", None, "EXACT_SENSE_ONLY_NO_LEVEL_MARKER"),
    "CEFR1000-C1-0809": ("diverse", "adjective", "CONFLICT_C1_VS_B2", "B2", "EXACT_SENSE_WORD_LEVEL"),
    "CEFR1000-C1-0810": ("exclusively", "adverb", "SUPPORTED_C1_EXACT_SENSE", "C1", "EXACT_SENSE_WORD_LEVEL"),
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
        task_data = load_json(root / TASKS)
        tasks_rows = task_data.get("tasks")
        shortlist_rows = shortlist.get("entries")
        if not isinstance(tasks_rows, list) or not isinstance(shortlist_rows, list):
            return ["shortlist entries and review tasks must be arrays"]
        task_by_id = {r.get("task_id"): r for r in tasks_rows if isinstance(r, dict)}
        shortlist_by_key = {(r.get("level"), r.get("word")): r for r in shortlist_rows if isinstance(r, dict)}
        note_text = (root / NOTE).read_text(encoding="utf-8")
        if not (root / SOURCE_BATCH).is_file():
            return ["pinned source batch is missing"]
    except (OSError, ValueError, TypeError, json.JSONDecodeError) as exc:
        return [f"cannot load packet or pinned inputs: {exc}"]

    if packet.get("schema_version") != 1 or packet.get("project") != "Burmese English Academy CEFR 1000":
        errors.append("unexpected packet schema or project")
    if packet.get("branch") != "cefr-5000-bilingual-qa-staging":
        errors.append("packet branch scope mismatch")
    if packet.get("status") != "AUTHOR_SIDE_RESEARCH_ONLY_NOT_APPROVAL" or packet.get("author_side_only") is not True:
        errors.append("packet must remain author-side research")
    if packet.get("independent_review") is not False or packet.get("approval") is not False:
        errors.append("packet cannot claim independent review or approval")
    observed = packet.get("observed_on")
    if observed != "2026-11-30":
        errors.append("unexpected or missing observation date")
    for key, rel in (("shortlist_blob_sha", SHORTLIST),
                     ("source_batch_blob_sha", SOURCE_BATCH)):
        try:
            actual = git_blob_sha(root / rel)
        except OSError:
            actual = ""
        if packet.get(key) != actual:
            errors.append(f"{key} does not match actual pinned file blob")
    # The task queue is append-only; preserve its historical packet SHA, but
    # validate the referenced task identities and pending states below.
    if packet.get("review_tasks_blob_sha") != HISTORICAL_TASKS_SHA:
        errors.append("historical review-task snapshot SHA mismatch")
    if git_blob_sha(root / TASKS) != CURRENT_TASKS_SHA:
        errors.append("review_tasks_blob_sha does not match actual pinned file blob")
    if task_data.get("source_shortlist_blob_sha") != git_blob_sha(root / SHORTLIST):
        errors.append("review-task inventory is not bound to frozen shortlist blob")

    methods = packet.get("methodology_sources")
    if not isinstance(methods, list) or not methods:
        errors.append("Cambridge methodology URLs are missing")
    else:
        for source in methods:
            if not isinstance(source, dict) or not valid_https(source.get("url")) or source.get("observed_on") != observed:
                errors.append("invalid Cambridge methodology source or observation date")

    rows = packet.get("entries")
    if not isinstance(rows, list) or len(rows) != len(EXPECTED):
        return errors + ["exactly ten C1 research rows are required"]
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
        word, pos, disposition, label, scope = expected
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
        for field in ("source_path", "source_index", "source_blob_sha"):
            if row.get(field) != entry.get(field):
                errors.append(f"{task_id}: research {field} differs from shortlist provenance")
        for field in ("english_definition", "burmese_meaning", "example_sentence"):
            if row.get(field) != entry.get(field):
                errors.append(f"{task_id}: copied {field} differs from frozen first-pass entry")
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
        if not isinstance(sources, list) or len(sources) != 1 or not isinstance(sources[0], dict):
            errors.append(f"{task_id}: exactly one publisher dictionary source record is required")
            continue
        source = sources[0]
        if not valid_https(source.get("url")) or source.get("observed_on") != observed:
            errors.append(f"{task_id}: invalid source URL or observation date")
        if source.get("publisher") != "Cambridge Dictionary" or source.get("publisher_source") is not True:
            errors.append(f"{task_id}: source must be identified as Cambridge publisher evidence")
        if source.get("source_role") != "PUBLISHER_DICTIONARY_ENTRY":
            errors.append(f"{task_id}: wrong publisher source role")
        if source.get("exact_headword") != word or source.get("exact_part_of_speech") != pos:
            errors.append(f"{task_id}: source headword/POS does not match exact task")
        if source.get("cefr_label") != label or source.get("cefr_scope") != scope:
            errors.append(f"{task_id}: exact-sense CEFR label/scope mismatch")
        if source.get("direct_page_open_result") not in ("HTTP_403", "NOT_ATTEMPTED"):
            errors.append(f"{task_id}: unsupported direct-page retrieval status")
        if source.get("retrieval_method") != "WEB_SEARCH_INDEXED_RESULT":
            errors.append(f"{task_id}: retrieval provenance mismatch")
        if source.get("publisher_product") not in ("Cambridge Advanced Learner's Dictionary & Thesaurus", "Cambridge Learner's Dictionary"):
            errors.append(f"{task_id}: unexpected Cambridge dictionary product")
        if not isinstance(source.get("sense_or_level_note"), str) or not source["sense_or_level_note"].strip():
            errors.append(f"{task_id}: exact-sense note is missing")
        if source.get("url") not in note_text:
            errors.append(f"{task_id}: source URL is absent from human-readable note")
        if task_id not in note_text:
            errors.append(f"{task_id}: task ID is absent from human-readable note")

        notes = row.get("editorial_notes")
        if not isinstance(notes, dict):
            errors.append(f"{task_id}: editorial notes must be an object")
        else:
            if notes.get("myanmar_review") != "PENDING_INDEPENDENT_FLUENT_REVIEW" or notes.get("example_review") != "PENDING_INDEPENDENT_REVIEW":
                errors.append(f"{task_id}: editorial suggestions cannot be marked independently reviewed")
            if not isinstance(notes.get("myanmar_candidate"), str) or not notes["myanmar_candidate"].strip():
                errors.append(f"{task_id}: Myanmar editorial candidate is missing")
            if not isinstance(notes.get("example_note"), str) or not notes["example_note"].strip():
                errors.append(f"{task_id}: example grammar note is missing")
        if row.get("related_form_evidence") is not None:
            errors.append(f"{task_id}: unexpected derivative transfer evidence")
        if row.get("editorial_hold") is not True or row.get("independent_review_pending") is not True or row.get("independent_approval") is not False:
            errors.append(f"{task_id}: research row must remain held and unapproved")

    if seen != set(EXPECTED):
        errors.append("packet does not cover all ten expected C1 tasks exactly")
    return errors

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    errors = audit(args.root.resolve())
    if errors:
        for error in errors:
            print("FAIL:", error)
        print(f"BLOCKED: {len(errors)} C1 Cambridge source-packet check(s); no approval inferred")
        return 1
    print("PASS: ten C1 Cambridge exact-sense records bind to frozen shortlist/tasks/source batch; six explicit CEFR conflicts, two exact C1 labels and two unlabelled exact senses; 0 independent approvals.")
    print("READ-ONLY: no shortlist, task, review, audio, device, hosting or release fields changed.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
