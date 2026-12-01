#!/usr/bin/env python3
"""Fail-closed integrity audit for B2 author-side CEFR-1000 research leads.

This script validates provenance and pending-state boundaries. It never edits or
promotes review/approval fields and never treats author-side research as signoff.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[2]
SHORTLIST_PATH = ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH = ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-01-B2-CORE-EXACT-SENSE-TRIAGE.json"
SHORTLIST_SHA = "475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA = "bc21f1d56331bc6bd691a91c36e87336333b4e95"
PACKET_DATE = "2026-12-01"
EXPECTED = {
    "personality": ("CEFR1000-B2-0601", "noun"),
    "relief": ("CEFR1000-B2-0602", "noun"),
    "resistance": ("CEFR1000-B2-0603", "noun"),
    "retail": ("CEFR1000-B2-0604", "noun"),
    "shame": ("CEFR1000-B2-0605", "noun"),
    "somewhat": ("CEFR1000-B2-0606", "adverb"),
    "surely": ("CEFR1000-B2-0607", "adverb"),
    "absolute": ("CEFR1000-B2-0608", "adjective"),
    "advertising": ("CEFR1000-B2-0609", "noun"),
    "constant": ("CEFR1000-B2-0610", "adjective"),
}
EXPECTED_OBSERVATIONS = {
    "personality": {
        ("Cambridge University Press", "https://dictionary.cambridge.org/dictionary/learner-english/personality", "B2", "EXACT_SENSE_CEFR"),
        ("Oxford University Press", "https://www.oxfordlearnersdictionaries.com/definition/english/personality", None, "NO_CEFR_LABEL_ON_DICTIONARY_ENTRY"),
    },
    "relief": {
        ("Cambridge University Press", "https://dictionary.cambridge.org/dictionary/learner-english/relief", "B2", "EXACT_SENSE_CEFR"),
        ("Oxford University Press", "https://www.oxfordlearnersdictionaries.com/wordlists/oxford3000-5000?dataset=english&level=b2&list=ox3000", "B2", "HEADWORD_POS_ONLY"),
    },
    "resistance": {
        ("Cambridge University Press", "https://dictionary.cambridge.org/dictionary/learner-english/resistance", None, "NO_EXPLICIT_CEFR_LABEL"),
        ("Oxford University Press", "https://www.oxfordlearnersdictionaries.com/definition/english/resistance", None, "NO_CEFR_LABEL_TOPIC_TAG_IS_NOT_CEFR"),
    },
    "retail": {
        ("Cambridge University Press", "https://dictionary.cambridge.org/dictionary/english/retail", None, "NO_EXPLICIT_CEFR_LABEL"),
        ("Oxford University Press", "https://www.oxfordlearnersdictionaries.com/wordlists/oxford3000-5000", "B2", "HEADWORD_POS_ONLY"),
    },
    "shame": {
        ("Cambridge University Press", "https://dictionary.cambridge.org/dictionary/english/shame", "C1", "EXACT_SENSE_CEFR"),
        ("Oxford University Press", "https://www.oxfordlearnersdictionaries.com/wordlists/oxford3000-5000?dataset=english&level=a2&list=ox3000", "B2", "HEADWORD_POS_ONLY"),
        ("Cambridge University Press", "https://dictionary.cambridge.org/us/dictionary/learner-english/shame", None, "NO_EXPLICIT_CEFR_LABEL_FOR_GUILT_SENSE_IN_OBSERVED_EXTRACT"),
    },
    "somewhat": {
        ("Cambridge University Press", "https://dictionary.cambridge.org/dictionary/english/somewhat", "C1", "EXACT_SENSE_CEFR"),
        ("Oxford University Press", "https://www.oxfordlearnersdictionaries.com/definition/english/somewhat", "A2", "WORDLIST_NEARBY_HEADWORD_POS_LABEL"),
        ("Oxford University Press", "https://www.oxfordlearnersdictionaries.com/wordlists/oxford3000-5000", "B2", "UNRESOLVED_CONTRADICTORY_SEARCH_INDEX_SNIPPET"),
    },
    "surely": {
        ("Cambridge University Press", "https://dictionary.cambridge.org/dictionary/english/surely", "B2", "EXACT_SENSE_CEFR"),
        ("Oxford University Press", "https://www.oxfordlearnersdictionaries.com/definition/english/surely", None, "NO_CEFR_LABEL_TOPIC_TAG_IS_NOT_CEFR"),
    },
    "absolute": {
        ("Cambridge University Press", "https://dictionary.cambridge.org/dictionary/learner-english/absolute", "B2", "EXACT_SENSE_CEFR"),
        ("Oxford University Press", "https://www.oxfordlearnersdictionaries.com/wordlists/oxford3000-5000", "B2", "HEADWORD_POS_ONLY"),
    },
    "advertising": {
        ("Cambridge University Press", "https://dictionary.cambridge.org/us/dictionary/learner-english/advertising", "B2", "EXACT_SENSE_CEFR"),
        ("Oxford University Press", "https://www.oxfordlearnersdictionaries.com/wordlists/oxford3000-5000?dataset=english&level=a2&list=ox3000", "A2", "HEADWORD_POS_ONLY"),
        ("Oxford University Press", "https://www.oxfordlearnersdictionaries.com/us/definition/english/advertising", None, "NO_CEFR_LABEL_ON_DICTIONARY_ENTRY"),
    },
    "constant": {
        ("Cambridge University Press", "https://dictionary.cambridge.org/dictionary/learner-english/constant", "B2", "EXACT_SENSE_CEFR"),
        ("Cambridge University Press", "https://dictionary.cambridge.org/dictionary/english/constant", "C2", "SEPARATE_SENSE_CEFR"),
        ("Oxford University Press", "https://www.oxfordlearnersdictionaries.com/definition/english/constant_1", None, "NO_CEFR_LABEL_ON_DICTIONARY_ENTRY"),
    },
}
ALLOWED_HOSTS = {"dictionary.cambridge.org", "www.oxfordlearnersdictionaries.com"}
REVIEW_FLAGS = ("reviewed_english", "reviewed_burmese", "reviewed_example",
                "reviewed_level", "reviewed_pronunciation", "release_approved")
TASK_REVIEW_FIELDS = ("english_definition_review", "myanmar_meaning_review",
                      "original_example_review", "exact_sense_cefr_review",
                      "pronunciation_review", "named_entity_review",
                      "legacy_wordnet_provenance_review", "cross_level_conflict_review",
                      "unsubstantiated_cefr_risk_review")


def read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"{path.name} must contain a JSON object")
    return value


def git_blob_sha(path: Path) -> str:
    raw = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\\0" + raw).hexdigest()


def validate_data(shortlist: dict[str, Any], tasks: dict[str, Any],
                  packet: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    frozen = packet.get("frozen_inputs", {})
    provenance = packet.get("provenance", {})
    if packet.get("scope") != "CEFR-1000 ONLY":
        errors.append("packet scope mismatch")
    if packet.get("status") != "AUTHOR_SIDE_RESEARCH_LEADS_ONLY_NOT_INDEPENDENT_VERIFICATION":
        errors.append("packet must remain author-side only")
    if packet.get("created_on") != PACKET_DATE or provenance.get("observed_on") != PACKET_DATE:
        errors.append("packet observation date mismatch")
    if frozen.get("shortlist_blob_sha") != SHORTLIST_SHA or frozen.get("review_tasks_blob_sha") != TASKS_SHA:
        errors.append("frozen input blob pin mismatch")
    if shortlist.get("scope_target") != {"A1": 200, "A2": 200, "B1": 200, "B2": 200, "C1": 200}:
        errors.append("shortlist target scope changed")
    if len(shortlist.get("entries", [])) != 1000:
        errors.append("shortlist total must remain 1,000")
    if len(tasks.get("tasks", [])) != 1000:
        errors.append("review task total must remain 1,000")

    records = packet.get("records")
    if not isinstance(records, list) or len(records) != len(EXPECTED):
        return errors + ["packet must contain exactly ten B2 records"]
    by_word = {r.get("headword"): r for r in records if isinstance(r, dict)}
    if set(by_word) != set(EXPECTED):
        errors.append("packet headword set mismatch")
    if len(by_word) != len(records):
        errors.append("duplicate packet headword detected")

    entries = [e for e in shortlist.get("entries", []) if isinstance(e, dict)]
    task_by_id = {t.get("task_id"): t for t in tasks.get("tasks", []) if isinstance(t, dict)}
    for word, (task_id, pos) in EXPECTED.items():
        record = by_word.get(word)
        if not record:
            continue
        if (record.get("task_id"), record.get("part_of_speech")) != (task_id, pos):
            errors.append(f"{word}: task/POS pin mismatch")
        entry_matches = [e for e in entries if e.get("word") == word and e.get("level") == "B2" and e.get("part_of_speech") == pos]
        if len(entry_matches) != 1:
            errors.append(f"{word}: expected one frozen B2 shortlist entry")
            continue
        entry = entry_matches[0]
        snap = record.get("shortlist_snapshot", {})
        expected_snap = {"english_definition": entry.get("english_definition"),
                         "burmese_meaning": entry.get("burmese_meaning"),
                         "example_sentence": entry.get("example_sentence")}
        if snap != expected_snap:
            errors.append(f"{word}: shortlist bilingual/example snapshot mismatch")
        if entry.get("editorial_hold") is not True:
            errors.append(f"{word}: editorial hold removed")
        for flag in REVIEW_FLAGS:
            if entry.get(flag) is not False:
                errors.append(f"{word}: shortlist review flag {flag} is not false")

        task = task_by_id.get(task_id)
        if not task or task.get("headword") != word or task.get("level") != "B2" or task.get("part_of_speech") != pos:
            errors.append(f"{word}: review task linkage mismatch")
            continue
        if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False:
            errors.append(f"{word}: review task is not pending/unapproved")
        if task.get("reviewer_assigned") is not None or task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None:
            errors.append(f"{word}: reviewer identity/signature must remain unset")
        for field in TASK_REVIEW_FIELDS:
            if task.get(field) != "PENDING":
                errors.append(f"{word}: task field {field} is not PENDING")

        if record.get("status") != "AUTHOR_SIDE_OBSERVATION_NOT_REVIEWED":
            errors.append(f"{word}: record status must remain author-side/not reviewed")
        if record.get("independent_review_status") != "NOT_REVIEWED" or record.get("independent_reviewer") is not None:
            errors.append(f"{word}: independent reviewer state was fabricated")
        if record.get("independent_signoff") is not False or record.get("release_approval") is not False:
            errors.append(f"{word}: independent signoff/approval must remain false")

        observations = record.get("source_observations", [])
        observed = {(o.get("publisher"), o.get("source_url"), o.get("cefr_label"), o.get("label_scope"))
                    for o in observations if isinstance(o, dict)}
        if observed != EXPECTED_OBSERVATIONS[word]:
            errors.append(f"{word}: pinned publisher observation/CEFR label set mismatch")
        record_urls = {o.get("source_url") for o in observations if isinstance(o, dict)}
        if not record_urls.issubset(set(task.get("source_evidence_urls", []))):
            errors.append(f"{word}: packet source URL missing from review task")
        if task.get("source_observed_on") != PACKET_DATE:
            errors.append(f"{word}: task source observation date mismatch")
        for obs in observations:
            if not isinstance(obs, dict):
                errors.append(f"{word}: malformed source observation")
                continue
            if obs.get("direct_page_access") != "NOT_CONFIRMED":
                errors.append(f"{word}: direct publisher access cannot be promoted")
            parsed = urlparse(str(obs.get("source_url", "")))
            if parsed.scheme != "https" or parsed.hostname not in ALLOWED_HOSTS:
                errors.append(f"{word}: source URL must be an official Cambridge/Oxford HTTPS URL")
            scope = str(obs.get("label_scope", ""))
            if ("TOPIC_TAG_IS_NOT_CEFR" in scope or scope == "NO_EXPLICIT_CEFR_LABEL") and obs.get("cefr_label") is not None:
                errors.append(f"{word}: non-CEFR taxonomy/no-label observation must not carry a CEFR label")

    wordnet = packet.get("legacy_wordnet_context", {})
    if wordnet.get("status") != "NOT_MAPPED_REFERENCE_ONLY" or wordnet.get("headword_synset_mapping_performed") is not False or wordnet.get("synset_ids") != []:
        errors.append("WordNet context must remain reference-only with no headword synset mapping")
    named = packet.get("named_entity_screening", {})
    if named.get("status") != "NOT_PERFORMED_INDEPENDENT_REVIEW_REQUIRED":
        errors.append("named-entity screening must not be claimed complete")
    boundary = packet.get("global_review_boundary", {})
    if boundary.get("independent_reviewer") is not None or boundary.get("independent_signoff") is not False:
        errors.append("global independent review boundary was changed")
    if boundary.get("all_records_not_reviewed") is not True or boundary.get("all_release_approvals_false") is not True or boundary.get("editorial_hold_must_remain") is not True:
        errors.append("global pending/hold boundary must remain fail-closed")
    if provenance.get("direct_page_access") != "NOT_CONFIRMED" or provenance.get("independent_signoff") is not False or provenance.get("independent_reviewer") is not None:
        errors.append("packet provenance must not claim direct access or independent signoff")
    counts = packet.get("counts", {})
    if counts.get("records") != 10 or counts.get("independent_approvals") != 0 or counts.get("cambridge_exact_sense_b2_leads") != 6:
        errors.append("packet summary counts mismatch")
    return errors


def main() -> int:
    shortlist = read_json(SHORTLIST_PATH)
    tasks = read_json(TASKS_PATH)
    packet = read_json(PACKET_PATH)
    errors = []
    if git_blob_sha(SHORTLIST_PATH) != SHORTLIST_SHA:
        errors.append("shortlist Git blob SHA mismatch")
    if git_blob_sha(TASKS_PATH) != TASKS_SHA:
        errors.append("review-task Git blob SHA mismatch")
    errors.extend(validate_data(shortlist, tasks, packet))
    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1
    print("PASS: B2 author-side source packet integrity; ten exact task links; official source URLs; CEFR scope; bilingual/example snapshots; all review and approval states remain pending.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
