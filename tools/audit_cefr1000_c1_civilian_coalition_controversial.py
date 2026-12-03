#!/usr/bin/env python3
"""Fail-closed author-side audit for three C1 exact-sense/CEFR/POS research leads.

This audit validates frozen source linkage and continued editorial hold only.
It never performs independent review, approves a CEFR level, or grants release.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
PACKET = "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-CIVILIAN-COALITION-CONTROVERSIAL-TRIAGE.json"
NOTE = "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-CIVILIAN-COALITION-CONTROVERSIAL-TRIAGE.md"
SHORTLIST = "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS = "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
OBSERVED = "2026-12-01"
SHORTLIST_SHA = "475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA = "d9b5dc04b3632ee263a6332b53f9c0d7b5990726"
CURRENT_TASKS_SHA = "b69eb17ce4bef363c774024439c2e2f928e68500"
METHOD_URL = "https://www.oxfordlearnersdictionaries.com/about/wordlists/cefr"

EXPECTED = {
    "CEFR1000-C1-0830": {
        "word": "coalition", "pos": "noun",
        "disposition": "CONDITIONAL_C1_SENSE_SUPPORT_ONLY_FOR_POLITICAL_PARTY_GOVERNMENT_SENSE",
        "sources": {
            "https://dictionary.cambridge.org/dictionary/learner-english/coalition":
                ("noun", None, "NO_EXPLICIT_CEFR_LABEL_OBSERVED"),
            "https://dictionary.cambridge.org/dictionary/english/coalition":
                ("noun", None, "NO_EXPLICIT_CEFR_LABEL_OBSERVED"),
            "https://www.oxfordlearnersdictionaries.com/definition/english/coalition":
                ("noun", "C1", "TOPIC_TAG_ATTACHED_TO_SENSE_1_ONLY"),
        },
        "extra_task_urls": [METHOD_URL],
    },
    "CEFR1000-C1-0829": {
        "word": "civilian", "pos": "noun",
        "disposition": "C1_CHALLENGED_BY_CAMBRIDGE_C2_EXACT_NOUN; OXFORD_C1_IS_ADJECTIVE_ONLY",
        "sources": {
            "https://dictionary.cambridge.org/dictionary/english/civilian":
                ("noun", "C2", "EXACT_NOUN_HEADWORD_LABEL"),
            "https://dictionary.cambridge.org/dictionary/essential-british-english/civilian":
                ("noun", None, "NO_EXPLICIT_CEFR_LABEL_OBSERVED"),
            "https://www.oxfordlearnersdictionaries.com/definition/english/civilian_1":
                ("noun", None, "NO_EXPLICIT_CEFR_LABEL_OBSERVED"),
            "https://www.oxfordlearnersdictionaries.com/definition/english/civilian_2":
                ("adjective", "C1", "RELATED_PART_OF_SPEECH_ONLY_NOT_TRANSFERABLE"),
        },
        "extra_task_urls": [],
    },
    "CEFR1000-C1-0831": {
        "word": "controversial", "pos": "adjective",
        "disposition": "C1_CHALLENGED_BY_CAMBRIDGE_AND_OXFORD_B2",
        "sources": {
            "https://dictionary.cambridge.org/dictionary/learner-english/controversial":
                ("adjective", "B2", "EXACT_ADJECTIVE_SENSE_LABEL"),
            "https://dictionary.cambridge.org/dictionary/english/controversial":
                ("adjective", "B2", "EXACT_ADJECTIVE_SENSE_LABEL"),
            "https://www.oxfordlearnersdictionaries.com/definition/english/controversial":
                ("adjective", "B2", "TOPIC_TAGS_FOR_EXACT_ADJECTIVE_ENTRY"),
        },
        "extra_task_urls": [],
    },
}

REVIEW_FLAGS = (
    "reviewed_english", "reviewed_burmese", "reviewed_example",
    "reviewed_level", "reviewed_pronunciation", "release_approved",
)
TASK_REVIEW_FIELDS = (
    "english_definition_review", "myanmar_meaning_review",
    "original_example_review", "exact_sense_cefr_review", "pronunciation_review",
)
LEVELS = ("A1", "A2", "B1", "B2", "C1")


def git_blob_sha(path: Path) -> str:
    raw = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()


def read_json(root: Path, relative: str):
    return json.loads((root / relative).read_text(encoding="utf-8"))


def valid_publisher_url(url: object) -> bool:
    if not isinstance(url, str) or any(ch.isspace() for ch in url):
        return False
    try:
        parsed = urlparse(url)
        return (
            parsed.scheme == "https"
            and parsed.hostname in ("dictionary.cambridge.org", "www.oxfordlearnersdictionaries.com")
            and not parsed.username and not parsed.password
        )
    except ValueError:
        return False


def audit(root: Path = ROOT) -> list[str]:
    root = Path(root)
    errors: list[str] = []
    try:
        packet = read_json(root, PACKET)
        shortlist = read_json(root, SHORTLIST)
        tasks_data = read_json(root, TASKS)
        note = (root / NOTE).read_text(encoding="utf-8")
    except (OSError, UnicodeError, ValueError, TypeError, json.JSONDecodeError) as exc:
        return [f"cannot load packet or frozen inputs: {exc}"]

    for key, expected in {
        "schema_version": 1,
        "project": "Burmese English Academy CEFR 1000",
        "branch": "cefr-5000-bilingual-qa-staging",
        "status": "AUTHOR_SIDE_PUBLISHER_RESEARCH_ONLY_NOT_INDEPENDENT_SIGNOFF",
        "author_side_only": True,
        "independent_review": False,
        "approval": False,
        "observed_on": OBSERVED,
        "shortlist_path": SHORTLIST,
        "shortlist_blob_sha": SHORTLIST_SHA,
        "review_tasks_path": TASKS,
        "review_tasks_blob_sha": TASKS_SHA,
        "release_effect": "NO_SHORTLIST_CHANGE_NO_REVIEW_STATUS_CHANGE_NO_APPROVAL_NO_DEPLOYMENT",
    }.items():
        if packet.get(key) != expected:
            errors.append(f"packet provenance/status mismatch: {key}")

    if git_blob_sha(root / SHORTLIST) != SHORTLIST_SHA:
        errors.append("frozen shortlist blob SHA mismatch")
    if git_blob_sha(root / TASKS) != CURRENT_TASKS_SHA:
        errors.append("review-task blob SHA mismatch")
    if tasks_data.get("source_shortlist_blob_sha") != SHORTLIST_SHA:
        errors.append("review-task inventory is not bound to frozen shortlist")

    rows = shortlist.get("entries")
    task_rows = tasks_data.get("tasks")
    if not isinstance(rows, list) or len(rows) != 1000:
        return errors + ["frozen shortlist must contain exactly 1000 entries"]
    if not isinstance(task_rows, list) or len(task_rows) != 1000:
        return errors + ["review-task inventory must contain exactly 1000 tasks"]
    for level in LEVELS:
        if sum(1 for row in rows if isinstance(row, dict) and row.get("level") == level) != 200:
            errors.append(f"{level}: frozen shortlist count is not 200")
        if sum(1 for row in task_rows if isinstance(row, dict) and row.get("level") == level) != 200:
            errors.append(f"{level}: review-task count is not 200")
    if len({row.get("word", "").casefold() for row in rows if isinstance(row, dict) and isinstance(row.get("word"), str)}) != 1000:
        errors.append("frozen shortlist headwords are not casefold-unique")

    summary = {
        "entries": 3,
        "publisher_source_records": 10,
        "explicit_exact_target_cefr_labels": 5,
        "observed_cefr_label_records": 6,
        "related_pos_cefr_labels": 1,
        "exact_sense_cefr_challenges": 2,
        "scope_or_sense_attachment_warnings": 1,
        "direct_publisher_page_inspections": 0,
        "independent_approvals": 0,
    }
    if packet.get("summary") != summary:
        errors.append("source packet summary or zero-approval count mismatch")

    methods = packet.get("methodology_sources")
    if not isinstance(methods, list) or len(methods) != 1 or not isinstance(methods[0], dict):
        errors.append("exactly one Oxford CEFR methodology record is required")
    else:
        method = methods[0]
        method_fields = {
            "publisher": "Oxford University Press",
            "url": METHOD_URL,
            "observed_on": OBSERVED,
            "retrieval_method": "WEB_SEARCH_RESULT_EXTRACT",
            "direct_open_status": "HTTP_403_FORBIDDEN",
        }
        for field, expected_value in method_fields.items():
            actual_value = method.get(field)
            if isinstance(actual_value, str):
                actual_value = actual_value.strip()
            if actual_value != expected_value:
                errors.append(f"Oxford CEFR methodology field mismatch: {field}")
        if type(method.get("direct_page_opened")) is not bool or method.get("direct_page_opened") is not False:
            errors.append("Oxford CEFR methodology must retain direct_page_opened=false")
        method_note = " ".join(str(method.get("note", "")).lower().split())
        if "not a word-level cefr label" not in method_note:
            errors.append("Oxford CEFR methodology must distinguish list alignment from word-level CEFR labels")

    task_by_id = {row.get("task_id"): row for row in task_rows if isinstance(row, dict)}
    shortlist_by_key = {(row.get("level"), row.get("word")): row for row in rows if isinstance(row, dict)}
    packet_rows = packet.get("entries")
    if not isinstance(packet_rows, list) or len(packet_rows) != 3:
        return errors + ["exactly three C1 source-research entries are required"]

    seen: set[str] = set()
    source_count = 0
    for row in packet_rows:
        if not isinstance(row, dict):
            errors.append("packet entry is not an object")
            continue
        task_id = row.get("task_id")
        if task_id in seen:
            errors.append(f"duplicate packet task ID: {task_id}")
            continue
        seen.add(task_id)
        spec = EXPECTED.get(task_id)
        if spec is None:
            errors.append(f"unexpected packet task ID: {task_id}")
            continue
        word, pos = spec["word"], spec["pos"]
        if (
            row.get("headword"), row.get("level"), row.get("part_of_speech"), row.get("cefr_disposition")
        ) != (word, "C1", pos, spec["disposition"]):
            errors.append(f"{task_id}: headword/POS/level/disposition mismatch")

        frozen = shortlist_by_key.get(("C1", word))
        task = task_by_id.get(task_id)
        if not isinstance(frozen, dict) or not isinstance(task, dict):
            errors.append(f"{task_id}: frozen shortlist entry or review task missing")
            continue
        snapshot = {
            "english_definition": frozen.get("english_definition"),
            "burmese_meaning": frozen.get("burmese_meaning"),
            "example_sentence": frozen.get("example_sentence"),
        }
        if row.get("shortlist_snapshot") != snapshot:
            errors.append(f"{task_id}: frozen bilingual/example snapshot mismatch")
        for field in ("source_path", "source_index", "source_blob_sha"):
            if row.get(field) != frozen.get(field) or task.get(field) != frozen.get(field):
                errors.append(f"{task_id}: {field} differs from frozen shortlist")
        if task.get("headword") != word or task.get("level") != "C1" or task.get("part_of_speech") != pos:
            errors.append(f"{task_id}: canonical review-task identity mismatch")
        if frozen.get("editorial_hold") is not True or any(frozen.get(flag) is not False for flag in REVIEW_FLAGS):
            errors.append(f"{task_id}: frozen shortlist hold/review flags changed")
        if frozen.get("status") != "PROVISIONAL_SHORTLIST_INDEPENDENT_REVIEW_PENDING":
            errors.append(f"{task_id}: shortlist is no longer provisional")
        if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False:
            errors.append(f"{task_id}: task is no longer pending/unapproved")
        if any(task.get(field) != "PENDING" for field in TASK_REVIEW_FIELDS):
            errors.append(f"{task_id}: review dimension was changed")
        if task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None:
            errors.append(f"{task_id}: reviewer identity/signature must remain unset")

        sources = row.get("source_evidence")
        expected_sources = spec["sources"]
        if not isinstance(sources, list) or len(sources) != len(expected_sources):
            errors.append(f"{task_id}: publisher source count mismatch")
            continue
        seen_urls: set[str] = set()
        task_urls = set(spec["extra_task_urls"])
        for source in sources:
            if not isinstance(source, dict):
                errors.append(f"{task_id}: malformed publisher source")
                continue
            url = source.get("url")
            if url in seen_urls:
                errors.append(f"{task_id}: duplicate publisher source URL")
                continue
            seen_urls.add(url)
            task_urls.add(url)
            expected_source = expected_sources.get(url)
            if expected_source is None:
                errors.append(f"{task_id}: unexpected publisher URL")
                continue
            expected_pos, expected_cefr, expected_scope = expected_source
            actual = (source.get("exact_part_of_speech"), source.get("cefr_label"), source.get("cefr_scope"))
            if actual != (expected_pos, expected_cefr, expected_scope):
                errors.append(f"{task_id}: exact POS/CEFR/sense-scope mismatch for {url}")
            if source.get("exact_headword") != word or source.get("surface_form") != word:
                errors.append(f"{task_id}: publisher source headword mismatch")
            if not valid_publisher_url(url):
                errors.append(f"{task_id}: publisher URL is not HTTPS/allowlisted")
            if source.get("observed_on") != OBSERVED or source.get("retrieval_method") != "WEB_SEARCH_RESULT_EXTRACT":
                errors.append(f"{task_id}: source date/retrieval provenance mismatch")
            if source.get("direct_page_opened") is not False or source.get("direct_open_status") not in ("HTTP_403_FORBIDDEN", "NOT_ATTEMPTED"):
                errors.append(f"{task_id}: search extract cannot claim direct page inspection")
            if source.get("publisher_source") is not True or not str(source.get("source_role", "")).startswith("PUBLISHER_"):
                errors.append(f"{task_id}: publisher source role misclassified")
            if not isinstance(source.get("source_search_result_ref"), str) or not source["source_search_result_ref"].startswith("turn"):
                errors.append(f"{task_id}: search-result provenance reference missing")
        urls = task.get("source_evidence_urls")
        if not isinstance(urls, list) or len(urls) != len(task_urls) or set(urls) != task_urls:
            errors.append(f"{task_id}: task source URL list differs from evidence packet")
        if task.get("source_observed_on") != OBSERVED:
            errors.append(f"{task_id}: task source observation date mismatch")
        for url in task_urls:
            if url not in note:
                errors.append(f"{task_id}: source URL missing from human-readable note")

        for field in ("english_example_triage", "myanmar_editorial_triage_unapproved", "reviewer_task"):
            if not isinstance(row.get(field), str) or not row[field].strip():
                errors.append(f"{task_id}: missing {field}")
        if "independent human reviewer" not in row.get("reviewer_task", "").lower():
            errors.append(f"{task_id}: independent human review requirement missing")
        if row.get("editorial_hold") is not True or row.get("independent_review_pending") is not True or row.get("independent_approval") is not False:
            errors.append(f"{task_id}: author-side row must remain held and unapproved")
        provenance = row.get("wordnet_and_named_entity_provenance")
        if (
            not isinstance(provenance, dict)
            or provenance.get("wordnet_version") is not None
            or provenance.get("wordnet_synset_id") is not None
            or provenance.get("wordnet_derived_cefr") is not False
            or provenance.get("historical_wordnet_audit") != "NOT_PERFORMED"
        ):
            errors.append(f"{task_id}: WordNet must not supply CEFR and historical audit limitation must remain explicit")
        if not isinstance(provenance, dict) or not str(provenance.get("named_entity_sense_review", "")).strip():
            errors.append(f"{task_id}: named-entity/homonym review limitation missing")
        if task_id not in note:
            errors.append(f"{task_id}: human-readable note does not reference task")
        source_count += len(sources)

    if seen != set(EXPECTED):
        errors.append("packet task set does not match the three expected C1 tasks")
    if source_count != 10:
        errors.append("exactly ten publisher source records are required")
    civilian = next((x for x in packet_rows if isinstance(x, dict) and x.get("task_id") == "CEFR1000-C1-0829"), {})
    if "adjective" not in str(civilian.get("english_example_triage", "")).lower():
        errors.append("civilian noun/adjective example-POS mismatch must remain disclosed")
    coalition = next((x for x in packet_rows if isinstance(x, dict) and x.get("task_id") == "CEFR1000-C1-0830"), {})
    if "broader" not in str(coalition.get("english_example_triage", "")).lower():
        errors.append("coalition broad-definition/specific-example sense mismatch must remain disclosed")
    return errors


if __name__ == "__main__":
    result = audit()
    if result:
        for error in result:
            print("C1 civilian/coalition/controversial source audit FAILED:", error)
        raise SystemExit(1)
    print("PASS: three C1 exact-sense/CEFR research rows and 10 publisher sources are source-bound.")
    print("PASS: coalition sense scope, civilian POS/C2 conflict and controversial B2 challenge remain explicit.")
    print("PASS: source URLs/dates match the review tasks; all three remain held and unapproved.")
    print("RESEARCH ONLY: 0 independent approvals; no direct publisher page inspection, audio, iPhone or release signoff.")
