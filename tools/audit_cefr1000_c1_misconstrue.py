#!/usr/bin/env python3
"""Fail-closed source/provenance audit for the C1 misconstrue author-side packet."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKET = "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-MISCONSTRUE-OXFORD-B2-EXACT-SENSE-CONFLICT.json"
NOTE = "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-MISCONSTRUE-OXFORD-B2-EXACT-SENSE-CONFLICT.md"
SHORTLIST = "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS = "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
SOURCE_BATCH = "draft/A2-C1-SOURCE-RECOVERY-EDITORIAL-BATCH58.json"
OBSERVED = "2026-12-01"
SHORTLIST_SHA = "475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA = "d9b5dc04b3632ee263a6332b53f9c0d7b5990726"
SOURCE_BLOB = "da7df62123acfac89a0acedad4652ec499c7ed3d"
TASK_ID = "CEFR1000-C1-0990"
WORD = "misconstrue"
POS = "verb"
LEVELS = ("A1", "A2", "B1", "B2", "C1")
FLAGS = ("reviewed_english", "reviewed_burmese", "reviewed_example",
         "reviewed_level", "reviewed_pronunciation", "release_approved")
PENDING_FIELDS = ("english_definition_review", "myanmar_meaning_review",
                  "original_example_review", "exact_sense_cefr_review",
                  "pronunciation_review", "named_entity_review",
                  "legacy_wordnet_provenance_review", "cross_level_conflict_review",
                  "unsubstantiated_cefr_risk_review")
EXPECTED_SOURCES = {
    "https://www.oxfordlearnersdictionaries.com/definition/english/misconstrue": {
        "publisher": "Oxford University Press", "label": "B2",
        "scope": "OXFORD_5000_HEADWORD_LIST_TAG_ON_THE_VERB_ENTRY; PAGE-LEVEL_WORD-LIST EVIDENCE, NOT AN INDEPENDENT SENSE REVIEW OR SIGNOFF",
        "search_ref": None, "open_ref": "turn718114view5", "open_status": "HTTP_200_OK",
        "opened": True, "lines": (88, 140), "retrieval": "DIRECT_PAGE_INSPECTION",
    },
    "https://dictionary.cambridge.org/dictionary/english/misconstrue": {
        "publisher": "Cambridge University Press", "label": None,
        "scope": "NO_EXPLICIT_CEFR_LABEL_OBSERVED",
        "search_ref": "turn566519search3", "open_ref": "turn9090view0", "open_status": "HTTP_403_FORBIDDEN",
        "opened": False, "lines": None, "retrieval": "WEB_SEARCH_RESULT_EXTRACT",
    },
    "https://dictionary.cambridge.org/us/dictionary/english/misconstrue": {
        "publisher": "Cambridge University Press", "label": None,
        "scope": "INTERMEDIATE_ENGLISH_DICTIONARY_LABEL_IS_NOT_A_CEFR_LEVEL_AND_MUST_NOT_BE_MAPPED",
        "search_ref": "turn566519search12", "open_ref": "turn159924view0", "open_status": "HTTP_403_FORBIDDEN",
        "opened": False, "lines": None, "retrieval": "WEB_SEARCH_RESULT_EXTRACT",
    },
}


def blob_sha(raw: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()


def validate_data(shortlist: dict, tasks_doc: dict, source_doc: dict, packet: dict,
                  note: str, actual_shortlist_sha: str, actual_tasks_sha: str,
                  actual_source_sha: str) -> list[str]:
    errors: list[str] = []
    if actual_shortlist_sha != SHORTLIST_SHA or packet.get("shortlist_blob_sha") != SHORTLIST_SHA:
        errors.append("frozen shortlist blob SHA mismatch")
    # The review-task inventory is append-only. Preserve its historical SHA in the
    # packet and validate this referenced task's immutable identity/pending state below.
    if packet.get("review_tasks_blob_sha") != TASKS_SHA:
        errors.append("historical review-task snapshot SHA mismatch")
    if actual_source_sha != SOURCE_BLOB or packet.get("source_batch_blob_sha") != SOURCE_BLOB:
        errors.append("source batch blob SHA mismatch")
    if packet.get("branch") != "cefr-5000-bilingual-qa-staging" or packet.get("observed_on") != OBSERVED:
        errors.append("packet branch/observation date mismatch")
    if (packet.get("status") != "AUTHOR_SIDE_PUBLISHER_SOURCE_RESEARCH_ONLY_NOT_INDEPENDENT_SIGNOFF"
            or packet.get("author_side_only") is not True
            or packet.get("independent_review") is not False or packet.get("approval") is not False):
        errors.append("packet must remain author-side, non-independent and unapproved")
    if packet.get("release_effect") != "NO_SHORTLIST_CHANGE_NO_REVIEW_STATUS_CHANGE_NO_APPROVAL_NO_DEPLOYMENT":
        errors.append("packet release boundary mismatch")

    entries = shortlist.get("entries")
    task_rows = tasks_doc.get("tasks")
    source_rows = source_doc.get("entries")
    if not isinstance(entries, list) or len(entries) != 1000 or not isinstance(task_rows, list) or len(task_rows) != 1000:
        return errors + ["shortlist and review tasks must each contain exactly 1000 rows"]
    counts = {level: sum(1 for row in entries if isinstance(row, dict) and row.get("level") == level)
              for level in LEVELS}
    if counts != dict.fromkeys(LEVELS, 200):
        errors.append("shortlist must contain exactly 200 entries at every CEFR level")
    if not isinstance(source_rows, list) or len(source_rows) <= 44:
        errors.append("source batch does not contain the frozen source index 44")
        return errors

    frozen_matches = [row for row in entries if isinstance(row, dict) and row.get("word") == WORD]
    task_matches = [row for row in task_rows if isinstance(row, dict) and row.get("task_id") == TASK_ID]
    if len(frozen_matches) != 1 or len(task_matches) != 1:
        return errors + ["misconstrue shortlist row and review task must each exist exactly once"]
    frozen, task, source_row = frozen_matches[0], task_matches[0], source_rows[44]

    if (frozen.get("word"), frozen.get("level"), frozen.get("part_of_speech"),
        frozen.get("source_path"), frozen.get("source_index"), frozen.get("source_blob_sha")) != (
        WORD, "C1", POS, SOURCE_BATCH, 44, SOURCE_BLOB):
        errors.append("frozen shortlist identity/source provenance mismatch")
    if (source_row.get("word"), source_row.get("part_of_speech"), source_row.get("proposed_level")) != (WORD, POS, "C1"):
        errors.append("source batch row 44 identity mismatch")
    if (task.get("task_id"), task.get("headword"), task.get("level"), task.get("part_of_speech"),
        task.get("source_path"), task.get("source_index"), task.get("source_blob_sha"),
        task.get("shortlist_blob_sha")) != (
        TASK_ID, WORD, "C1", POS, SOURCE_BATCH, 44, SOURCE_BLOB, SHORTLIST_SHA):
        errors.append("review task identity/source binding mismatch")
    if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False:
        errors.append("review task must remain pending and unapproved")
    if task.get("reviewer_assigned") is not None or task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None:
        errors.append("reviewer assignment/identity/signature must remain unset")
    if task.get("source_evidence_urls") != [] or task.get("source_observed_on") is not None:
        errors.append("review task source pointer changed; packet-only research must not rewrite frozen task metadata")
    for field in PENDING_FIELDS:
        if task.get(field) != "PENDING":
            errors.append(f"review task {field} must remain pending")
    if frozen.get("editorial_hold") is not True or frozen.get("release_approved") is not False:
        errors.append("shortlist editorial hold/release boundary changed")
    for field in FLAGS:
        if frozen.get(field) is not False:
            errors.append(f"shortlist {field} must remain false")

    if packet.get("shortlist_path") != SHORTLIST or packet.get("review_tasks_path") != TASKS or packet.get("source_batch_path") != SOURCE_BATCH:
        errors.append("packet source paths mismatch")
    rows = packet.get("entries")
    if not isinstance(rows, list) or len(rows) != 1:
        return errors + ["packet must contain exactly one C1 misconstrue record"]
    record = rows[0]
    if (record.get("task_id"), record.get("headword"), record.get("level"), record.get("part_of_speech"),
        record.get("source_path"), record.get("source_index"), record.get("source_blob_sha")) != (
        TASK_ID, WORD, "C1", POS, SOURCE_BATCH, 44, SOURCE_BLOB):
        errors.append("packet task/headword/level/POS/source identity mismatch")
    expected_snapshot = {key: frozen.get(key) for key in ("english_definition", "burmese_meaning", "example_sentence")}
    if record.get("shortlist_snapshot") != expected_snapshot:
        errors.append("packet frozen English/Myanmar/example snapshot mismatch")
    if record.get("task_source_reference") != {
        "urls": [], "observed_on": None,
        "status": "NO_TASK_POINTER_CHANGE_PACKET_ONLY; THE SEPARATE REVIEW TASK REMAINS PENDING"
    }:
        errors.append("packet must disclose that the separate task source pointer was not changed")

    sources = record.get("source_evidence")
    if not isinstance(sources, list) or len(sources) != len(EXPECTED_SOURCES):
        errors.append("packet must contain exactly three publisher source records")
        sources = []
    observed_urls = set()
    for source in sources:
        if not isinstance(source, dict):
            errors.append("malformed publisher source record")
            continue
        url = source.get("url")
        observed_urls.add(url)
        expected = EXPECTED_SOURCES.get(url)
        if expected is None:
            errors.append(f"unexpected publisher URL: {url}")
            continue
        if (source.get("exact_headword") != WORD or source.get("surface_form") != WORD
                or source.get("exact_part_of_speech") != POS
                or source.get("publisher") != expected["publisher"]
                or source.get("cefr_label") != expected["label"]
                or source.get("cefr_scope") != expected["scope"]
                or source.get("source_search_result_ref") != expected["search_ref"]
                or source.get("direct_open_result_ref") != expected["open_ref"]
                or source.get("direct_open_status") != expected["open_status"]
                or source.get("direct_page_opened") is not expected["opened"]
                or source.get("retrieval_method") != expected["retrieval"]
                or source.get("observed_on") != OBSERVED
                or source.get("source_role") != "PUBLISHER_DICTIONARY_ENTRY"):
            errors.append(f"publisher source/access/CEFR provenance mismatch: {url}")
        if expected["lines"] is not None:
            if (source.get("direct_page_line_start"), source.get("direct_page_line_end")) != expected["lines"]:
                errors.append(f"Oxford direct-page line range mismatch: {url}")
        elif source.get("direct_page_line_start") is not None or source.get("direct_page_line_end") is not None:
            errors.append(f"403 Cambridge source cannot claim direct-page line locators: {url}")
    if observed_urls != set(EXPECTED_SOURCES):
        errors.append("publisher source URL coverage mismatch")

    if packet.get("summary") != {
        "entries": 1, "publisher_dictionary_source_records": 3, "exact_headword_pos_records": 3,
        "publisher_word_list_tags": 1, "records_without_explicit_cefr_label": 2,
        "direct_dictionary_page_inspections": 1, "direct_dictionary_page_attempts_returning_http_403": 2,
        "review_task_source_pointer_updates": 0, "independent_approvals": 0
    }:
        errors.append("packet summary counts mismatch")

    wordnet = record.get("wordnet_and_named_entity_provenance", {})
    if (wordnet.get("wordnet_version") is not None or wordnet.get("wordnet_synset_id") is not None
            or wordnet.get("wordnet_derived_cefr") is not False
            or wordnet.get("historical_wordnet_audit") != "NOT_PERFORMED"
            or wordnet.get("named_entity_audit") != "NOT_PERFORMED"
            or wordnet.get("project_wide_named_entity_homonym_audit") != "NOT_PERFORMED"):
        errors.append("historical WordNet/named-entity unresolved boundary changed")
    if (record.get("editorial_hold") is not True or record.get("independent_review_pending") is not True
            or record.get("independent_approval") is not False):
        errors.append("packet editorial hold/independent approval boundary changed")

    for marker in (TASK_ID, SHORTLIST_SHA, TASKS_SHA, SOURCE_BLOB, OBSERVED,
                   "not an independent review", "Oxford 5000", "B2", "Intermediate English",
                   "not a CEFR label", "NOT PERFORMED", "STAGING ONLY"):
        if marker.lower() not in note.lower():
            errors.append(f"Markdown note missing required marker: {marker}")
    for url in list(EXPECTED_SOURCES) + ["https://dictionary.cambridge.org/dictionary/english/misconstrue"]:
        if url not in note:
            errors.append(f"Markdown note missing publisher URL: {url}")
    return errors


def audit(root: Path = ROOT) -> list[str]:
    try:
        shortlist_raw = (root / SHORTLIST).read_bytes()
        tasks_raw = (root / TASKS).read_bytes()
        source_raw = (root / SOURCE_BATCH).read_bytes()
        shortlist = json.loads(shortlist_raw)
        tasks = json.loads(tasks_raw)
        source_doc = json.loads(source_raw)
        packet = json.loads((root / PACKET).read_text(encoding="utf-8"))
        note = (root / NOTE).read_text(encoding="utf-8")
    except (OSError, UnicodeError, ValueError) as exc:
        return [f"cannot load frozen evidence inputs: {exc}"]
    return validate_data(shortlist, tasks, source_doc, packet, note,
                         blob_sha(shortlist_raw), blob_sha(tasks_raw), blob_sha(source_raw))


if __name__ == "__main__":
    problems = audit()
    if problems:
        for problem in problems:
            print("C1 misconstrue evidence audit FAIL:", problem)
        raise SystemExit(1)
    print("C1 misconstrue author-side B2 conflict audit passed; editorial hold and zero approval preserved.")
