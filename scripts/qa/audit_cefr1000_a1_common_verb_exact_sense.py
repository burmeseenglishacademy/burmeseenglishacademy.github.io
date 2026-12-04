#!/usr/bin/env python3
"""Fail-closed integrity audit for A1 CEFR-1000 common-verb research leads."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[2]
SHORTLIST_PATH = ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH = ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-02-A1-COMMON-VERB-EXACT-SENSE-TRIAGE.json"
SHORTLIST_SHA = "475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA = "2a4a098a23910ebdf56d1507fe69e5d822848477"  # packet-era task snapshot
CURRENT_TASKS_SHA = "65eba56ded2367065c69c0aaf7e7a07a5eff2d72"
DATE = "2026-12-02"
ALLOWED_HOST = "dictionary.cambridge.org"
REVIEW_FIELDS = (
    "english_definition_review", "myanmar_meaning_review", "original_example_review",
    "exact_sense_cefr_review", "pronunciation_review", "named_entity_review",
    "legacy_wordnet_provenance_review", "cross_level_conflict_review",
    "unsubstantiated_cefr_risk_review",
)
EXPECTED = {
    "read": ("CEFR1000-A1-0031", "https://dictionary.cambridge.org/us/dictionary/english/read"),
    "want": ("CEFR1000-A1-0048", "https://dictionary.cambridge.org/dictionary/english/want"),
    "need": ("CEFR1000-A1-0050", "https://dictionary.cambridge.org/us/dictionary/english/need?topic=wanting-things"),
    "work": ("CEFR1000-A1-0053", "https://dictionary.cambridge.org/dictionary/learner-english/work"),
    "see": ("CEFR1000-A1-0046", "https://dictionary.cambridge.org/dictionary/english/see?topic=using-the-eyes"),
    "go": ("CEFR1000-A1-0049", "https://dictionary.cambridge.org/dictionary/english/go"),
    "have": ("CEFR1000-A1-0034", "https://dictionary.cambridge.org/dictionary/learner-english/have"),
    "know": ("CEFR1000-A1-0045", "https://dictionary.cambridge.org/dictionary/learner-english/know?q=know_1"),
    "like": ("CEFR1000-A1-0041", "https://dictionary.cambridge.org/dictionary/english/like?topic=also-extra-and-in-addition"),
    "love": ("CEFR1000-A1-0055", "https://dictionary.cambridge.org/us/dictionary/english/love"),
}


def read_json(path: Path) -> dict:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"{path.name} must contain a JSON object")
    return value


def git_blob_sha(path: Path) -> str:
    raw = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()


def validate_data(shortlist: dict, tasks: dict, packet: dict) -> list[str]:
    errors: list[str] = []
    levels = ("A1", "A2", "B1", "B2", "C1")
    if packet.get("scope") != "CEFR-1000 ONLY":
        errors.append("packet scope mismatch")
    if packet.get("status") != "AUTHOR_SIDE_RESEARCH_LEADS_ONLY_NOT_INDEPENDENT_VERIFICATION":
        errors.append("packet must remain author-side only")
    if packet.get("created_on") != DATE or packet.get("provenance", {}).get("observed_on") != DATE:
        errors.append("packet observation date mismatch")
    frozen = packet.get("frozen_inputs", {})
    if frozen.get("shortlist_blob_sha") != SHORTLIST_SHA or frozen.get("review_tasks_blob_sha") != TASKS_SHA:
        errors.append("frozen input SHA declaration mismatch")
    if shortlist.get("scope_target") != {level: 200 for level in levels}:
        errors.append("shortlist level targets changed")
    if len(shortlist.get("entries", [])) != 1000 or shortlist.get("counts_by_level") != {level: 200 for level in levels}:
        errors.append("shortlist is not exactly 1,000 entries / 200 per level")
    if len(tasks.get("tasks", [])) != 1000 or tasks.get("source_shortlist_blob_sha") != SHORTLIST_SHA:
        errors.append("review task manifest scope/provenance changed")
    if len({str(e.get("word", "")).casefold() for e in shortlist.get("entries", [])}) != 1000:
        errors.append("shortlist headwords are not globally unique")
    if len({(str(e.get("word", "")).casefold(), e.get("part_of_speech"), e.get("level")) for e in shortlist.get("entries", [])}) != 1000:
        errors.append("shortlist word/POS/level keys are not unique")
    if packet.get("provenance", {}).get("independent_reviewer") is not None:
        errors.append("packet cannot invent an independent reviewer")
    if packet.get("provenance", {}).get("independent_signoff") is not False or packet.get("provenance", {}).get("author_side_only") is not True:
        errors.append("packet must explicitly remain unsigned author-side research")
    if packet.get("provenance", {}).get("direct_page_access") != "NOT_CONFIRMED_HTTP_403_FOR_ALL_TEN":
        errors.append("direct-page-access provenance mismatch")
    if packet.get("legacy_wordnet_context", {}).get("headword_synset_mapping_performed") is not False:
        errors.append("packet must not claim WordNet mapping")
    if packet.get("named_entity_screening", {}).get("status") != "NOT_PERFORMED":
        errors.append("packet must not claim named-entity screening")
    if packet.get("cross_level_conflict_screening", {}).get("status") != "PARTIAL_SENSE_NOTES_ONLY":
        errors.append("packet must not claim a project-wide cross-level screen")

    records = packet.get("records", [])
    if not isinstance(records, list) or len(records) != len(EXPECTED):
        return errors + ["packet must contain exactly ten records"]
    by_word = {r.get("headword"): r for r in records if isinstance(r, dict)}
    if set(by_word) != set(EXPECTED) or len(by_word) != len(records):
        errors.append("packet headword set/uniqueness mismatch")

    entries = [e for e in shortlist.get("entries", []) if isinstance(e, dict)]
    task_by_id = {t.get("task_id"): t for t in tasks.get("tasks", []) if isinstance(t, dict)}
    for word, (task_id, source_url) in EXPECTED.items():
        record = by_word.get(word)
        if not record:
            continue
        if (record.get("task_id"), record.get("part_of_speech")) != (task_id, "verb"):
            errors.append(f"{word}: task/POS pin mismatch")
        matches = [e for e in entries if e.get("word") == word and e.get("level") == "A1" and e.get("part_of_speech") == "verb"]
        if len(matches) != 1:
            errors.append(f"{word}: expected exactly one A1 verb shortlist entry")
            continue
        entry = matches[0]
        snapshot = {
            "english_definition": entry.get("english_definition"),
            "burmese_meaning": entry.get("burmese_meaning"),
            "example_sentence": entry.get("example_sentence"),
        }
        if record.get("shortlist_snapshot") != snapshot:
            errors.append(f"{word}: shortlist snapshot mismatch")
        if entry.get("editorial_hold") is not True:
            errors.append(f"{word}: editorial hold removed")
        for flag in ("reviewed_english", "reviewed_burmese", "reviewed_example", "reviewed_level", "reviewed_pronunciation", "release_approved"):
            if entry.get(flag) is not False:
                errors.append(f"{word}: {flag} must remain false")

        task = task_by_id.get(task_id)
        if not task or task.get("headword") != word or task.get("level") != "A1" or task.get("part_of_speech") != "verb":
            errors.append(f"{word}: review task linkage mismatch")
            continue
        if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False:
            errors.append(f"{word}: task must remain pending and unapproved")
        if any(task.get(key) is not None for key in ("reviewer_assigned", "reviewer_identity", "reviewer_signed_at")):
            errors.append(f"{word}: reviewer identity/signature must remain unset")
        for field in REVIEW_FIELDS:
            if task.get(field) != "PENDING":
                errors.append(f"{word}: {field} must remain PENDING")
        if task.get("source_observed_on") != DATE:
            errors.append(f"{word}: task source date mismatch")
        if task.get("source_evidence_urls") != [source_url]:
            errors.append(f"{word}: exact source URL list mismatch")

        observations = record.get("source_observations", [])
        if not isinstance(observations, list) or len(observations) != 1:
            errors.append(f"{word}: exactly one Cambridge observation required")
            continue
        obs = observations[0]
        expected_obs = (source_url, DATE, "A1", "EXACT_SENSE_CEFR", "NOT_CONFIRMED_HTTP_403")
        actual_obs = (obs.get("source_url"), obs.get("observed_on"), obs.get("cefr_label"), obs.get("label_scope"), obs.get("direct_page_access"))
        if actual_obs != expected_obs:
            errors.append(f"{word}: Cambridge observation fields mismatch")
        if obs.get("publisher") != "Cambridge University Press" or obs.get("capture_method") != "OFFICIAL_SEARCH_RESULT_EXTRACT":
            errors.append(f"{word}: publisher/capture provenance mismatch")
        if not obs.get("search_extract"):
            errors.append(f"{word}: missing observed source extract")
        parsed = urlparse(str(obs.get("source_url", "")))
        if parsed.scheme != "https" or parsed.hostname != ALLOWED_HOST:
            errors.append(f"{word}: non-official Cambridge source URL")

        if record.get("status") != "AUTHOR_SIDE_OBSERVATION_NOT_REVIEWED" or record.get("independent_review_status") != "NOT_REVIEWED":
            errors.append(f"{word}: record must remain not reviewed")
        if record.get("independent_reviewer") is not None or record.get("independent_signoff") is not False or record.get("release_approval") is not False:
            errors.append(f"{word}: record must not claim reviewer, signoff or approval")
        if record.get("myanmar_qa", {}).get("current_gloss") != entry.get("burmese_meaning"):
            errors.append(f"{word}: Myanmar QA snapshot mismatch")
        if record.get("example_grammar_qa", {}).get("current_example") != entry.get("example_sentence"):
            errors.append(f"{word}: example QA snapshot mismatch")
        if not record.get("cross_level_and_sense_risks"):
            errors.append(f"{word}: missing sense/conflict risk notes")

    return errors


def main() -> int:
    shortlist = read_json(SHORTLIST_PATH)
    tasks = read_json(TASKS_PATH)
    packet = read_json(PACKET_PATH)
    if git_blob_sha(SHORTLIST_PATH) != SHORTLIST_SHA:
        print("ERROR: frozen shortlist blob SHA mismatch")
        return 1
    if git_blob_sha(TASKS_PATH) != CURRENT_TASKS_SHA:
        print("ERROR: frozen review-task blob SHA mismatch")
        return 1
    errors = validate_data(shortlist, tasks, packet)
    if errors:
        for error in errors:
            print("ERROR:", error)
        return 1
    print("PASS: 10 A1 verb source leads; exact-sense snapshots and pending independent-review boundaries intact.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
