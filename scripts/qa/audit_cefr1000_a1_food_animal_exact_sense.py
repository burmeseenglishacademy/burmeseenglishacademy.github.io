#!/usr/bin/env python3
"""Fail-closed integrity audit for A1 CEFR-1000 author-side exact-sense leads."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[2]
SHORTLIST_PATH = ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH = ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-01-A1-FOOD-AND-ANIMAL-EXACT-SENSE-TRIAGE.json"
SHORTLIST_SHA = "475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA = "c58d1509e507ba5ccc4bf45968811512f164f59a"  # packet-era task snapshot
CURRENT_TASKS_SHA = "b69eb17ce4bef363c774024439c2e2f928e68500"
DATE = "2026-12-01"
OXFORD_PDF = "https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/The_Oxford_3000_by_CEFR_level.pdf"
ALLOWED_HOSTS = {"dictionary.cambridge.org", "www.oxfordlearnersdictionaries.com"}
REVIEW_FIELDS = (
    "english_definition_review", "myanmar_meaning_review", "original_example_review",
    "exact_sense_cefr_review", "pronunciation_review", "named_entity_review",
    "legacy_wordnet_provenance_review", "cross_level_conflict_review",
    "unsubstantiated_cefr_risk_review",
)
EXPECTED = {
    "bird": ("CEFR1000-A1-0181", 86, "https://dictionary.cambridge.org/dictionary/english/bird"),
    "cow": ("CEFR1000-A1-0184", 179, "https://dictionary.cambridge.org/dictionary/learner-english/cow"),
    "fish": ("CEFR1000-A1-0182", 299, "https://dictionary.cambridge.org/dictionary/learner-english/fish"),
    "bread": ("CEFR1000-A1-0187", 104, "https://dictionary.cambridge.org/dictionary/learner-english/bread"),
    "egg": ("CEFR1000-A1-0188", 235, "https://dictionary.cambridge.org/dictionary/learner-english/egg"),
    "milk": ("CEFR1000-A1-0189", 487, "https://dictionary.cambridge.org/dictionary/learner-english/milk"),
    "potato": ("CEFR1000-A1-0192", 622, "https://dictionary.cambridge.org/dictionary/learner-english/potato"),
    "soup": ("CEFR1000-A1-0193", 732, "https://dictionary.cambridge.org/dictionary/learner-english/soup"),
    "banana": ("CEFR1000-A1-0191", 60, "https://dictionary.cambridge.org/dictionary/learner-english/banana"),
    "rice": ("CEFR1000-A1-0186", 661, "https://dictionary.cambridge.org/dictionary/learner-english/rice"),
}

def read(path: Path) -> dict:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"{path.name} must be a JSON object")
    return value

def blob_sha(path: Path) -> str:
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
        errors.append("frozen input blob SHA mismatch")
    if shortlist.get("scope_target") != {level: 200 for level in levels} or len(shortlist.get("entries", [])) != 1000:
        errors.append("frozen 1,000-word shortlist scope changed")
    if len(tasks.get("tasks", [])) != 1000 or tasks.get("source_shortlist_blob_sha") != SHORTLIST_SHA:
        errors.append("review task manifest scope/provenance changed")
    if packet.get("provenance", {}).get("independent_reviewer") is not None or packet.get("provenance", {}).get("independent_signoff") is not False:
        errors.append("packet provenance must not claim independent review")
    if packet.get("provenance", {}).get("author_side_only") is not True:
        errors.append("packet must be author-side only")

    records = packet.get("records", [])
    if not isinstance(records, list) or len(records) != 10:
        return errors + ["packet must contain exactly ten records"]
    by_word = {r.get("headword"): r for r in records if isinstance(r, dict)}
    if set(by_word) != set(EXPECTED) or len(by_word) != len(records):
        errors.append("packet headword set/uniqueness mismatch")

    entries = [e for e in shortlist.get("entries", []) if isinstance(e, dict)]
    task_by_id = {t.get("task_id"): t for t in tasks.get("tasks", []) if isinstance(t, dict)}
    for word, (task_id, line, cam_url) in EXPECTED.items():
        record = by_word.get(word)
        if not record:
            continue
        if (record.get("task_id"), record.get("part_of_speech")) != (task_id, "noun"):
            errors.append(f"{word}: task/POS pin mismatch")
        matches = [e for e in entries if e.get("word") == word and e.get("level") == "A1" and e.get("part_of_speech") == "noun"]
        if len(matches) != 1:
            errors.append(f"{word}: expected exactly one A1 noun shortlist entry")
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
        if not task or task.get("headword") != word or task.get("level") != "A1" or task.get("part_of_speech") != "noun":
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

        expected_urls = {cam_url, OXFORD_PDF}
        if set(task.get("source_evidence_urls", [])) != expected_urls:
            errors.append(f"{word}: task source URL set mismatch")
        observations = record.get("source_observations", [])
        if not isinstance(observations, list) or len(observations) != 2:
            errors.append(f"{word}: exactly two publisher observations required")
            continue
        cam = next((o for o in observations if isinstance(o, dict) and o.get("publisher") == "Cambridge University Press"), None)
        ox = next((o for o in observations if isinstance(o, dict) and o.get("publisher") == "Oxford University Press"), None)
        if not cam or (cam.get("source_url"), cam.get("cefr_label"), cam.get("label_scope"), cam.get("direct_page_access")) != (cam_url, "A1", "EXACT_SENSE_CEFR", "NOT_CONFIRMED"):
            errors.append(f"{word}: Cambridge exact-sense A1 observation mismatch")
        if not ox or (ox.get("source_url"), ox.get("cefr_label"), ox.get("label_scope"), ox.get("direct_page_access")) != (OXFORD_PDF, "A1", "HEADWORD_POS_ONLY", "CONFIRMED"):
            errors.append(f"{word}: Oxford A1 headword/POS observation mismatch")
        if ox and ox.get("evidence_location") != f"Oxford 3000 by CEFR level PDF, A1 section, extracted line {line}.":
            errors.append(f"{word}: Oxford PDF evidence line mismatch")
        for observation in observations:
            if not isinstance(observation, dict):
                errors.append(f"{word}: malformed publisher observation")
                continue
            parsed = urlparse(str(observation.get("source_url", "")))
            if parsed.scheme != "https" or parsed.hostname not in ALLOWED_HOSTS:
                errors.append(f"{word}: non-official publisher URL")
            if observation.get("direct_page_access") not in ("NOT_CONFIRMED", "CONFIRMED"):
                errors.append(f"{word}: invalid direct-access provenance")
            if observation.get("label_scope") == "HEADWORD_POS_ONLY" and observation.get("sense_alignment") != "HEADWORD_POS_CORROBORATION_NOT_EXACT_SENSE_PROOF":
                errors.append(f"{word}: Oxford POS-only label misrepresented as exact-sense proof")

        if record.get("status") != "AUTHOR_SIDE_OBSERVATION_NOT_REVIEWED" or record.get("independent_review_status") != "NOT_REVIEWED":
            errors.append(f"{word}: record must remain not reviewed")
        if record.get("independent_reviewer") is not None or record.get("independent_signoff") is not False or record.get("release_approval") is not False:
            errors.append(f"{word}: record must not claim independent signoff/approval")
        if not record.get("myanmar_qa", {}).get("review_prompt") or not record.get("example_grammar_qa", {}).get("review_prompt"):
            errors.append(f"{word}: Myanmar/example reviewer prompts missing")
        if not isinstance(record.get("unresolved_risks"), list) or not record["unresolved_risks"]:
            errors.append(f"{word}: unresolved risks must be explicit")

    counts = packet.get("counts", {})
    if counts.get("records") != 10 or counts.get("cambridge_exact_sense_a1_alignments") != 10 or counts.get("oxford_a1_headword_pos_corroborations") != 10 or counts.get("independent_approvals") != 0:
        errors.append("packet counts mismatch")
    wordnet = packet.get("legacy_wordnet_context", {})
    if wordnet.get("headword_synset_mapping_performed") is not False or wordnet.get("synset_ids") != [] or wordnet.get("status") != "NOT_MAPPED_REFERENCE_ONLY":
        errors.append("WordNet mapping must remain explicitly unperformed")
    if packet.get("named_entity_screening", {}).get("status") != "NOT_PERFORMED_INDEPENDENT_REVIEW_REQUIRED":
        errors.append("named-entity screening must not be claimed complete")
    if packet.get("cross_level_conflict_screening", {}).get("status") != "PARTIAL_SENSE_RISKS_IDENTIFIED_NOT_PROJECT_WIDE":
        errors.append("cross-level screening scope must remain partial")
    if packet.get("unsubstantiated_cefr_risk_screening", {}).get("status") != "PUBLISHER_CORROBORATION_LEADS_ONLY_NOT_CEFR_CERTIFICATION":
        errors.append("publisher alignment must not be described as CEFR certification")
    return errors

def main() -> int:
    actual_short = blob_sha(SHORTLIST_PATH)
    actual_tasks = blob_sha(TASKS_PATH)
    if actual_tasks != CURRENT_TASKS_SHA:
        raise SystemExit(f"current review-task inventory SHA mismatch: {actual_tasks}")
    if actual_short != SHORTLIST_SHA:
        raise SystemExit(f"shortlist blob SHA mismatch: {actual_short}")
    # Shared review-task inventory is append-only; exact A1 task rows are validated below.
    errors = validate_data(read(SHORTLIST_PATH), read(TASKS_PATH), read(PACKET_PATH))
    if errors:
        print("\n".join(f"ERROR: {error}" for error in errors))
        return 1
    print("PASS: ten A1 exact-sense research records, frozen source snapshots, official publisher provenance and pending review boundary verified.")
    print("LIMIT: author-side research integrity only; no independent review, approval, WordNet mapping or named-entity signoff.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
