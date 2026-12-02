#!/usr/bin/env python3
"""Fail-closed integrity audit for A1 CEFR-1000 body-part research leads."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[2]
SHORTLIST_PATH = ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH = ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-02-A1-BODY-PARTS-EXACT-SENSE-TRIAGE.json"
SHORTLIST_SHA = "475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA = "2a4a098a23910ebdf56d1507fe69e5d822848477"  # packet-era task snapshot
CURRENT_TASKS_SHA = "b69eb17ce4bef363c774024439c2e2f928e68500"
PACKET_SHA = "0dc96af9f8aa818ad37bd39d85cdf3698636bd52"
DATE = "2026-12-02"
OXFORD_URL = "https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/The_Oxford_3000_by_CEFR_level.pdf"
REVIEW_FIELDS = (
    "english_definition_review", "myanmar_meaning_review", "original_example_review",
    "exact_sense_cefr_review", "pronunciation_review", "named_entity_review",
    "legacy_wordnet_provenance_review", "cross_level_conflict_review",
    "unsubstantiated_cefr_risk_review",
)
EXPECTED = {
    "head": ("CEFR1000-A1-0170", "https://dictionary.cambridge.org/us/dictionary/english/head", 2, "turn299672search10", "turn759506search6"),
    "hand": ("CEFR1000-A1-0171", "https://dictionary.cambridge.org/us/dictionary/english/hand", 2, "turn299672search4", "turn759506search6"),
    "eye": ("CEFR1000-A1-0172", "https://dictionary.cambridge.org/dictionary/english/eye", 2, "turn299672search1", "turn759506search6"),
    "ear": ("CEFR1000-A1-0173", "https://dictionary.cambridge.org/dictionary/english/ear", 1, "turn299672search7", "turn574181search12"),
    "nose": ("CEFR1000-A1-0174", "https://dictionary.cambridge.org/us/dictionary/english/nose", 3, "turn299672search5", "turn759506search5"),
    "mouth": ("CEFR1000-A1-0175", "https://dictionary.cambridge.org/dictionary/english/mouth", 2, "turn299672search3", "turn759506search6"),
    "face": ("CEFR1000-A1-0176", "https://dictionary.cambridge.org/dictionary/english/face", 2, "turn299672search2", "turn759506search6"),
    "hair": ("CEFR1000-A1-0177", "https://dictionary.cambridge.org/dictionary/english/hair", 2, "turn299672search8", "turn759506search6"),
    "foot": ("CEFR1000-A1-0178", "https://dictionary.cambridge.org/dictionary/english/foot", 2, "turn299672search6", "turn759506search6"),
}
LEVELS = ("A1", "A2", "B1", "B2", "C1")

def read_json(path):
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"{path.name} must be an object")
    return value

def git_blob_sha(path):
    raw = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()

def validate_data(shortlist, tasks, packet):
    errors = []
    if packet.get("scope") != "CEFR-1000 ONLY" or packet.get("status") != "AUTHOR_SIDE_RESEARCH_LEADS_ONLY_NOT_INDEPENDENT_VERIFICATION":
        errors.append("packet scope/status mismatch")
    if packet.get("created_on") != DATE or packet.get("provenance", {}).get("observed_on") != DATE:
        errors.append("packet observation date mismatch")
    frozen = packet.get("frozen_inputs", {})
    if frozen.get("shortlist_blob_sha") != SHORTLIST_SHA or frozen.get("review_tasks_blob_sha") != TASKS_SHA:
        errors.append("frozen shortlist/task SHA mismatch")
    if shortlist.get("scope_target") != {level: 200 for level in LEVELS} or len(shortlist.get("entries", [])) != 1000:
        errors.append("shortlist must remain 1,000 entries / 200 per level")
    if len(tasks.get("tasks", [])) != 1000 or tasks.get("source_shortlist_blob_sha") != SHORTLIST_SHA:
        errors.append("review task manifest scope/provenance changed")
    prov = packet.get("provenance", {})
    if prov.get("independent_reviewer") is not None or prov.get("independent_signoff") is not False or prov.get("author_side_only") is not True:
        errors.append("packet must remain unsigned author-side research")
    if prov.get("cambridge_direct_page_access") != "NOT_CONFIRMED_SEARCH_INDEX_ONLY" or prov.get("oxford_pdf_direct_page_access") != "NOT_CONFIRMED_SEARCH_INDEX_ONLY":
        errors.append("direct publisher access must not be fabricated")
    if packet.get("legacy_wordnet_context", {}).get("headword_synset_mapping_performed") is not False:
        errors.append("WordNet mapping cannot be claimed")
    if packet.get("named_entity_screening", {}).get("status") != "NOT_PERFORMED":
        errors.append("named-entity screening cannot be claimed")
    if packet.get("cross_level_conflict_screening", {}).get("status") != "PARTIAL_SENSE_NOTES_ONLY":
        errors.append("project-wide cross-level audit cannot be claimed")
    boundary = packet.get("release_boundary", {})
    required_boundary = {
        "editorial_hold": True, "independent_approvals": 0,
        "shortlist_or_task_fields_changed": False, "audio_generated_or_listened": False,
        "physical_iphone_safari_review": False, "production_deployment": False,
    }
    for key, value in required_boundary.items():
        if boundary.get(key) != value:
            errors.append(f"release boundary {key} must remain {value!r}")
    records = packet.get("records", [])
    if not isinstance(records, list) or len(records) != len(EXPECTED):
        return errors + [f"packet must contain exactly {len(EXPECTED)} records"]
    by_word = {r.get("headword"): r for r in records if isinstance(r, dict)}
    if set(by_word) != set(EXPECTED) or len(by_word) != len(records):
        errors.append("packet headword set/uniqueness mismatch")
    shortlist_rows = [e for e in shortlist.get("entries", []) if isinstance(e, dict)]
    task_by_id = {t.get("task_id"): t for t in tasks.get("tasks", []) if isinstance(t, dict)}
    for word, (task_id, cam_url, pdf_page, cam_ref, ox_ref) in EXPECTED.items():
        record = by_word.get(word)
        if record is None:
            continue
        if (record.get("task_id"), record.get("part_of_speech")) != (task_id, "noun"):
            errors.append(f"{word}: task/POS mismatch")
        matches = [e for e in shortlist_rows if e.get("word") == word and e.get("level") == "A1" and e.get("part_of_speech") == "noun"]
        if len(matches) != 1:
            errors.append(f"{word}: expected one A1 noun shortlist row")
            continue
        entry = matches[0]
        snapshot = {
            "english_definition": entry.get("english_definition"),
            "burmese_meaning": entry.get("burmese_meaning"),
            "example_sentence": entry.get("example_sentence"),
        }
        if record.get("shortlist_snapshot") != snapshot:
            errors.append(f"{word}: shortlist snapshot mismatch")
        if entry.get("editorial_hold") is not True or entry.get("release_approved") is not False:
            errors.append(f"{word}: editorial hold/release state changed")
        for flag in ("reviewed_english", "reviewed_burmese", "reviewed_example", "reviewed_level", "reviewed_pronunciation"):
            if entry.get(flag) is not False:
                errors.append(f"{word}: {flag} must remain false")
        task = task_by_id.get(task_id)
        if not task or task.get("headword") != word or task.get("level") != "A1" or task.get("part_of_speech") != "noun":
            errors.append(f"{word}: independent-review task linkage mismatch")
            continue
        if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False:
            errors.append(f"{word}: task must remain pending/unapproved")
        if task.get("source_evidence_urls") != [] or task.get("source_observed_on") is not None:
            errors.append(f"{word}: canonical task source fields must remain untouched")
        if any(task.get(k) is not None for k in ("reviewer_assigned", "reviewer_identity", "reviewer_signed_at")):
            errors.append(f"{word}: reviewer identity/signature must remain null")
        for field in REVIEW_FIELDS:
            if task.get(field) != "PENDING":
                errors.append(f"{word}: {field} must remain PENDING")
        observations = record.get("source_observations", [])
        if not isinstance(observations, list) or len(observations) != 2:
            errors.append(f"{word}: exactly two publisher observations required")
            continue
        cam, ox = observations
        if (cam.get("source_url"), cam.get("observed_on"), cam.get("cefr_label"), cam.get("label_scope"), cam.get("part_of_speech"), cam.get("direct_page_access"), cam.get("retrieval_ref")) != (cam_url, DATE, "A1", "EXACT_SENSE_CEFR", "noun", "NOT_CONFIRMED_SEARCH_INDEX_ONLY", cam_ref):
            errors.append(f"{word}: Cambridge exact-sense observation mismatch")
        if cam.get("publisher") != "Cambridge University Press" or cam.get("capture_method") != "OFFICIAL_SEARCH_RESULT_EXTRACT" or cam.get("independent_review") is not False:
            errors.append(f"{word}: Cambridge provenance/independence boundary incomplete")
        cp = urlparse(str(cam.get("source_url", "")))
        if cp.scheme != "https" or cp.hostname != "dictionary.cambridge.org" or cp.path.rstrip("/").split("/")[-1] != word:
            errors.append(f"{word}: non-official or mismatched Cambridge entry URL")
        if (ox.get("source_url"), ox.get("observed_on"), ox.get("cefr_label"), ox.get("label_scope"), ox.get("part_of_speech"), ox.get("pdf_page"), ox.get("direct_page_access"), ox.get("retrieval_ref")) != (OXFORD_URL, DATE, "A1", "HEADWORD_POS_ONLY", "noun", pdf_page, "NOT_CONFIRMED_SEARCH_INDEX_ONLY", ox_ref):
            errors.append(f"{word}: Oxford A1 headword/POS observation mismatch")
        if ox.get("publisher") != "Oxford University Press" or ox.get("capture_method") != "OFFICIAL_STATIC_PDF_SEARCH_INDEX_EXTRACT" or ox.get("independent_review") is not False:
            errors.append(f"{word}: Oxford provenance/independence boundary incomplete")
        op = urlparse(str(ox.get("source_url", "")))
        if op.scheme != "https" or op.hostname != "www.oxfordlearnersdictionaries.com":
            errors.append(f"{word}: non-official Oxford host")
        if record.get("status") != "AUTHOR_SIDE_OBSERVATION_NOT_REVIEWED" or record.get("independent_review_status") != "NOT_REVIEWED":
            errors.append(f"{word}: record must remain not reviewed")
        if record.get("independent_reviewer") is not None or record.get("independent_signoff") is not False or record.get("release_approval") is not False:
            errors.append(f"{word}: reviewer/signoff/approval cannot be fabricated")
        if record.get("myanmar_qa", {}).get("current_gloss") != entry.get("burmese_meaning"):
            errors.append(f"{word}: Myanmar snapshot mismatch")
        if record.get("example_grammar_qa", {}).get("current_example") != entry.get("example_sentence"):
            errors.append(f"{word}: example snapshot mismatch")
        if not record.get("myanmar_qa", {}).get("observation") or not record.get("example_grammar_qa", {}).get("grammar") or not record.get("cross_level_and_sense_risks"):
            errors.append(f"{word}: editorial QA prompts missing")
    return errors

def main():
    shortlist = read_json(SHORTLIST_PATH)
    tasks = read_json(TASKS_PATH)
    packet = read_json(PACKET_PATH)
    for label, path, expected in (("shortlist", SHORTLIST_PATH, SHORTLIST_SHA), ("tasks", TASKS_PATH, CURRENT_TASKS_SHA), ("packet", PACKET_PATH, PACKET_SHA)):
        if git_blob_sha(path) != expected:
            print(f"ERROR: {label} Git blob SHA mismatch")
            return 1
    errors = validate_data(shortlist, tasks, packet)
    if errors:
        for error in errors:
            print("ERROR:", error)
        return 1
    print("PASS: nine A1 body-part publisher research leads and bilingual/example triage are pinned; no independent review or release approval is claimed.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
