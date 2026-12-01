#!/usr/bin/env python3
"""Fail-closed integrity audit for the B1 author-side exact-sense research packet."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
SHORTLIST_PATH = ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH = ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-01-B1-FOUNDATIONAL-EXACT-SENSE-TRIAGE.json"
SHORTLIST_SHA = "475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA = "d359cbe47e4ea334fa931efe3fbdde0fa1214928"
SOURCE_SHA = "b04dd85db5cfae131c25aa4c73109778991b6fdc"
OBSERVED = "2026-12-01"
WORDNET_URLS = {
    "https://wordnet.princeton.edu/",
    "https://wordnet.princeton.edu/documentation/wnintro3wn",
    "https://wordnet.princeton.edu/documentation/wn1wn",
}
EXPECTED = {
    "weekend": ("CEFR1000-B1-0403", "noun"),
    "rich": ("CEFR1000-B1-0435", "adjective"),
    "machine": ("CEFR1000-B1-0442", "noun"),
    "band": ("CEFR1000-B1-0415", "noun"),
    "worst": ("CEFR1000-B1-0414", "adjective"),
    "cash": ("CEFR1000-B1-0405", "noun"),
    "trip": ("CEFR1000-B1-0444", "noun"),
    "ship": ("CEFR1000-B1-0413", "noun"),
    "basic": ("CEFR1000-B1-0445", "adjective"),
    "grow": ("CEFR1000-B1-0441", "verb"),
}
EXPECTED_SOURCE_LABELS = {
    "weekend": {"Cambridge University Press": "A1", "Oxford University Press": "A1"},
    "rich": {"Cambridge University Press": "A2"},
    "machine": {"Cambridge University Press": "A2"},
    "band": {"Cambridge University Press": "A1"},
    "worst": {"Cambridge University Press": "A2", "Oxford University Press": "A2"},
    "cash": {"Cambridge University Press": "A2"},
    "trip": {"Cambridge University Press": "A2"},
    "ship": {"Cambridge University Press": "A2"},
    "basic": {"Cambridge University Press": "B1"},
    "grow": {"Cambridge University Press": "A2"},
}
EXPECTED_SOURCE_URLS = {
    "weekend": {"Cambridge University Press": "https://dictionary.cambridge.org/dictionary/english/weekend", "Oxford University Press": "https://www.oxfordlearnersdictionaries.com/wordlists/oxford3000-5000"},
    "rich": {"Cambridge University Press": "https://dictionary.cambridge.org/dictionary/english/rich"},
    "machine": {"Cambridge University Press": "https://dictionary.cambridge.org/us/dictionary/learner-english/machine"},
    "band": {"Cambridge University Press": "https://dictionary.cambridge.org/us/dictionary/learner-english/band"},
    "worst": {"Cambridge University Press": "https://dictionary.cambridge.org/dictionary/learner-english/worst", "Oxford University Press": "https://www.oxfordlearnersdictionaries.com/wordlists/oxford3000-5000"},
    "cash": {"Cambridge University Press": "https://dictionary.cambridge.org/dictionary/learner-english/cash"},
    "trip": {"Cambridge University Press": "https://dictionary.cambridge.org/dictionary/english/trip"},
    "ship": {"Cambridge University Press": "https://dictionary.cambridge.org/uk/dictionary/english/ship"},
    "basic": {"Cambridge University Press": "https://dictionary.cambridge.org/dictionary/learner-english/basic"},
    "grow": {"Cambridge University Press": "https://dictionary.cambridge.org/dictionary/learner-english/grow"},
}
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
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()


def validate_data(shortlist: dict[str, Any], tasks: dict[str, Any],
                  packet: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    frozen = packet.get("frozen_inputs", {})
    provenance = packet.get("provenance", {})
    if packet.get("scope") != "CEFR-1000 ONLY":
        errors.append("packet scope mismatch")
    if packet.get("status") != "AUTHOR_SIDE_RESEARCH_LEADS_ONLY_NOT_INDEPENDENT_VERIFICATION":
        errors.append("packet must remain author-side research only")
    if packet.get("created_on") != OBSERVED or provenance.get("observed_on") != OBSERVED:
        errors.append("observation date mismatch")
    if frozen.get("shortlist_blob_sha") != SHORTLIST_SHA or frozen.get("review_tasks_blob_sha") != TASKS_SHA:
        errors.append("frozen input blob pin mismatch")
    if provenance.get("independent_reviewer") is not None:
        errors.append("author-side packet must not name an independent reviewer")
    if provenance.get("independent_signoff") is not False or provenance.get("author_side_only") is not True:
        errors.append("author-side packet must explicitly deny independent signoff")

    legacy = packet.get("legacy_wordnet_context", {})
    if legacy.get("status") != "OFFICIAL_REFERENCE_CONTEXT_ONLY_NO_HEADWORD_SYNSET_MAPPING_CLAIMED":
        errors.append("WordNet context must remain reference-only with no headword mapping claim")
    if legacy.get("observed_on") != OBSERVED or legacy.get("headword_synset_mapping_performed") is not False:
        errors.append("WordNet observation date or no-mapping boundary is invalid")
    if legacy.get("independent_review_status") != "NOT_REVIEWED":
        errors.append("WordNet context must not imply independent review")
    wordnet_sources = legacy.get("source_observations", [])
    if len(wordnet_sources) != len(WORDNET_URLS):
        errors.append("expected three official WordNet reference observations")
    observed_wordnet_urls = set()
    for source in wordnet_sources:
        url = source.get("source_url")
        if source.get("publisher") != "Princeton WordNet" or url not in WORDNET_URLS:
            errors.append("WordNet source must be one of the pinned official Princeton references")
        observed_wordnet_urls.add(url)
        if source.get("direct_page_access") != "CONFIRMED":
            errors.append("WordNet reference must preserve its direct-page inspection status")
        if not source.get("observation") or not source.get("locator"):
            errors.append("WordNet reference observation/locator is missing")
    if observed_wordnet_urls != WORDNET_URLS:
        errors.append("WordNet reference URL set does not match the pinned official sources")

    entries = shortlist.get("entries", [])
    task_list = tasks.get("tasks", [])
    entry_by_key = {(x.get("level"), x.get("word"), x.get("part_of_speech"),
                     x.get("source_path"), x.get("source_index"), x.get("source_blob_sha")): x
                    for x in entries if isinstance(x, dict)}
    task_by_id = {x.get("task_id"): x for x in task_list if isinstance(x, dict)}
    records = packet.get("records", [])
    if len(records) != len(EXPECTED):
        errors.append(f"expected {len(EXPECTED)} B1 records, got {len(records)}")
    seen_ids: set[str] = set()
    seen_words: set[str] = set()
    challenged = 0
    aligned = 0

    for rec in records:
        word = rec.get("headword")
        task_id = rec.get("task_id")
        if word in seen_words or task_id in seen_ids:
            errors.append(f"duplicate B1 record: {word}/{task_id}")
        seen_words.add(word)
        seen_ids.add(task_id)
        expected = EXPECTED.get(word)
        if expected is None or (task_id, rec.get("part_of_speech")) != expected:
            errors.append(f"{word}: unexpected headword/task/POS binding")
        if rec.get("candidate_level") != "B1":
            errors.append(f"{word}: candidate level changed")
        if rec.get("source_observed_on") != OBSERVED:
            errors.append(f"{word}: source observation date missing")
        if rec.get("provenance") != "AUTHOR_SIDE_CAMBRIDGE_AND_OXFORD_SEARCH_INDEX_RESEARCH_ONLY":
            errors.append(f"{word}: provenance changed")
        if rec.get("independent_review_status") != "NOT_REVIEWED" or rec.get("independent_reviewer") is not None:
            errors.append(f"{word}: reviewer status/identity fabricated")
        if rec.get("independent_signoff") is not False:
            errors.append(f"{word}: independent signoff must remain false")
        if rec.get("editorial_hold") is not True or rec.get("release_approval") is not False:
            errors.append(f"{word}: editorial hold or approval boundary changed")

        src = rec.get("shortlist_source", {})
        key = ("B1", word, rec.get("part_of_speech"), src.get("source_path"),
               src.get("source_index"), src.get("source_blob_sha"))
        entry = entry_by_key.get(key)
        if entry is None:
            errors.append(f"{word}: shortlist pointer does not resolve")
        else:
            if src.get("source_blob_sha") != SOURCE_SHA:
                errors.append(f"{word}: unexpected starter source blob SHA")
            if entry.get("editorial_hold") is not True:
                errors.append(f"{word}: shortlist editorial hold removed")
            for flag in REVIEW_FLAGS:
                if entry.get(flag) is not False:
                    errors.append(f"{word}: shortlist flag {flag} is not false")
            if rec.get("shortlist_sense") != entry.get("english_definition"):
                errors.append(f"{word}: frozen English sense does not match shortlist")
            if rec.get("shortlist_myanmar_meaning") != entry.get("burmese_meaning"):
                errors.append(f"{word}: frozen Myanmar gloss does not match shortlist")
            if rec.get("shortlist_example") != entry.get("example_sentence"):
                errors.append(f"{word}: frozen example does not match shortlist")

        task = task_by_id.get(task_id)
        if task is None:
            errors.append(f"{word}: review task missing")
        else:
            if task.get("headword") != word or task.get("level") != "B1" or task.get("part_of_speech") != rec.get("part_of_speech"):
                errors.append(f"{word}: task headword/level/POS mismatch")
            for field in ("source_path", "source_index", "source_blob_sha"):
                if task.get(field) != src.get(field):
                    errors.append(f"{word}: task {field} mismatch")
            if task.get("shortlist_blob_sha") != SHORTLIST_SHA:
                errors.append(f"{word}: task shortlist pin mismatch")
            if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False:
                errors.append(f"{word}: review task is not pending/unapproved")
            if task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None:
                errors.append(f"{word}: reviewer identity/signature must remain absent")
            if task.get("source_observed_on") != OBSERVED:
                errors.append(f"{word}: task observation date mismatch")
            if set(task.get("source_evidence_urls", [])) != set(rec.get("source_urls", [])):
                errors.append(f"{word}: task source URLs do not match research packet")
            for field in TASK_REVIEW_FIELDS:
                if task.get(field) != "PENDING":
                    errors.append(f"{word}: task review field {field} is not pending")

        observations = rec.get("source_observations", [])
        urls = rec.get("source_urls", [])
        observed_urls = set()
        if not observations or not urls:
            errors.append(f"{word}: publisher source observations and URLs required")
        for source in observations:
            url = source.get("source_url", "")
            if not isinstance(url, str) or not url.startswith("https://"):
                errors.append(f"{word}: source URL must use HTTPS")
            publisher = source.get("publisher")
            if publisher == "Cambridge University Press":
                if not url.startswith("https://dictionary.cambridge.org/"):
                    errors.append(f"{word}: Cambridge source must use official Cambridge domain")
            elif publisher == "Oxford University Press":
                if url != "https://www.oxfordlearnersdictionaries.com/wordlists/oxford3000-5000":
                    errors.append(f"{word}: Oxford source must use the official Oxford 3000 wordlist")
            else:
                errors.append(f"{word}: unexpected publisher")
            if source.get("cefr_label") not in {"A1", "A2", "B1", "B2", "C1", "C2"}:
                errors.append(f"{word}: invalid or missing CEFR label")
            expected_label = EXPECTED_SOURCE_LABELS.get(word, {}).get(publisher)
            if expected_label != source.get("cefr_label"):
                errors.append(f"{word}: publisher CEFR label differs from the captured research record")
            expected_url = EXPECTED_SOURCE_URLS.get(word, {}).get(publisher)
            if expected_url != url:
                errors.append(f"{word}: publisher URL differs from the captured research record")
            if not source.get("exact_sense_summary") or not source.get("capture_method"):
                errors.append(f"{word}: exact-sense summary or capture provenance missing")
            if "search-index" not in source.get("capture_method", "").lower():
                errors.append(f"{word}: capture method must disclose search-index evidence")
            if source.get("direct_page_access") != "NOT_CONFIRMED":
                errors.append(f"{word}: direct page access must not be overstated")
            if source.get("sense_alignment") not in {"MATCHES_SHORTLIST_SENSE", "MATCHES_A2_COINS_AND_NOTES_SENSE",
                    "MATCHES_EXAMPLE_PLANT_SENSE", "HEADWORD_POS_ONLY_NOT_EXACT_SENSE"}:
                errors.append(f"{word}: invalid sense alignment")
            observed_urls.add(url)
        if observed_urls != set(urls):
            errors.append(f"{word}: source URL index does not match observations")

        assessment = rec.get("editorial_assessment")
        if assessment == "ALIGNS_B1_BASIC_ADJECTIVE_SENSE":
            aligned += 1
        elif isinstance(assessment, str) and assessment.startswith("CHALLENGED_"):
            challenged += 1
        else:
            errors.append(f"{word}: unrecognised editorial assessment")

        if "No historical WordNet mapping was inspected" not in rec.get("editorial_qa_observations", {}).get("legacy_wordnet_provenance", ""):
            errors.append(f"{word}: headword-specific WordNet mapping must remain explicitly unclaimed")

        editorial = rec.get("editorial_qa_observations", {})
        for field in ("english_definition_prompt", "myanmar_meaning_prompt",
                      "example_grammar_observation", "sense_disambiguation",
                      "legacy_wordnet_provenance", "named_entity_risk", "review_boundary"):
            if not isinstance(editorial.get(field), str) or not editorial[field].strip():
                errors.append(f"{word}: missing editorial observation {field}")

    if seen_words != set(EXPECTED):
        errors.append("packet headword set does not exactly match the ten expected B1 records")
    counts = packet.get("counts", {})
    if counts.get("records") != len(records):
        errors.append("record count metadata mismatch")
    if counts.get("challenged_or_ambiguous") != challenged:
        errors.append("challenged/ambiguous count metadata mismatch")
    if counts.get("clear_b1_sense_alignments") != aligned:
        errors.append("clear B1 alignment count metadata mismatch")
    if counts.get("independent_approvals") != 0:
        errors.append("independent approval count must remain zero")
    unique_urls = {u for r in records for u in r.get("source_urls", [])}
    if counts.get("unique_publisher_urls") != len(unique_urls):
        errors.append("unique publisher URL count metadata mismatch")
    return errors


def audit() -> list[str]:
    for path in (SHORTLIST_PATH, TASKS_PATH, PACKET_PATH):
        if not path.is_file():
            return [f"required file missing: {path.relative_to(ROOT)}"]
    packet = read_json(PACKET_PATH)
    errors = validate_data(read_json(SHORTLIST_PATH), read_json(TASKS_PATH), packet)
    frozen = packet.get("frozen_inputs", {})
    if git_blob_sha(SHORTLIST_PATH) != frozen.get("shortlist_blob_sha"):
        errors.append("actual shortlist Git blob hash does not match packet pin")
    if git_blob_sha(TASKS_PATH) != frozen.get("review_tasks_blob_sha"):
        errors.append("actual review-task Git blob hash does not match packet pin")
    return errors


if __name__ == "__main__":
    failures = audit()
    if failures:
        for item in failures:
            print("FAIL:", item)
        raise SystemExit(1)
    print("PASS: ten B1 source records resolve to frozen shortlist entries and pending review tasks.")
    print("PASS: official publisher URLs, exact-sense labels and dated capture provenance are retained.")
    print("PASS: all records remain author-side, on hold and unapproved.")
