#!/usr/bin/env python3
"""Read-only author-side audit for C1 spy/sacred/legendary exact-sense research.

It validates frozen shortlist/task identity, dated publisher provenance and
sense/POS separation. It never approves entries or releases content.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
PACKET = "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-SPY-SACRED-LEGENDARY-POS-SENSE-TRIAGE.json"
NOTE = "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-SPY-SACRED-LEGENDARY-POS-SENSE-TRIAGE.md"
SHORTLIST = "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS = "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
OBSERVED = "2026-12-01"
SHORTLIST_SHA = "475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA = "d9b5dc04b3632ee263a6332b53f9c0d7b5990726"
CURRENT_TASKS_SHA = "c58d1509e507ba5ccc4bf45968811512f164f59a"
SOURCE_BLOB = "b04dd85db5cfae131c25aa4c73109778991b6fdc"

# Each tuple: URL, exact headword, POS, CEFR, scope, search ref, open ref,
# direct-open status, opened, line start, line end.
EXPECTED = {
    "CEFR1000-C1-0818": {
        "word": "spy", "pos": "noun", "index": 159,
        "urls": [
            "https://dictionary.cambridge.org/us/dictionary/english/spy",
            "https://dictionary.cambridge.org/dictionary/learner-english/spy",
            "https://www.oxfordlearnersdictionaries.com/definition/english/spy_1",
            "https://www.oxfordlearnersdictionaries.com/topic/war-and-conflict",
            "https://www.oxfordlearnersdictionaries.com/definition/english/spy_2",
        ],
        "sources": [
            ("https://dictionary.cambridge.org/us/dictionary/english/spy", "spy", "noun", "B1", "EXACT_HEADWORD_POS_SENSE_LABEL", "turn444723search4", "turn787623view0", "HTTP_403_FORBIDDEN", False, None, None),
            ("https://dictionary.cambridge.org/dictionary/learner-english/spy", "spy", "noun", "B1", "EXACT_HEADWORD_POS_SENSE_LABEL", "turn444723search0", None, "NOT_ATTEMPTED", False, None, None),
            ("https://www.oxfordlearnersdictionaries.com/definition/english/spy_1", "spy", "noun", "C1", "ENTRY_TOPIC_TAG_FOR_EXACT_NOUN", "turn277121search1", "turn120343view0", "HTTP_403_FORBIDDEN", False, None, None),
            ("https://www.oxfordlearnersdictionaries.com/topic/war-and-conflict", "spy", "noun", "C1", "TOPIC_DICTIONARY_WORD_LEVEL_FOR_NOUN", "turn277121search16", "turn120343view2", "HTTP_200_OK", True, 3902, 3908),
            ("https://www.oxfordlearnersdictionaries.com/definition/english/spy_2", "spy", "verb", "C1", "RELATED_PART_OF_SPEECH_ONLY_NOT_TARGET", "turn277121search8", "turn120343view1", "HTTP_403_FORBIDDEN", False, None, None),
        ],
    },
    "CEFR1000-C1-0817": {
        "word": "sacred", "pos": "adjective", "index": 158,
        "urls": [
            "https://dictionary.cambridge.org/us/dictionary/english/sacred",
            "https://dictionary.cambridge.org/dictionary/learner-english/sacred",
            "https://www.oxfordlearnersdictionaries.co.uk/us/definition/english/sacred",
        ],
        "sources": [
            ("https://dictionary.cambridge.org/us/dictionary/english/sacred", "sacred", "adjective", "C1", "EXACT_ADJECTIVE_HOLY_SENSE", "turn444723search10", "turn787623view1", "HTTP_403_FORBIDDEN", False, None, None),
            ("https://dictionary.cambridge.org/us/dictionary/english/sacred", "sacred", "adjective", "C1", "EXACT_ADJECTIVE_RELIGION_SENSE", "turn444723search10", "turn787623view1", "HTTP_403_FORBIDDEN", False, None, None),
            ("https://dictionary.cambridge.org/us/dictionary/english/sacred", "sacred", "adjective", "C2", "SEPARATE_FIGURATIVE_TOO_IMPORTANT_SENSE", "turn444723search10", "turn787623view1", "HTTP_403_FORBIDDEN", False, None, None),
            ("https://dictionary.cambridge.org/dictionary/learner-english/sacred", "sacred", "adjective", None, "NO_EXPLICIT_CEFR_LABEL_OBSERVED", "turn444723search6", None, "NOT_ATTEMPTED", False, None, None),
            ("https://www.oxfordlearnersdictionaries.co.uk/us/definition/english/sacred", "sacred", "adjective", "C1", "ENTRY_TOPIC_TAG_FOR_RELIGIOUS_SENSE", "turn444723search13", "turn787623view3", "HTTP_200_OK", True, 107, 117),
        ],
    },
    "CEFR1000-C1-0836": {
        "word": "legendary", "pos": "adjective", "index": 280,
        "urls": [
            "https://dictionary.cambridge.org/us/dictionary/english/legendary",
            "https://www.oxfordlearnersdictionaries.com/definition/english/legendary",
        ],
        "sources": [
            ("https://dictionary.cambridge.org/us/dictionary/english/legendary", "legendary", "adjective", "C1", "EXACT_ADJECTIVE_FAMOUS_AND_ADMIRED_SENSE", "turn855155search0", "turn787623view2", "HTTP_403_FORBIDDEN", False, None, None),
            ("https://dictionary.cambridge.org/us/dictionary/english/legendary", "legendary", "adjective", "C1", "EXACT_ADJECTIVE_FROM_A_LEGEND_SENSE", "turn855155search0", "turn787623view2", "HTTP_403_FORBIDDEN", False, None, None),
            ("https://www.oxfordlearnersdictionaries.com/definition/english/legendary", "legendary", "adjective", None, "NO_EXPLICIT_CEFR_LABEL_OBSERVED", "turn855155search8", "turn787623view4", "HTTP_403_FORBIDDEN", False, None, None),
        ],
    },
}


def git_blob_sha(path: Path) -> str:
    data = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + bytes([0]) + data).hexdigest()


def _json(root: Path, relative: str):
    return json.loads((root / relative).read_text(encoding="utf-8"))


def audit(root: Path = ROOT):
    errors = []
    try:
        packet = _json(root, PACKET)
        note = (root / NOTE).read_text(encoding="utf-8")
        shortlist = _json(root, SHORTLIST)
        tasks = _json(root, TASKS)
    except (OSError, ValueError) as exc:
        return [f"unreadable C1 source packet or frozen inputs: {exc}"]

    expected_top = {
        "branch": "cefr-5000-bilingual-qa-staging",
        "status": "AUTHOR_SIDE_RESEARCH_ONLY_NOT_APPROVAL",
        "author_side_only": True,
        "independent_review": False,
        "approval": False,
        "observed_on": OBSERVED,
        "shortlist_blob_sha": SHORTLIST_SHA,
        "review_tasks_blob_sha": TASKS_SHA,
        "summary": {
            "entries": 3,
            "publisher_source_records": 13,
            "explicit_exact_target_cefr_labels": 9,
            "related_part_of_speech_cefr_labels": 1,
            "direct_publisher_page_inspections": 2,
            "independent_approvals": 0,
        },
        "release_effect": "NO_SHORTLIST_CHANGE_NO_REVIEW_STATUS_CHANGE_NO_APPROVAL_NO_DEPLOYMENT",
    }
    for key, expected in expected_top.items():
        if packet.get(key) != expected:
            errors.append(f"packet top-level provenance/status mismatch: {key}")

    if git_blob_sha(root / SHORTLIST) != SHORTLIST_SHA:
        errors.append("frozen shortlist blob SHA mismatch")
    if git_blob_sha(root / TASKS) != CURRENT_TASKS_SHA:
        errors.append("review-task blob SHA mismatch")

    shortlist_rows = {e.get("word"): e for e in shortlist.get("entries", []) if isinstance(e, dict)}
    task_rows = {t.get("task_id"): t for t in tasks.get("tasks", []) if isinstance(t, dict)}
    packet_rows = packet.get("entries")
    if not isinstance(packet_rows, list) or len(packet_rows) != 3:
        return errors + ["packet must contain exactly the three frozen target rows"]

    for row in packet_rows:
        if not isinstance(row, dict):
            errors.append("packet row is not an object")
            continue
        task_id = row.get("task_id")
        spec = EXPECTED.get(task_id)
        if not spec:
            errors.append(f"unexpected packet task ID: {task_id}")
            continue
        word = spec["word"]
        if (row.get("headword"), row.get("level"), row.get("part_of_speech")) != (word, "C1", spec["pos"]):
            errors.append(f"{task_id}: frozen headword/level/POS mismatch")
        task = task_rows.get(task_id)
        source = shortlist_rows.get(word)
        if not task or not source:
            errors.append(f"{task_id}: frozen shortlist or review task missing")
            continue
        for field, expected in (("source_path", "draft/A2-C1-EDITORIAL-STARTER.json"),
                                ("source_index", spec["index"]),
                                ("source_blob_sha", SOURCE_BLOB)):
            if row.get(field) != expected or task.get(field) != expected or source.get(field) != expected:
                errors.append(f"{task_id}: frozen source identity mismatch: {field}")
        if row.get("shortlist_snapshot") != {
            "english_definition": source.get("english_definition"),
            "burmese_meaning": source.get("burmese_meaning"),
            "example_sentence": source.get("example_sentence"),
        }:
            errors.append(f"{task_id}: packet snapshot differs from frozen shortlist")
        if row.get("shortlist_snapshot", {}).get("english_definition") is None:
            errors.append(f"{task_id}: missing English snapshot")
        if task.get("shortlist_blob_sha") != SHORTLIST_SHA:
            errors.append(f"{task_id}: review task does not pin frozen shortlist")
        if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW":
            errors.append(f"{task_id}: review status must remain pending")
        for field in ("english_definition_review", "myanmar_meaning_review",
                      "original_example_review", "exact_sense_cefr_review", "pronunciation_review"):
            if task.get(field) != "PENDING":
                errors.append(f"{task_id}: {field} must remain pending")
        if any(task.get(k) is not None for k in ("reviewer_assigned", "reviewer_identity", "reviewer_signed_at")) or task.get("approval") is not False:
            errors.append(f"{task_id}: reviewer identity/signature/approval must remain unset/false")
        if source.get("editorial_hold") is not True or source.get("release_approved") is not False:
            errors.append(f"{task_id}: shortlist hold/approval state changed")
        for flag in ("reviewed_english", "reviewed_burmese", "reviewed_example", "reviewed_level", "reviewed_pronunciation"):
            if source.get(flag) is not False:
                errors.append(f"{task_id}: shortlist review flag changed: {flag}")

        # The task keeps dated navigation pointers; this packet is the canonical
        # source record. Require exact URL/date agreement and never treat pointers
        # as independent review or exact-sense approval.
        references = [x for x in packet.get("task_source_references", [])
                      if isinstance(x, dict) and x.get("task_id") == task_id]
        if len(references) > 1:
            errors.append(f"{task_id}: duplicate task source-reference records")
        elif not references:
            # No source pointers are assigned to sacred or legendary in the task file.
            if task.get("source_evidence_urls") != [] or task.get("source_observed_on") is not None:
                errors.append(f"{task_id}: task source URL/date fields mismatch; no source-reference record exists")
        else:
            reference = references[0]
            source_rows = reference.get("sources", [])
            reference_urls = [x.get("url") for x in source_rows if isinstance(x, dict)]
            task_urls = task.get("source_evidence_urls")
            if (reference.get("observed_on") != OBSERVED
                    or reference.get("status") != "AUTHOR_SIDE_CONTEXT_ONLY_NOT_INDEPENDENT"
                    or reference.get("independent_review") is not False
                    or reference.get("approval") is not False
                    or not isinstance(task_urls, list)
                    or set(task_urls) != set(reference_urls)
                    or task.get("source_observed_on") != reference.get("observed_on")):
                errors.append(f"{task_id}: task source URL/date fields mismatch; canonical context record required")
            for source in source_rows:
                if (not isinstance(source, dict)
                        or source.get("observed_on") != OBSERVED
                        or source.get("publisher") not in ("Cambridge University Press", "Oxford University Press")
                        or not isinstance(source.get("scope"), str) or len(source.get("scope", "").strip()) < 20):
                    errors.append(f"{task_id}: task context source provenance/scope is incomplete")
            if len(reference_urls) != len(set(reference_urls)) or len(reference_urls) != 3:
                errors.append(f"{task_id}: task context source URL coverage is not exact")
        if row.get("editorial_hold") is not True or row.get("independent_review_pending") is not True or row.get("independent_approval") is not False:
            errors.append(f"{task_id}: packet must remain held and unapproved")
        wordnet = row.get("wordnet_and_named_entity_provenance", {})
        if wordnet.get("wordnet_version") is not None or wordnet.get("wordnet_synset_id") is not None or wordnet.get("wordnet_derived_cefr") is not False or wordnet.get("historical_wordnet_audit") != "NOT_PERFORMED":
            errors.append(f"{task_id}: WordNet provenance or historical-audit boundary changed")
        if "remains open" not in wordnet.get("named_entity_sense_review", "") and "remains **open**" not in wordnet.get("named_entity_sense_review", ""):
            errors.append(f"{task_id}: project-wide named-entity/homonym audit must remain open")

        sources = row.get("source_evidence")
        if not isinstance(sources, list) or len(sources) != len(spec["sources"]):
            errors.append(f"{task_id}: publisher source record count mismatch")
            continue
        for i, (record, expected) in enumerate(zip(sources, spec["sources"])):
            (url, head, pos, label, scope, search_ref, open_ref, status, opened, line_start, line_end) = expected
            actual = (
                record.get("url"), record.get("exact_headword"), record.get("exact_part_of_speech"),
                record.get("cefr_label"), record.get("cefr_scope"),
                record.get("source_search_result_ref"), record.get("direct_open_attempt_ref"),
                record.get("direct_open_status"), record.get("direct_page_opened"),
                record.get("source_page_lines", {}).get("start") if isinstance(record.get("source_page_lines"), dict) else None,
                record.get("source_page_lines", {}).get("end") if isinstance(record.get("source_page_lines"), dict) else None,
            )
            if actual != expected:
                errors.append(f"{task_id}: source sense/CEFR/access provenance mismatch at record {i}")
            parsed = urlparse(str(record.get("url", "")))
            if parsed.scheme != "https" or not parsed.hostname or record.get("publisher_source") is not True:
                errors.append(f"{task_id}: invalid or non-publisher source URL at record {i}")
            if record.get("observed_on") != OBSERVED:
                errors.append(f"{task_id}: source observation date mismatch at record {i}")
            if opened and (status != "HTTP_200_OK" or not open_ref or line_start is None or line_end is None):
                errors.append(f"{task_id}: direct inspection requires HTTP 200 and line range")
            if not opened and status == "HTTP_200_OK":
                errors.append(f"{task_id}: successful direct page status cannot be marked unopened")

    if set(row.get("task_id") for row in packet_rows if isinstance(row, dict)) != set(EXPECTED):
        errors.append("packet task ID set does not match expected three targets")
    if "not independent signoff" not in note.lower() or "not signoff" not in note.lower() or "NOT PERFORMED" not in note:
        errors.append("research note must disclose non-independent scope and unperformed WordNet audit")
    if "No CEFR level, shortlist definition, Myanmar meaning or example was changed." not in note:
        errors.append("research note must disclose that shortlist content was not changed")
    return errors


def main():
    errors = audit()
    if errors:
        for error in errors:
            print("C1 source packet audit FAILED:", error)
        raise SystemExit(1)
    print("C1 spy/sacred/legendary author-side provenance valid; 3 rows remain held, 0 approvals.")
    return 0


if __name__ == "__main__":
    main()
