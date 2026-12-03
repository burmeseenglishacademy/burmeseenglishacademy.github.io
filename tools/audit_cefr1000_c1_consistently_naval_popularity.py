#!/usr/bin/env python3
"""Read-only author-side audit for three C1 cross-publisher CEFR conflicts.

Validates frozen shortlist/task identity, source provenance, POS/sense scope and
explicit non-approval. It never changes a level or approves/releases an entry.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
PACKET = "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-CONSISTENTLY-NAVAL-POPULARITY-CONFLICTS.json"
SHORTLIST = "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS = "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
OBSERVED = "2026-12-01"
SHORTLIST_SHA = "475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA = "d9b5dc04b3632ee263a6332b53f9c0d7b5990726"
CURRENT_TASKS_SHA = "b69eb17ce4bef363c774024439c2e2f928e68500"
SOURCE_BLOB = "b04dd85db5cfae131c25aa4c73109778991b6fdc"

# Ordered source tuples: URL, CEFR, scope, search ref, direct-open ref,
# direct-open status, direct page opened, line start, line end.
EXPECTED = {
    "CEFR1000-C1-0806": {
        "word": "consistently", "pos": "adverb", "index": 805,
        "source_index": 110,
        "disposition": "C1_CHALLENGED_CAMBRIDGE_C2_VS_OXFORD_B2_TOPIC_TAG_SENSE_ATTACHMENT_UNCLEAR",
        "sources": [
            ("https://dictionary.cambridge.org/dictionary/english/consistently", "C2",
             "EXACT_ADVERB_ENTRY_SENSE_LABEL", "turn653269search0", "turn239895view0",
             "HTTP_403_FORBIDDEN", False, None, None),
            ("https://www.oxfordlearnersdictionaries.com/us/definition/english/consistently", "B2",
             "ENTRY_TOPIC_TAG_SCOPE_AMBIGUOUS_ACROSS_THREE_SENSES", "turn534992search7", "turn239895view3",
             "HTTP_403_FORBIDDEN", False, None, None),
        ],
    },
    "CEFR1000-C1-0814": {
        "word": "naval", "pos": "adjective", "index": 813,
        "source_index": 154,
        "disposition": "C1_EXACT_ADJECTIVE_CROSS_PUBLISHER_C1_VS_C2_CONFLICT_HOLD",
        "sources": [
            ("https://dictionary.cambridge.org/dictionary/english/naval", "C2",
             "EXACT_ADJECTIVE_ENTRY_LABEL", "turn653269search5", "turn239895view1",
             "HTTP_403_FORBIDDEN", False, None, None),
            ("https://www.oxfordlearnersdictionaries.com/us/definition/english/naval", "C1",
             "TOPIC_DICTIONARY_WORD_LEVEL_FOR_EXACT_ADJECTIVE", "turn534992search6", "turn239895view4",
             "HTTP_200_OK", True, 88, 107),
        ],
    },
    "CEFR1000-C1-0816": {
        "word": "popularity", "pos": "noun", "index": 815,
        "source_index": 156,
        "disposition": "C1_CHALLENGED_CAMBRIDGE_LEARNER_B2_OXFORD_EXACT_SENSE_UNBANDED",
        "sources": [
            ("https://dictionary.cambridge.org/dictionary/learner-english/popularity", "B2",
             "EXACT_NOUN_SENSE_LABEL", "turn653269search1", "turn239895view2",
             "HTTP_403_FORBIDDEN", False, None, None),
            ("https://www.oxfordlearnersdictionaries.com/definition/english/popularity", None,
             "NO_EXPLICIT_CEFR_LABEL_OBSERVED", "turn653269search13", "turn239895view5",
             "HTTP_403_FORBIDDEN", False, None, None),
        ],
    },
}

def git_blob_sha(path: Path) -> str:
    data = path.read_bytes()
    header = b"blob " + str(len(data)).encode("ascii") + bytes([0])
    return hashlib.sha1(header + data).hexdigest()

def _read_json(root: Path, rel: str):
    return json.loads((root / rel).read_text(encoding="utf-8"))

def audit(root: Path = ROOT):
    root = Path(root)
    errors = []
    paths = (PACKET, SHORTLIST, TASKS)
    for rel in paths:
        if not (root / rel).is_file():
            errors.append(f"missing pinned research input: {rel}")
    if errors:
        return errors
    try:
        packet = _read_json(root, PACKET)
        shortlist = _read_json(root, SHORTLIST)
        tasks = _read_json(root, TASKS)
    except (OSError, ValueError) as exc:
        return [f"invalid research JSON: {exc}"]

    if git_blob_sha(root / SHORTLIST) != SHORTLIST_SHA:
        errors.append("frozen shortlist blob SHA mismatch")
    if git_blob_sha(root / TASKS) != CURRENT_TASKS_SHA:
        errors.append("review-task blob SHA mismatch")
    for key, expected in {
        "schema_version": 1,
        "project": "Burmese English Academy CEFR 1000",
        "branch": "cefr-5000-bilingual-qa-staging",
        "status": "AUTHOR_SIDE_RESEARCH_ONLY_NOT_APPROVAL",
        "author_side_only": True,
        "independent_review": False,
        "approval": False,
        "observed_on": OBSERVED,
        "shortlist_path": SHORTLIST,
        "shortlist_blob_sha": SHORTLIST_SHA,
        "review_tasks_path": TASKS,
        "review_tasks_blob_sha": TASKS_SHA,
    }.items():
        if packet.get(key) != expected:
            errors.append(f"packet provenance/status mismatch: {key}")
    if packet.get("release_effect") != "NO_SHORTLIST_CHANGE_NO_REVIEW_STATUS_CHANGE_NO_APPROVAL_NO_DEPLOYMENT":
        errors.append("packet release effect mismatch")
    if packet.get("methodology_notes") is None or not any(
        "topic-list tag" in str(x).lower() and "not" in str(x).lower()
        for x in packet.get("methodology_notes", [])
    ):
        errors.append("topic-tag scope caution missing")
    entries = packet.get("entries")
    if not isinstance(entries, list) or len(entries) != 3:
        return errors + ["packet must contain exactly three expected C1 entries"]
    if not isinstance(shortlist.get("entries"), list) or len(shortlist["entries"]) != 1000:
        return errors + ["frozen shortlist must contain exactly 1000 entries"]
    task_rows = tasks.get("tasks")
    if not isinstance(task_rows, list) or len(task_rows) != 1000:
        return errors + ["review tasks must contain exactly 1000 tasks"]
    task_by_id = {x.get("task_id"): x for x in task_rows if isinstance(x, dict)}
    seen = set()

    for row in entries:
        if not isinstance(row, dict):
            errors.append("packet entry is not an object")
            continue
        task_id = row.get("task_id")
        spec = EXPECTED.get(task_id)
        if spec is None or task_id in seen:
            errors.append(f"unexpected or duplicate task ID: {task_id}")
            continue
        seen.add(task_id)
        idx = spec["index"]
        frozen = shortlist["entries"][idx]
        task = task_by_id.get(task_id)
        if not task:
            errors.append(f"{task_id}: matching independent-review task missing")
            continue
        identity = (row.get("headword"), row.get("level"), row.get("part_of_speech"),
                    row.get("shortlist_index"), row.get("source_index"), row.get("source_blob_sha"),
                    row.get("cefr_disposition"))
        expected_identity = (spec["word"], "C1", spec["pos"], idx, spec["source_index"],
                             SOURCE_BLOB, spec["disposition"])
        if identity != expected_identity:
            errors.append(f"{task_id}: packet headword/level/POS/index/source/disposition mismatch")
        if (frozen.get("word"), frozen.get("level"), frozen.get("part_of_speech"),
            frozen.get("source_index"), frozen.get("source_blob_sha")) != (
            spec["word"], "C1", spec["pos"], spec["source_index"], SOURCE_BLOB
        ):
            errors.append(f"{task_id}: frozen shortlist identity mismatch")
        snapshot = {
            "english_definition": frozen.get("english_definition"),
            "burmese_meaning": frozen.get("burmese_meaning"),
            "example_sentence": frozen.get("example_sentence"),
        }
        if row.get("shortlist_snapshot") != snapshot:
            errors.append(f"{task_id}: packet snapshot differs from frozen bilingual row")
        if frozen.get("editorial_hold") is not True or any(
            frozen.get(k) is not False for k in (
                "reviewed_english", "reviewed_burmese", "reviewed_example",
                "reviewed_level", "reviewed_pronunciation", "release_approved"
            )
        ):
            errors.append(f"{task_id}: frozen editorial hold/review flags changed")
        task_identity = (task.get("level"), task.get("headword"), task.get("part_of_speech"),
                         task.get("source_index"), task.get("source_blob_sha"),
                         task.get("shortlist_blob_sha"), task.get("review_status"))
        if task_identity != ("C1", spec["word"], spec["pos"], spec["source_index"],
                             SOURCE_BLOB, SHORTLIST_SHA, "PENDING_INDEPENDENT_REVIEW"):
            errors.append(f"{task_id}: review-task identity/status mismatch")
        if task.get("reviewer_assigned") is not None or task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None or task.get("approval") is not False:
            errors.append(f"{task_id}: reviewer/signoff/approval must remain unset")
        for field in ("english_definition_review", "myanmar_meaning_review",
                      "original_example_review", "exact_sense_cefr_review", "pronunciation_review"):
            if task.get(field) != "PENDING":
                errors.append(f"{task_id}: {field} must remain PENDING")

        sources = row.get("source_evidence")
        if not isinstance(sources, list) or len(sources) != len(spec["sources"]):
            errors.append(f"{task_id}: source evidence count mismatch")
            continue
        for i, (source, expected) in enumerate(zip(sources, spec["sources"])):
            url, cefr, scope, search_ref, open_ref, open_status, opened, line_start, line_end = expected
            if not isinstance(source, dict):
                errors.append(f"{task_id}: source {i} is not an object")
                continue
            actual = (source.get("url"), source.get("cefr_label"), source.get("cefr_scope"),
                      source.get("source_search_result_ref"), source.get("direct_open_attempt_ref"),
                      source.get("direct_open_status"), source.get("direct_page_opened"),
                      source.get("direct_page_line_start"), source.get("direct_page_line_end"))
            if actual != expected:
                errors.append(f"{task_id}: source {i} URL/CEFR/scope/access provenance mismatch")
            parsed = urlparse(source.get("url", ""))
            if parsed.scheme != "https" or parsed.hostname not in (
                "dictionary.cambridge.org", "www.oxfordlearnersdictionaries.com"
            ):
                errors.append(f"{task_id}: source {i} is not an allowlisted publisher URL")
            if source.get("exact_headword") != spec["word"] or source.get("surface_form") != spec["word"] or source.get("exact_part_of_speech") != spec["pos"]:
                errors.append(f"{task_id}: source {i} headword/POS mismatch")
            if source.get("observed_on") != OBSERVED or source.get("publisher_source") is not True:
                errors.append(f"{task_id}: source {i} publisher/date provenance mismatch")
            if opened and (not isinstance(line_start, int) or not isinstance(line_end, int) or line_start > line_end):
                errors.append(f"{task_id}: direct inspection line range missing")
            if not opened and (line_start is not None or line_end is not None):
                errors.append(f"{task_id}: search-indexed source cannot claim direct-page line range")
            if cefr is None and scope != "NO_EXPLICIT_CEFR_LABEL_OBSERVED":
                errors.append(f"{task_id}: unlabelled source scope mismatch")

        for field in ("english_example_triage", "myanmar_editorial_triage_unapproved",
                      "wordnet_and_named_entity_risks"):
            if not isinstance(row.get(field), str) or not row[field].strip():
                errors.append(f"{task_id}: missing {field}")
        risk = row.get("wordnet_and_named_entity_risks", "").lower()
        if "no wordnet" not in risk or "no named-entity" not in risk:
            errors.append(f"{task_id}: WordNet/named-entity non-inference disclosure missing")

    if seen != set(EXPECTED):
        errors.append("packet task ID set does not match the three pinned rows")
    summary = packet.get("summary", {})
    expected_summary = {
        "entries": 3, "publisher_source_records": 6, "explicit_cefr_label_records": 5,
        "exact_headword_pos_cefr_label_records": 4, "topic_tag_scope_ambiguous_records": 1,
        "records_without_observed_cefr_label": 1, "direct_publisher_page_inspections": 1,
        "independent_approvals": 0,
    }
    if summary != expected_summary:
        errors.append("packet evidence summary mismatch")
    return errors

if __name__ == "__main__":
    result = audit()
    if result:
        for item in result:
            print("C1 cross-publisher research integrity error:", item)
        raise SystemExit(1)
    print("C1 cross-publisher research packet integrity passed; no approval or release implied.")
