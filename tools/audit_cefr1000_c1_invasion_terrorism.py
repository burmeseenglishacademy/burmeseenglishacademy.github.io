#!/usr/bin/env python3
"""Read-only source/provenance audit for two C1 military/political noun conflicts.

This packet records author-side publisher observations only. It never approves
CEFR placement, bilingual content, independent review, audio or release.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
PACKET = "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-INVASION-TERRORISM-B2-CONFLICTS.json"
NOTE = "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-INVASION-TERRORISM-B2-CONFLICTS.md"
SHORTLIST = "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS = "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
OBSERVED = "2026-12-01"

EXPECTED = {
    "CEFR1000-C1-0821": {
        "word": "terrorism", "pos": "noun", "index": 260,
        "sources": {
            "https://dictionary.cambridge.org/dictionary/learner-english/terrorism": (
                "Cambridge University Press & Assessment — Cambridge Learner's Dictionary",
                "PUBLISHER_DICTIONARY_ENTRY", "B2", "EXACT_SENSE_WORD_LEVEL",
                "turn827322search0", "turn619088view0", "HTTP_403_FORBIDDEN", False, None, None),
            "https://www.oxfordlearnersdictionaries.co.uk/topic/war-and-conflict": (
                "Oxford University Press — Oxford Learner's Dictionaries",
                "PUBLISHER_TOPIC_DICTIONARY_LIST", "B2", "TOPIC_DICTIONARY_WORD_LEVEL",
                "turn472621search17", "turn754747view0", "HTTP_200_OK", True, 4199, 4201),
            "https://www.oxfordlearnersdictionaries.co.uk/external/pdf/wordlists/oxford-3000-5000/The_Oxford_5000_by_CEFR_level.pdf": (
                "Oxford University Press — The Oxford 5000 by CEFR level", "PUBLISHER_CEFR_WORD_LIST", "B2",
                "OXFORD_5000_B2_SECTION_WORD_LIST_ENTRY",
                "turn512172search3", "turn197901view0", "HTTP_200_OK", True, 449, 449),
        },
    },
    "CEFR1000-C1-0835": {
        "word": "invasion", "pos": "noun", "index": 279,
        "sources": {
            "https://dictionary.cambridge.org/us/dictionary/learner-english/invasion": (
                "Cambridge University Press & Assessment — Cambridge Learner's Dictionary",
                "PUBLISHER_DICTIONARY_ENTRY", "B2", "EXACT_SENSE_WORD_LEVEL",
                "turn827322search1", "turn137691view0", "HTTP_403_FORBIDDEN", False, None, None),
            "https://dictionary.cambridge.org/us/dictionary/english/invasion": (
                "Cambridge University Press & Assessment — Cambridge Advanced Learner's Dictionary",
                "PUBLISHER_DICTIONARY_ENTRY", "B2", "EXACT_SENSE_WORD_LEVEL",
                "turn827322search2", "turn619088view1", "HTTP_403_FORBIDDEN", False, None, None),
            "https://www.oxfordlearnersdictionaries.co.uk/topic/war-and-conflict": (
                "Oxford University Press — Oxford Learner's Dictionaries",
                "PUBLISHER_TOPIC_DICTIONARY_LIST", "B2", "TOPIC_DICTIONARY_WORD_LEVEL",
                "turn472621search17", "turn754747view0", "HTTP_200_OK", True, 2424, 2426),
            "https://www.oxfordlearnersdictionaries.co.uk/external/pdf/wordlists/oxford-3000-5000/The_Oxford_5000_by_CEFR_level.pdf": (
                "Oxford University Press — The Oxford 5000 by CEFR level", "PUBLISHER_CEFR_WORD_LIST", "B2",
                "OXFORD_5000_B2_SECTION_WORD_LIST_ENTRY",
                "turn512172search3", "turn197901view0", "HTTP_200_OK", True, 294, 294),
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
    if packet.get("observed_on") != OBSERVED:
        errors.append("unexpected or missing observation date")
    if packet.get("release_effect") != "NO_SHORTLIST_CHANGE_NO_REVIEW_STATUS_CHANGE_NO_APPROVAL_NO_DEPLOYMENT":
        errors.append("release effect must remain no-change/no-approval/no-deployment")

    try:
        shortlist_sha = git_blob_sha(root / SHORTLIST)
    except OSError:
        shortlist_sha = ""
    if packet.get("shortlist_blob_sha") != shortlist_sha:
        errors.append("shortlist_blob_sha does not match actual frozen shortlist blob")
    # review_tasks_blob_sha is a capture-time provenance pointer. The shared
    # task inventory grows append-only; this audit binds the two target rows below.
    captured_tasks_sha = packet.get("review_tasks_blob_sha")
    if not isinstance(captured_tasks_sha, str) or len(captured_tasks_sha) != 40 or any(c not in "0123456789abcdef" for c in captured_tasks_sha):
        errors.append("review_tasks_blob_sha must remain a valid capture-time Git SHA-1")
    try:
        shortlist_sha = git_blob_sha(root / SHORTLIST)
    except OSError:
        shortlist_sha = ""
    if tasks_data.get("source_shortlist_blob_sha") != shortlist_sha:
        errors.append("review-task inventory is not bound to the frozen shortlist")

    methods = packet.get("methodology_sources")
    if not isinstance(methods, list) or not any(
        isinstance(m, dict)
        and m.get("url") == "https://www.oxfordlearnersdictionaries.com/about/wordlists/cefr"
        and m.get("observed_on") == OBSERVED
        and m.get("source_search_result_ref") == "turn472621search0"
        and m.get("direct_open_attempt_ref") == "turn754747view2"
        and m.get("direct_open_status") == "HTTP_403_FORBIDDEN"
        for m in methods
    ):
        errors.append("Oxford CEFR methodology source and access limitation are missing")

    task_rows = tasks_data.get("tasks")
    shortlist_rows = shortlist.get("entries")
    if not isinstance(task_rows, list) or not isinstance(shortlist_rows, list):
        return errors + ["shortlist entries and review tasks must be arrays"]
    task_by_id = {r.get("task_id"): r for r in task_rows if isinstance(r, dict)}
    shortlist_by_key = {(r.get("level"), r.get("word")): r for r in shortlist_rows if isinstance(r, dict)}
    if len(shortlist_rows) != 1000:
        errors.append("frozen shortlist must contain exactly 1000 entries")
    for level in ("A1", "A2", "B1", "B2", "C1"):
        if sum(1 for r in shortlist_rows if isinstance(r, dict) and r.get("level") == level) != 200:
            errors.append(f"{level} frozen shortlist count is not 200")

    rows = packet.get("entries")
    if not isinstance(rows, list) or len(rows) != 2:
        return errors + ["exactly two C1 conflict rows are required"]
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
            word, "C1", pos, "CONFLICT_C1_VS_B2"
        ):
            errors.append(f"{task_id}: headword/POS/level/disposition mismatch")

        task = task_by_id.get(task_id)
        entry = shortlist_by_key.get(("C1", word))
        if not isinstance(task, dict) or not isinstance(entry, dict):
            errors.append(f"{task_id}: frozen shortlist entry or review task missing")
            continue
        if sum(1 for r in shortlist_rows if isinstance(r, dict) and str(r.get("word", "")).strip().casefold() == word.casefold()) != 1:
            errors.append(f"{task_id}: same-headword cross-level uniqueness check failed")
        if row.get("source_path") != entry.get("source_path") or row.get("source_index") != entry.get("source_index") or row.get("source_blob_sha") != entry.get("source_blob_sha"):
            errors.append(f"{task_id}: research row source batch binding mismatch")
        if row.get("source_path") != "draft/A2-C1-EDITORIAL-STARTER.json" or row.get("source_index") != spec["index"] or row.get("source_blob_sha") != "b04dd85db5cfae131c25aa4c73109778991b6fdc":
            errors.append(f"{task_id}: expected source batch path/index/blob mismatch")
        for field in ("source_path", "source_index", "source_blob_sha"):
            if task.get(field) != entry.get(field):
                errors.append(f"{task_id}: review task {field} differs from frozen shortlist")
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
        if task_id == "CEFR1000-C1-0835":
            expected_urls = [
                "https://dictionary.cambridge.org/dictionary/english/invasion",
                "https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/The_Oxford_5000.pdf",
            ]
            if task.get("source_evidence_urls") != expected_urls or task.get("source_observed_on") != "2026-12-03":
                errors.append(f"{task_id}: author-side source pointer/date mismatch")
        elif task.get("source_evidence_urls") != [] or task.get("source_observed_on") is not None:
            errors.append(f"{task_id}: task-level source fields changed without a matching author-side evidence update")
        if row.get("editorial_hold") is not True or row.get("independent_review_pending") is not True or row.get("independent_approval") is not False:
            errors.append(f"{task_id}: research row must remain held and unapproved")

        sources = row.get("source_evidence")
        expected_sources = spec["sources"]
        if not isinstance(sources, list) or len(sources) != len(expected_sources):
            errors.append(f"{task_id}: publisher source record count mismatch")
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
            publisher, role, label, scope, search_ref, open_ref, open_status, direct_opened, line_start, line_end = expected_source
            parsed = urlparse(url)
            if parsed.scheme != "https" or parsed.hostname not in {"dictionary.cambridge.org", "www.oxfordlearnersdictionaries.co.uk"}:
                errors.append(f"{task_id}: publisher host is not allowlisted")
            if source.get("publisher") != publisher or source.get("source_role") != role:
                errors.append(f"{task_id}: publisher/source-role mismatch")
            if source.get("exact_headword") != word or source.get("surface_form") != word or source.get("exact_part_of_speech") != pos:
                errors.append(f"{task_id}: source exact headword/POS mismatch")
            if source.get("cefr_label") != label or source.get("cefr_scope") != scope:
                errors.append(f"{task_id}: source CEFR label/scope mismatch")
            if source.get("observed_on") != OBSERVED:
                errors.append(f"{task_id}: source observation date mismatch")
            if source.get("source_search_result_ref") != search_ref or source.get("direct_open_attempt_ref") != open_ref:
                errors.append(f"{task_id}: source search/open provenance mismatch")
            if source.get("direct_page_opened") is not direct_opened or source.get("direct_open_status") != open_status:
                errors.append(f"{task_id}: direct-page access status misrepresented")
            if source.get("publisher_source") is not True:
                errors.append(f"{task_id}: publisher source status must be true")
            if url == "https://www.oxfordlearnersdictionaries.co.uk/external/pdf/wordlists/oxford-3000-5000/The_Oxford_5000_by_CEFR_level.pdf":
                if source.get("line_range_start") != line_start or source.get("line_range_end") != line_end:
                    errors.append(f"{task_id}: Oxford 5000 PDF headword line range mismatch")
                if source.get("cefr_section_heading_line_start") != 3 or source.get("cefr_section_heading_line_end") != 5:
                    errors.append(f"{task_id}: Oxford 5000 PDF B2 section heading locator mismatch")
                if source.get("retrieval_method") != "DIRECT_PDF_TEXT_INSPECTION":
                    errors.append(f"{task_id}: Oxford 5000 PDF retrieval method mismatch")
            elif line_start is None:
                if "line_range_start" in source or "line_range_end" in source:
                    errors.append(f"{task_id}: unexpected line range on search-indexed source")
                if source.get("retrieval_method") != "WEB_SEARCH_RESULT_EXTRACT":
                    errors.append(f"{task_id}: Cambridge retrieval method mismatch")
            else:
                if source.get("line_range_start") != line_start or source.get("line_range_end") != line_end:
                    errors.append(f"{task_id}: Oxford topic-page line range mismatch")
                if source.get("retrieval_method") != "DIRECT_TOPIC_PAGE_AND_FIND":
                    errors.append(f"{task_id}: Oxford topic-page retrieval method mismatch")
            if url not in note or task_id not in note:
                errors.append(f"{task_id}: source URL/task ID absent from human-readable note")
        if seen_urls != set(expected_sources):
            errors.append(f"{task_id}: required publisher sources are incomplete")

        wn = row.get("wordnet_and_named_entity_provenance")
        if not isinstance(wn, dict) or wn.get("wordnet_version") is not None or wn.get("wordnet_synset_id") is not None or wn.get("wordnet_derived_cefr") is not False:
            errors.append(f"{task_id}: WordNet must not supply a CEFR label")
        if not isinstance(wn, dict) or wn.get("historical_wordnet_audit") != "NOT_PERFORMED":
            errors.append(f"{task_id}: historical WordNet audit must remain explicitly open")
        if not isinstance(wn, dict) or "project-wide" not in wn.get("named_entity_sense_review", ""):
            errors.append(f"{task_id}: project-wide named-entity/homonym audit status is missing")
        if not isinstance(row.get("cross_level_and_lexical_risks"), list) or not any("B2" in x and "C1" in x for x in row["cross_level_and_lexical_risks"] if isinstance(x, str)):
            errors.append(f"{task_id}: explicit C1/B2 cross-level conflict is missing")

    if seen != set(EXPECTED):
        errors.append("both canonical C1 task IDs must be present exactly once")
    for phrase in ("not independent signoff", "No shortlist level was changed", "no deployment"):
        if phrase.casefold() not in note.casefold():
            errors.append(f"human-readable note must explicitly disclose: {phrase}")
    for key in ("shortlist_blob_sha", "review_tasks_blob_sha", "source_batch_blob_sha"):
        value = packet.get(key)
        if not isinstance(value, str) or value not in note:
            errors.append(f"human-readable note has stale or missing {key}")

    summary = packet.get("summary")
    if not isinstance(summary, dict) or summary.get("entries") != 2 or summary.get("publisher_source_records") != 7 or summary.get("explicit_b2_level_labels") != 7 or summary.get("direct_publisher_page_inspections") != 2 or summary.get("independent_approvals") != 0:
        errors.append("packet summary counts are incorrect")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    errors = audit(args.root)
    if errors:
        print("BLOCK: C1 invasion/terrorism research packet integrity failed")
        for error in errors:
            print(f"- {error}")
        return 1
    print("PASS: two C1 exact-sense B2 conflicts are source-bound; all holds remain; 0 independent approvals; NO DEPLOY")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
