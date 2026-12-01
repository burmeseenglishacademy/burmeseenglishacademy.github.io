#!/usr/bin/env python3
"""Fail-closed provenance audit for the C1 obfuscate author-side evidence packet."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKET = "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-OBFUSCATE-EXACT-SENSE-CEFR-TRIAGE.json"
NOTE = "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-OBFUSCATE-EXACT-SENSE-CEFR-TRIAGE.md"
SHORTLIST = "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS = "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
OBSERVED = "2026-12-01"
SHORTLIST_SHA = "475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA = "d9b5dc04b3632ee263a6332b53f9c0d7b5990726"
SOURCE_BLOB = "da7df62123acfac89a0acedad4652ec499c7ed3d"
TASK_ID = "CEFR1000-C1-0991"
WORD = "obfuscate"
POS = "verb"
FLAGS = ("reviewed_english", "reviewed_burmese", "reviewed_example", "reviewed_level",
         "reviewed_pronunciation", "release_approved")
PENDING_FIELDS = ("english_definition_review", "myanmar_meaning_review",
                  "original_example_review", "exact_sense_cefr_review",
                  "pronunciation_review", "named_entity_review",
                  "legacy_wordnet_provenance_review", "cross_level_conflict_review",
                  "unsubstantiated_cefr_risk_review")
EXPECTED_SOURCES = {
    "https://dictionary.cambridge.org/dictionary/learner-english/obfuscate":
        ("turn669298search4", "turn611172view1", "HTTP_403_FORBIDDEN", False, None, None),
    "https://dictionary.cambridge.org/us/dictionary/english/obfuscate":
        ("turn669298search1", "turn611172view0", "HTTP_403_FORBIDDEN", False, None, None),
    "https://www.oxfordlearnersdictionaries.com/definition/english/obfuscate":
        ("turn669298search0", "turn611172view2", "HTTP_403_FORBIDDEN", False, None, None),
    "https://www.oxfordlearnersdictionaries.com/definition/american_english/obfuscate":
        ("turn669298search14", "turn611172view3", "HTTP_200_OK", True, 88, 120),
}
METHODOLOGY_URL = "https://www.oxfordlearnersdictionaries.com/about/wordlists/oxford3000-5000"


def blob_sha(raw: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()


def validate_data(shortlist: dict, tasks_doc: dict, packet: dict, note: str,
                  actual_shortlist_sha: str, actual_tasks_sha: str) -> list[str]:
    errors: list[str] = []
    if actual_shortlist_sha != SHORTLIST_SHA or packet.get("shortlist_blob_sha") != SHORTLIST_SHA:
        errors.append("frozen shortlist blob SHA mismatch")
    # Review tasks are append-only; preserve the historical packet SHA and validate
    # this referenced task's canonical identity, source pointer and pending state below.
    if packet.get("review_tasks_blob_sha") != TASKS_SHA:
        errors.append("historical review-task snapshot SHA mismatch")
    if packet.get("branch") != "cefr-5000-bilingual-qa-staging" or packet.get("observed_on") != OBSERVED:
        errors.append("packet branch/observation date mismatch")
    if packet.get("status") != "AUTHOR_SIDE_PUBLISHER_SOURCE_RESEARCH_ONLY_NOT_INDEPENDENT_SIGNOFF":
        errors.append("packet author-side status mismatch")
    if packet.get("author_side_only") is not True or packet.get("independent_review") is not False or packet.get("approval") is not False:
        errors.append("packet must remain author-side, non-independent and unapproved")
    if packet.get("release_effect") != "NO_SHORTLIST_CHANGE_NO_REVIEW_STATUS_CHANGE_NO_APPROVAL_NO_DEPLOYMENT":
        errors.append("packet release boundary mismatch")

    entries = shortlist.get("entries")
    task_rows = tasks_doc.get("tasks")
    if not isinstance(entries, list) or len(entries) != 1000 or not isinstance(task_rows, list) or len(task_rows) != 1000:
        return errors + ["shortlist and review tasks must each contain exactly 1000 rows"]
    level_counts = {level: sum(1 for x in entries if isinstance(x, dict) and x.get("level") == level)
                    for level in ("A1", "A2", "B1", "B2", "C1")}
    if level_counts != dict.fromkeys(("A1", "A2", "B1", "B2", "C1"), 200):
        errors.append("shortlist must contain exactly 200 entries per CEFR level")
    task_ids = [x.get("task_id") for x in task_rows if isinstance(x, dict)]
    if len(task_ids) != 1000 or len(set(task_ids)) != 1000:
        errors.append("review task IDs must be unique and complete")

    matches = [x for x in entries if isinstance(x, dict) and x.get("word", "").casefold() == WORD]
    if len(matches) != 1:
        errors.append("obfuscate must occur exactly once across the 1000-word shortlist")
        return errors
    frozen = matches[0]
    task_matches = [x for x in task_rows if isinstance(x, dict) and x.get("task_id") == TASK_ID]
    if len(task_matches) != 1:
        errors.append("obfuscate independent-review task must exist exactly once")
        return errors
    task = task_matches[0]

    if frozen.get("status") != "PROVISIONAL_SHORTLIST_INDEPENDENT_REVIEW_PENDING":
        errors.append("shortlist row must remain provisional")
    if packet.get("source_batch_path") != frozen.get("source_path") or packet.get("source_batch_blob_sha") != SOURCE_BLOB:
        errors.append("top-level source batch provenance mismatch")

    if (frozen.get("word"), frozen.get("level"), frozen.get("part_of_speech"),
        frozen.get("source_path"), frozen.get("source_index"), frozen.get("source_blob_sha")) != (
        WORD, "C1", POS, "draft/A2-C1-SOURCE-RECOVERY-EDITORIAL-BATCH58.json", 45, SOURCE_BLOB):
        errors.append("frozen shortlist headword/level/POS/source identity mismatch")
    if task.get("task_id") != TASK_ID or task.get("headword") != WORD or task.get("level") != "C1" or task.get("part_of_speech") != POS:
        errors.append("review-task identity mismatch")
    if task.get("source_path") != frozen.get("source_path") or task.get("source_index") != frozen.get("source_index") or task.get("source_blob_sha") != SOURCE_BLOB or task.get("shortlist_blob_sha") != SHORTLIST_SHA:
        errors.append("review-task source identity mismatch")
    if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False:
        errors.append("review task must remain pending and unapproved")
    if task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None or task.get("reviewer_assigned") is not None:
        errors.append("reviewer identity/assignment/signature must remain unset")
    for field in PENDING_FIELDS:
        if task.get(field) != "PENDING":
            errors.append(f"{field} must remain pending")
    if frozen.get("editorial_hold") is not True or frozen.get("release_approved") is not False:
        errors.append("shortlist editorial hold/release approval boundary changed")
    for field in FLAGS:
        if frozen.get(field) is not False:
            errors.append(f"shortlist {field} must remain false")

    packet_rows = packet.get("entries")
    if not isinstance(packet_rows, list) or len(packet_rows) != 1:
        errors.append("packet must contain exactly one C1 obfuscate entry")
        return errors
    record = packet_rows[0]
    if record.get("task_id") != TASK_ID or record.get("headword") != WORD or record.get("level") != "C1" or record.get("part_of_speech") != POS:
        errors.append("packet task/headword/level/POS identity mismatch")
    task_ref = record.get("task_source_reference", {})
    if (task_ref.get("urls") != task.get("source_evidence_urls")
            or task_ref.get("observed_on") != task.get("source_observed_on")
            or task_ref.get("status") != "EXISTING_AUTHOR_SIDE_TASK_POINTER_ONLY_NOT_INDEPENDENT"):
        errors.append("existing task source pointer is not transparently linked in the packet")
    snapshot = record.get("shortlist_snapshot", {})
    expected_snapshot = {k: frozen.get(k) for k in ("english_definition", "burmese_meaning", "example_sentence")}
    if snapshot != expected_snapshot:
        errors.append("packet frozen bilingual/example snapshot mismatch")
    if record.get("source_path") != frozen.get("source_path") or record.get("source_index") != 45 or record.get("source_blob_sha") != SOURCE_BLOB:
        errors.append("packet source batch binding mismatch")

    sources = record.get("source_evidence")
    if not isinstance(sources, list) or len(sources) != len(EXPECTED_SOURCES):
        errors.append("packet must contain exactly four publisher dictionary source records")
        sources = []
    observed_urls = set()
    for source in sources:
        if not isinstance(source, dict):
            errors.append("malformed dictionary source record")
            continue
        url = source.get("url")
        observed_urls.add(url)
        expected = EXPECTED_SOURCES.get(url)
        if expected is None:
            errors.append(f"unexpected dictionary source URL: {url}")
            continue
        search_ref, open_ref, open_status, opened, line_start, line_end = expected
        if (source.get("exact_headword") != WORD or source.get("surface_form") != WORD
                or source.get("exact_part_of_speech") != POS or source.get("cefr_label") is not None
                or "NO_EXPLICIT_CEFR_LABEL" not in str(source.get("cefr_scope", ""))
                or source.get("source_search_result_ref") != search_ref
                or source.get("direct_open_result_ref") != open_ref
                or source.get("direct_open_status") != open_status
                or source.get("direct_page_opened") is not opened
                or source.get("observed_on") != OBSERVED
                or not isinstance(source.get("publisher"), str) or not source.get("publisher", "").strip()
                or source.get("source_role") != "PUBLISHER_DICTIONARY_ENTRY"
                or source.get("retrieval_method") != ("DIRECT_PAGE_INSPECTION" if opened else "WEB_SEARCH_RESULT_EXTRACT")):
            errors.append(f"dictionary source exact-sense/CEFR/access provenance mismatch: {url}")
        if opened and (source.get("direct_page_line_start") != line_start or source.get("direct_page_line_end") != line_end):
            errors.append(f"directly inspected Oxford line range mismatch: {url}")
        if not opened and (source.get("direct_page_line_start") is not None or source.get("direct_page_line_end") is not None):
            errors.append(f"403 source cannot claim direct-page line ranges: {url}")
    if observed_urls != set(EXPECTED_SOURCES):
        errors.append("publisher dictionary URL coverage mismatch")

    methods = packet.get("methodology_sources")
    if not isinstance(methods, list) or len(methods) != 1:
        errors.append("one Oxford list methodology record is required")
    else:
        method = methods[0]
        if (method.get("url") != METHODOLOGY_URL or method.get("source_search_result_ref") != "turn789553search9"
                or method.get("direct_open_result_ref") != "turn611172view4"
                or method.get("direct_open_status") != "HTTP_403_FORBIDDEN"
                or method.get("direct_page_opened") is not False or method.get("observed_on") != OBSERVED
                or method.get("used_to_assign_word_level") is not False
                or method.get("publisher") != "Oxford University Press"
                or "does not show that obfuscate itself has a CEFR label" not in method.get("scope", "")):
            errors.append("Oxford methodology record must remain contextual and non-level-assigning")
    if packet.get("summary") != {
            "entries": 1, "publisher_dictionary_source_records": 4,
            "exact_part_of_speech_records": 4, "explicit_exact_sense_cefr_labels": 0,
            "dictionary_records_without_explicit_cefr_label": 4,
            "direct_dictionary_page_inspections": 1,
            "direct_dictionary_page_attempts_returning_http_403": 3,
            "methodology_source_records": 1, "independent_approvals": 0}:
        errors.append("source summary counts mismatch")
    wordnet = record.get("wordnet_and_named_entity_provenance", {})
    if (wordnet.get("wordnet_version") is not None or wordnet.get("wordnet_synset_id") is not None
            or wordnet.get("wordnet_derived_cefr") is not False
            or wordnet.get("historical_wordnet_audit") != "NOT_PERFORMED"
            or wordnet.get("project_wide_named_entity_homonym_audit") != "NOT_PERFORMED"):
        errors.append("WordNet/named-entity unresolved boundary changed")
    if record.get("editorial_hold") is not True or record.get("independent_review_pending") is not True or record.get("independent_approval") is not False:
        errors.append("packet editorial hold/independent approval boundary changed")

    for required in (TASK_ID, SHORTLIST_SHA, TASKS_SHA, SOURCE_BLOB, "2026-12-01",
                     "author-side", "not an independent review", "no approval"):
        if required.lower() not in note.lower():
            errors.append(f"Markdown note missing scope/provenance marker: {required}")
    for url in list(EXPECTED_SOURCES) + [METHODOLOGY_URL, "https://dictionary.cambridge.org/dictionary/english/obfuscate"]:
        if url not in note:
            errors.append(f"Markdown note missing source URL: {url}")
    return errors


def audit(root: Path = ROOT) -> list[str]:
    try:
        shortlist_raw = (root / SHORTLIST).read_bytes()
        tasks_raw = (root / TASKS).read_bytes()
        shortlist = json.loads(shortlist_raw)
        tasks = json.loads(tasks_raw)
        packet = json.loads((root / PACKET).read_text(encoding="utf-8"))
        note = (root / NOTE).read_text(encoding="utf-8")
    except (OSError, UnicodeError, ValueError) as exc:
        return [f"cannot load frozen evidence inputs: {exc}"]
    return validate_data(shortlist, tasks, packet, note, blob_sha(shortlist_raw), blob_sha(tasks_raw))


if __name__ == "__main__":
    problems = audit()
    if problems:
        for problem in problems:
            print("C1 obfuscate evidence audit FAIL:", problem)
        raise SystemExit(1)
    print("C1 obfuscate author-side source/provenance audit passed; no review or approval implied.")
