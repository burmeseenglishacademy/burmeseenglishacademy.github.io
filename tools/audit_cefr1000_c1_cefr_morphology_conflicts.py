#!/usr/bin/env python3
"""Read-only author-side audit for C1 exact-sense CEFR/morphology research.

This validator checks provenance and prevents level transfer between related
forms. It never approves vocabulary, language content, CEFR placement or release.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKET = "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-CEFR-MORPHOLOGY-CONFLICTS.json"
NOTE = "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-CEFR-MORPHOLOGY-CONFLICTS.md"
SHORTLIST = "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS = "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
HISTORICAL_TASKS_SHA = "d9b5dc04b3632ee263a6332b53f9c0d7b5990726"
CURRENT_TASKS_SHA = "b69eb17ce4bef363c774024439c2e2f928e68500"
OBSERVED = "2026-12-01"

# URL -> (exact form, POS, CEFR label, scope, search ref, open ref,
#         direct-open status, direct page opened, line start, line end)
EXPECTED = {
    "CEFR1000-C1-0977": {
        "word": "conscientious", "pos": "adjective", "index": 29,
        "urls": [
            "https://dictionary.cambridge.org/dictionary/english/conscientious",
            "https://www.oxfordlearnersdictionaries.com/definition/english/conscientious",
            "https://www.oxfordlearnersdictionaries.com/topic/personal-qualities",
        ],
        "sources": {
            "https://dictionary.cambridge.org/dictionary/english/conscientious": (
                "conscientious", "adjective", "C1", "EXACT_HEADWORD_POS_ENTRY_LABEL",
                "turn333159search0", "turn736653view0", "HTTP_403_FORBIDDEN", False, None, None),
            "https://www.oxfordlearnersdictionaries.com/definition/english/conscientious": (
                "conscientious", "adjective", None, "NO_EXPLICIT_CEFR_LABEL_OBSERVED",
                "turn333159search12", "turn736653view1", "HTTP_403_FORBIDDEN", False, None, None),
            "https://www.oxfordlearnersdictionaries.com/topic/personal-qualities": (
                "conscientious", "adjective", "C1", "TOPIC_DICTIONARY_WORD_LEVEL",
                "turn352419search1", "turn736653view2", "HTTP_403_FORBIDDEN", False, None, None),
        },
    },
    "CEFR1000-C1-0961": {
        "word": "scrutinize", "pos": "verb", "index": 45,
        "urls": [
            "https://dictionary.cambridge.org/us/dictionary/english-korean/scrutinize",
            "https://www.oxfordlearnersdictionaries.com/definition/english/scrutinize",
        ],
        "sources": {
            "https://dictionary.cambridge.org/us/dictionary/english-korean/scrutinize": (
                "scrutinize", "verb", "C1", "EXACT_HEADWORD_POS_ENTRY_LABEL",
                "turn535345search1", "turn736653view3", "HTTP_403_FORBIDDEN", False, None, None),
            "https://www.oxfordlearnersdictionaries.com/definition/english/scrutinize": (
                "scrutinize", "verb", None, "NO_EXPLICIT_CEFR_LABEL_OBSERVED",
                "turn535345search0", "turn736653view4", "HTTP_403_FORBIDDEN", False, None, None),
        },
    },
    "CEFR1000-C1-0969": {
        "word": "ameliorate", "pos": "verb", "index": 21,
        "urls": [
            "https://dictionary.cambridge.org/us/dictionary/learner-english/ameliorate",
            "https://www.oxfordlearnersdictionaries.com/topic/change-cause-and-effect?sublist=cause_and_effect_t",
        ],
        "sources": {
            "https://dictionary.cambridge.org/us/dictionary/learner-english/ameliorate": (
                "ameliorate", "verb", None, "NO_EXPLICIT_CEFR_LABEL_OBSERVED",
                "turn333159search18", "turn736653view5", "HTTP_403_FORBIDDEN", False, None, None),
            "https://www.oxfordlearnersdictionaries.com/topic/change-cause-and-effect?sublist=cause_and_effect_t": (
                "ameliorate", "verb", "C2", "TOPIC_DICTIONARY_WORD_LEVEL",
                "turn352419search0", "turn453881view0", "HTTP_200_OK", True, 198, 200),
        },
    },
    "CEFR1000-C1-0962": {
        "word": "stringent", "pos": "adjective", "index": 46,
        "urls": [
            "https://dictionary.cambridge.org/dictionary/english/stringent",
            "https://www.oxfordlearnersdictionaries.com/topic/permission-and-obligation",
            "https://dictionary.cambridge.org/dictionary/english-chinese-traditional/stringency",
        ],
        "sources": {
            "https://dictionary.cambridge.org/dictionary/english/stringent": (
                "stringent", "adjective", None, "NO_EXPLICIT_CEFR_LABEL_OBSERVED",
                "turn333159search7", "turn736653view7", "HTTP_403_FORBIDDEN", False, None, None),
            "https://www.oxfordlearnersdictionaries.com/topic/permission-and-obligation": (
                "stringent", "adjective", "C2", "TOPIC_DICTIONARY_WORD_LEVEL",
                "turn352419search2", "turn736653view6", "HTTP_403_FORBIDDEN", False, None, None),
            "https://dictionary.cambridge.org/dictionary/english-chinese-traditional/stringency": (
                "stringency", "noun", "C1", "RELATED_DERIVED_FORM_ONLY_NOT_TRANSFERABLE",
                "turn950751search6", "turn356421view0", "HTTP_200_OK", True, 51, 61),
        },
    },
    "CEFR1000-C1-0964": {
        "word": "ubiquitous", "pos": "adjective", "index": 48,
        "urls": [
            "https://dictionary.cambridge.org/us/dictionary/learner-english/ubiquitous",
            "https://www.oxfordlearnersdictionaries.com/definition/english/ubiquitous",
            "https://dictionary.cambridge.org/dictionary/english-chinese-simplified/ubiquitously",
        ],
        "sources": {
            "https://dictionary.cambridge.org/us/dictionary/learner-english/ubiquitous": (
                "ubiquitous", "adjective", None, "NO_EXPLICIT_CEFR_LABEL_OBSERVED",
                "turn333159search16", "turn736653view8", "FETCH_ERROR", False, None, None),
            "https://www.oxfordlearnersdictionaries.com/definition/english/ubiquitous": (
                "ubiquitous", "adjective", None, "NO_EXPLICIT_CEFR_LABEL_OBSERVED",
                "turn333159search13", "turn736653view9", "HTTP_403_FORBIDDEN", False, None, None),
            "https://dictionary.cambridge.org/dictionary/english-chinese-simplified/ubiquitously": (
                "ubiquitously", "adverb", "C1", "RELATED_DERIVED_FORM_ONLY_NOT_TRANSFERABLE",
                "turn950751search1", "turn736653view8", "FETCH_ERROR", False, None, None),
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
    summary = packet.get("summary", {})
    if summary != {
        "entries": 5, "publisher_source_records": 13,
        "explicit_exact_target_cefr_labels": 5, "related_derived_form_cefr_labels": 2,
        "direct_publisher_page_inspections": 2, "independent_approvals": 0,
    }:
        errors.append("packet summary counts mismatch or approvals are nonzero")

    for key, rel in (("shortlist_blob_sha", SHORTLIST),):
        try:
            actual = git_blob_sha(root / rel)
        except OSError:
            actual = ""
        if packet.get(key) != actual:
            errors.append(f"{key} does not match actual frozen file blob")
    if packet.get("review_tasks_blob_sha") != HISTORICAL_TASKS_SHA:
        errors.append("historical review-task snapshot SHA mismatch")
    if git_blob_sha(root / TASKS) != CURRENT_TASKS_SHA:
        errors.append("review_tasks_blob_sha does not match actual frozen file blob")
    try:
        shortlist_sha = git_blob_sha(root / SHORTLIST)
    except OSError:
        shortlist_sha = ""
    if tasks_data.get("source_shortlist_blob_sha") != shortlist_sha:
        errors.append("review-task inventory is not bound to the frozen shortlist")

    rows = shortlist.get("entries")
    task_rows = tasks_data.get("tasks")
    if not isinstance(rows, list) or not isinstance(task_rows, list):
        return errors + ["shortlist entries and review tasks must be arrays"]
    if len(rows) != 1000 or len(task_rows) != 1000:
        errors.append("shortlist and review-task inventories must each contain exactly 1000 rows")
    for level in ("A1", "A2", "B1", "B2", "C1"):
        if sum(1 for r in rows if isinstance(r, dict) and r.get("level") == level) != 200:
            errors.append(f"{level} shortlist count is not 200")
        if sum(1 for r in task_rows if isinstance(r, dict) and r.get("level") == level) != 200:
            errors.append(f"{level} review-task count is not 200")

    task_by_id = {r.get("task_id"): r for r in task_rows if isinstance(r, dict)}
    shortlist_by_key = {(r.get("level"), r.get("word")): r for r in rows if isinstance(r, dict)}
    packet_rows = packet.get("entries")
    if not isinstance(packet_rows, list) or len(packet_rows) != 5:
        return errors + ["exactly five C1 research rows are required"]
    seen: set[str] = set()
    source_count = 0
    exact_labels = 0
    related_labels = 0
    direct_count = 0
    for row in packet_rows:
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
        if (row.get("headword"), row.get("level"), row.get("part_of_speech")) != (word, "C1", pos):
            errors.append(f"{task_id}: headword/POS/level mismatch")
        task = task_by_id.get(task_id)
        entry = shortlist_by_key.get(("C1", word))
        if not isinstance(task, dict) or not isinstance(entry, dict):
            errors.append(f"{task_id}: frozen shortlist entry or task missing")
            continue
        if sum(1 for r in rows if isinstance(r, dict) and str(r.get("word", "")).strip().casefold() == word.casefold()) != 1:
            errors.append(f"{task_id}: same-headword cross-level uniqueness failed")
        if (row.get("source_path"), row.get("source_index"), row.get("source_blob_sha")) != (entry.get("source_path"), entry.get("source_index"), entry.get("source_blob_sha")):
            errors.append(f"{task_id}: source-batch binding differs from frozen shortlist")
        if row.get("source_index") != spec["index"]:
            errors.append(f"{task_id}: expected source index mismatch")
        if task.get("headword") != word or task.get("level") != "C1" or task.get("part_of_speech") != pos:
            errors.append(f"{task_id}: review task identity mismatch")
        snapshot = {
            "english_definition": entry.get("english_definition"),
            "burmese_meaning": entry.get("burmese_meaning"),
            "example_sentence": entry.get("example_sentence"),
        }
        if row.get("shortlist_snapshot") != snapshot:
            errors.append(f"{task_id}: frozen bilingual/example snapshot mismatch")
        if entry.get("editorial_hold") is not True or any(entry.get(flag) is not False for flag in REVIEW_FLAGS):
            errors.append(f"{task_id}: shortlist editorial hold/review flags changed")
        if entry.get("status") != "PROVISIONAL_SHORTLIST_INDEPENDENT_REVIEW_PENDING":
            errors.append(f"{task_id}: shortlist is no longer provisional")
        if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False:
            errors.append(f"{task_id}: review task is no longer pending")
        if any(task.get(field) != "PENDING" for field in TASK_REVIEW_FIELDS):
            errors.append(f"{task_id}: review dimension is no longer pending")
        if task.get("reviewer_assigned") is not None or task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None:
            errors.append(f"{task_id}: reviewer assignment, identity or signature must remain unset")
        if task.get("source_observed_on") != OBSERVED or task.get("source_evidence_urls") != spec["urls"]:
            errors.append(f"{task_id}: dated author-side task source leads mismatch")
        if row.get("editorial_hold") is not True or row.get("independent_review_pending") is not True or row.get("independent_approval") is not False:
            errors.append(f"{task_id}: packet row must remain held and unapproved")
        provenance = row.get("wordnet_and_named_entity_provenance", {})
        if provenance.get("wordnet_version") is not None or provenance.get("wordnet_synset_id") is not None or provenance.get("wordnet_derived_cefr") is not False:
            errors.append(f"{task_id}: WordNet must not supply CEFR or be represented as audited")
        evidence = row.get("source_evidence")
        if not isinstance(evidence, list) or len(evidence) != len(spec["sources"]):
            errors.append(f"{task_id}: source evidence record count mismatch")
            continue
        by_url = {x.get("url"): x for x in evidence if isinstance(x, dict)}
        if set(by_url) != set(spec["sources"]):
            errors.append(f"{task_id}: unexpected or missing publisher URL")
            continue
        source_count += len(evidence)
        for url, expected in spec["sources"].items():
            source = by_url[url]
            (form, source_pos, label, scope, search_ref, open_ref, status, opened, line_start, line_end) = expected
            actual = (
                source.get("exact_headword"), source.get("exact_part_of_speech"),
                source.get("cefr_label"), source.get("cefr_scope"),
                source.get("source_search_result_ref"), source.get("direct_open_attempt_ref"),
                source.get("direct_open_status"), source.get("direct_page_opened"),
                source.get("line_range_start"), source.get("line_range_end"),
            )
            if actual != expected:
                errors.append(f"{task_id}: source sense/CEFR/access provenance mismatch for {url}")
            if source.get("surface_form") != form or source.get("observed_on") != OBSERVED or source.get("publisher_source") is not True:
                errors.append(f"{task_id}: source form/date/publisher provenance mismatch for {url}")
            if source.get("retrieval_method") != ("DIRECT_PAGE_INSPECTION" if opened else "SEARCH_INDEXED_EXTRACT"):
                errors.append(f"{task_id}: retrieval method misrepresents access for {url}")
            if url.endswith("/stringency") and (source.get("cefr_label_line_range_start"), source.get("cefr_label_line_range_end")) != (122, 122):
                errors.append(f"{task_id}: related noun C1 label line range is missing or altered")
            if label is not None:
                if scope == "RELATED_DERIVED_FORM_ONLY_NOT_TRANSFERABLE":
                    related_labels += 1
                    if source.get("transferable_to_target") is not False:
                        errors.append(f"{task_id}: derived-form CEFR must explicitly be non-transferable")
                else:
                    exact_labels += 1
            if opened:
                direct_count += 1
    if seen != set(EXPECTED):
        errors.append("research packet task coverage mismatch")
    if (source_count, exact_labels, related_labels, direct_count) != (13, 5, 2, 2):
        errors.append("actual source evidence counts differ from packet summary")

    for phrase in ("not independent signoff", "WordNet", "STAGING ONLY", "no shortlist changes", "no approval"):
        if phrase.casefold() not in note.casefold():
            errors.append(f"research note must explicitly state: {phrase}")
    for task_id, spec in EXPECTED.items():
        if task_id not in note or spec["word"] not in note:
            errors.append(f"research note omits {task_id}/{spec['word']}")
    return errors


if __name__ == "__main__":
    problems = audit()
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}")
        raise SystemExit(1)
    print("PASS: five C1 exact-sense/morphology research rows are source-bound, dated and author-side only; all remain held.")
