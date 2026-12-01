#!/usr/bin/env python3
"""Read-only integrity audit for two C1 naval/treasury research leads.

This verifies source provenance and editorial-hold boundaries only. It never
approves vocabulary, CEFR placement, Myanmar wording, examples, audio or release.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
PACKET = "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-NAVAL-TREASURY-EXACT-SENSE-NAMED-ENTITY-TRIAGE.json"
NOTE = "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-NAVAL-TREASURY-EXACT-SENSE-NAMED-ENTITY-TRIAGE.md"
SHORTLIST = "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS = "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
HISTORICAL_TASKS_SHA = "d9b5dc04b3632ee263a6332b53f9c0d7b5990726"
CURRENT_TASKS_SHA = "83f03b8586f633df3a7252695d97b05ad354e47e"

EXPECTED = {
    "CEFR1000-C1-0814": {
        "word": "naval", "pos": "adjective", "disposition": "CONFLICT_C1_VS_C2",
        "sources": {
            "https://dictionary.cambridge.org/dictionary/english/naval": (
                "Cambridge University Press & Assessment", "PUBLISHER_DICTIONARY_ENTRY",
                "C2", "EXACT_SENSE_WORD_LEVEL", "naval", [], "turn561360search3", "turn292587view0"),
            "https://www.oxfordlearnersdictionaries.co.uk/us/definition/english/naval": (
                "Oxford University Press — Oxford Learner's Dictionaries",
                "PUBLISHER_DICTIONARY_ENTRY_WITH_TOPIC_TAG", "C1",
                "TOPIC_TAG_ON_EXACT_WORD_ENTRY", "naval", [], "turn561360search6", "turn292587view1"),
        },
    },
    "CEFR1000-C1-0822": {
        "word": "treasury", "pos": "noun",
        "disposition": "POTENTIAL_C1_VS_C2_NAMED_ENTITY_CASE_RISK",
        "sources": {
            "https://dictionary.cambridge.org/dictionary/english/treasury": (
                "Cambridge University Press & Assessment", "PUBLISHER_DICTIONARY_ENTRY",
                None, "EXACT_SENSE_ONLY_NO_VISIBLE_CEFR_LABEL", "the Treasury",
                ["treasury (American Dictionary)"], "turn561360search0", "turn292587view2"),
            "https://www.oxfordlearnersdictionaries.com/definition/english/treasury": (
                "Oxford University Press — Oxford Learner's Dictionaries",
                "PUBLISHER_DICTIONARY_ENTRY_WITH_TOPIC_TAG", "C2",
                "TOPIC_TAG_ON_EXACT_WORD_ENTRY", "the Treasury", [], "turn561360search7", "turn292587view3"),
        },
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


def git_blob_sha(path: Path) -> str:
    raw = path.read_bytes()
    header = b"blob " + str(len(raw)).encode("ascii") + b"\0"
    return hashlib.sha1(header + raw).hexdigest()


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def audit(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    try:
        packet = load_json(root / PACKET)
        shortlist = load_json(root / SHORTLIST)
        tasks_data = load_json(root / TASKS)
        note_text = (root / NOTE).read_text(encoding="utf-8")
        tasks_rows = tasks_data.get("tasks")
        shortlist_rows = shortlist.get("entries")
        if not isinstance(tasks_rows, list) or not isinstance(shortlist_rows, list):
            return ["shortlist entries and review tasks must be arrays"]
    except (OSError, ValueError, TypeError, json.JSONDecodeError) as exc:
        return [f"cannot load research packet or frozen inputs: {exc}"]

    if packet.get("schema_version") != 1 or packet.get("project") != "Burmese English Academy CEFR 1000":
        errors.append("unexpected packet schema or project")
    if packet.get("branch") != "cefr-5000-bilingual-qa-staging":
        errors.append("packet branch scope mismatch")
    if packet.get("status") != "AUTHOR_SIDE_RESEARCH_ONLY_NOT_APPROVAL" or packet.get("author_side_only") is not True:
        errors.append("packet must remain author-side research only")
    if packet.get("independent_review") is not False or packet.get("approval") is not False:
        errors.append("packet cannot claim independent review or approval")
    observed = packet.get("observed_on")
    if observed != "2026-12-01":
        errors.append("unexpected or missing observation date")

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
    if tasks_data.get("source_shortlist_blob_sha") != git_blob_sha(root / SHORTLIST):
        errors.append("review-task inventory is not bound to the frozen shortlist")

    methods = packet.get("methodology_sources")
    if not isinstance(methods, list) or not any(
        isinstance(m, dict)
        and m.get("url") == "https://www.oxfordlearnersdictionaries.com/about/wordlists/cefr"
        and m.get("observed_on") == observed
        for m in methods
    ):
        errors.append("dated Oxford CEFR methodology source is missing")

    task_by_id = {r.get("task_id"): r for r in tasks_rows if isinstance(r, dict)}
    shortlist_by_key = {
        (r.get("level"), r.get("word")): r for r in shortlist_rows if isinstance(r, dict)
    }
    rows = packet.get("entries")
    if not isinstance(rows, list) or len(rows) != len(EXPECTED):
        return errors + ["exactly two research rows are required"]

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
            word, "C1", pos, spec["disposition"]
        ):
            errors.append(f"{task_id}: headword/POS/level/disposition mismatch")

        task = task_by_id.get(task_id)
        entry = shortlist_by_key.get(("C1", word))
        if not isinstance(task, dict) or not isinstance(entry, dict):
            errors.append(f"{task_id}: frozen shortlist entry or review task missing")
            continue

        for field in ("source_path", "source_index", "source_blob_sha"):
            if row.get(field) != entry.get(field) or task.get(field) != entry.get(field):
                errors.append(f"{task_id}: {field} differs from frozen shortlist")
        if task.get("headword") != word or task.get("level") != "C1" or task.get("part_of_speech") != pos:
            errors.append(f"{task_id}: task identity does not match exact headword/POS")
        snapshot = row.get("shortlist_snapshot")
        expected_snapshot = {
            "english_definition": entry.get("english_definition"),
            "burmese_meaning": entry.get("burmese_meaning"),
            "example_sentence": entry.get("example_sentence"),
        }
        if snapshot != expected_snapshot:
            errors.append(f"{task_id}: frozen English/Myanmar/example snapshot mismatch")
        if entry.get("editorial_hold") is not True or any(entry.get(flag) is not False for flag in REVIEW_FLAGS):
            errors.append(f"{task_id}: shortlist editorial hold/review flags changed")
        if entry.get("status") != "PROVISIONAL_SHORTLIST_INDEPENDENT_REVIEW_PENDING":
            errors.append(f"{task_id}: shortlist is no longer provisional")
        if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False:
            errors.append(f"{task_id}: review task is no longer pending")
        if any(task.get(field) != "PENDING" for field in TASK_REVIEW_FIELDS):
            errors.append(f"{task_id}: a review dimension was changed")
        if task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None:
            errors.append(f"{task_id}: reviewer identity/signature must remain unset")
        if row.get("editorial_hold") is not True or row.get("independent_review_pending") is not True or row.get("independent_approval") is not False:
            errors.append(f"{task_id}: research row must remain held and unapproved")

        sources = row.get("source_evidence")
        expected_sources = spec["sources"]
        if not isinstance(sources, list) or len(sources) != len(expected_sources):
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
            publisher, role, label, scope, surface, additional_surfaces, search_ref, open_ref = expected_source
            parsed = urlparse(url)
            if parsed.scheme != "https" or parsed.hostname not in {
                "dictionary.cambridge.org", "www.oxfordlearnersdictionaries.com", "www.oxfordlearnersdictionaries.co.uk"
            }:
                errors.append(f"{task_id}: publisher host is not allowlisted")
            if source.get("publisher") != publisher or source.get("source_role") != role:
                errors.append(f"{task_id}: publisher/source-role mismatch")
            if source.get("exact_headword") != word or source.get("exact_part_of_speech") != pos:
                errors.append(f"{task_id}: source exact headword/POS mismatch")
            if source.get("surface_form") != surface or source.get("additional_surface_forms") != additional_surfaces:
                errors.append(f"{task_id}: source surface form mismatch")
            if source.get("source_search_result_ref") != search_ref:
                errors.append(f"{task_id}: source search-result provenance reference mismatch")
            if source.get("direct_open_attempt_ref") != open_ref or source.get("direct_open_status") != "HTTP_403_FORBIDDEN":
                errors.append(f"{task_id}: direct-open attempt/result provenance mismatch")
            if source.get("cefr_label") != label or source.get("cefr_scope") != scope:
                errors.append(f"{task_id}: source CEFR label/scope mismatch")
            if source.get("observed_on") != observed or source.get("retrieval_method") != "WEB_SEARCH_RESULT_EXTRACT":
                errors.append(f"{task_id}: source date/retrieval method mismatch")
            if source.get("direct_page_opened") is not False or source.get("publisher_source") is not True:
                errors.append(f"{task_id}: direct-page access or publisher status misrepresented")
            if url not in note_text or task_id not in note_text:
                errors.append(f"{task_id}: source URL/task ID absent from human-readable note")

        if seen_urls != set(expected_sources):
            errors.append(f"{task_id}: required publisher sources are incomplete")
        wn = row.get("wordnet_and_named_entity_provenance")
        if not isinstance(wn, dict) or wn.get("wordnet_version") is not None or wn.get("wordnet_synset_id") is not None or wn.get("wordnet_derived_cefr") is not False:
            errors.append(f"{task_id}: WordNet must not supply a CEFR label")
        if word == "treasury":
            if not isinstance(wn, dict) or "REQUIRED_FOR_THIS_ROW" not in str(wn.get("named_entity_sense_review", "")):
                errors.append("treasury: named-entity/lexical-unit review must remain explicitly required")
            risks = row.get("cross_level_and_lexical_risks")
            if not isinstance(risks, list) or not any("capitalization" in str(r).lower() for r in risks):
                errors.append("treasury: capitalization risk is missing")
        if not row.get("reviewer_task") or "independent human reviewer" not in row.get("reviewer_task", "").lower():
            errors.append(f"{task_id}: independent human review handoff is missing")
        if not row.get("english_example_triage") or not row.get("myanmar_editorial_triage_unapproved"):
            errors.append(f"{task_id}: English/example or Myanmar editorial triage is missing")

    if seen != set(EXPECTED):
        errors.append("research packet does not cover the two expected C1 tasks exactly")
    if "not direct-page verification" not in note_text.lower() and "not direct page verification" not in note_text.lower():
        errors.append("human-readable note must disclose search-extract limitation")
    if "not independent signoff" not in note_text.lower():
        errors.append("human-readable note must explicitly deny independent signoff")
    if "HTTP 403" not in note_text:
        errors.append("human-readable note must disclose direct publisher page HTTP 403 attempts")
    if "STAGING ONLY" not in note_text:
        errors.append("human-readable note must retain staging-only disposition")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    errors = audit(args.root.resolve())
    if errors:
        for error in errors:
            print("FAIL:", error)
        print(f"BLOCKED: {len(errors)} naval/treasury research packet check(s); no approval inferred")
        return 1
    print("PASS: naval C1/C2 source conflict and treasury named-entity/C2 risk bind to exact held C1 tasks and publisher URLs.")
    print("AUTHOR-SIDE ONLY: two rows, 0 independent approvals; no shortlist/task/review/audio/device/release fields changed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
