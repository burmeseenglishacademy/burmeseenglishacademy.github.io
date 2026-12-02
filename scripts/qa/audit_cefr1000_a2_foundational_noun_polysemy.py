#!/usr/bin/env python3
"""Fail-closed provenance audit for the A2 CEFR-1000 noun/polysemy tranche."""
from __future__ import annotations
import hashlib, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SHORTLIST_PATH = ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH = ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-02-A2-FOUNDATIONAL-NOUN-POLYSEMY-TRIAGE.json"
SHORTLIST_SHA = "475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA = "2a4a098a23910ebdf56d1507fe69e5d822848477"  # packet-era snapshot
CURRENT_TASKS_SHA = "b69eb17ce4bef363c774024439c2e2f928e68500"
PACKET_SHA = "f0f65ae633c91e5af3d48b8c00535cf3efbfe334"
EXPECTED = {
    "world": ("CEFR1000-A2-0201", "noun", "https://dictionary.cambridge.org/us/dictionary/learner-english/world"),
    "team": ("CEFR1000-A2-0207", "noun", "https://dictionary.cambridge.org/dictionary/learner-english/team"),
    "someone": ("CEFR1000-A2-0208", "pronoun", "https://dictionary.cambridge.org/dictionary/learner-english/someone"),
    "company": ("CEFR1000-A2-0211", "noun", "https://dictionary.cambridge.org/dictionary/learner-english/company"),
    "business": ("CEFR1000-A2-0230", "noun", "https://dictionary.cambridge.org/us/dictionary/learner-english/business"),
    "case": ("CEFR1000-A2-0215", "noun", "https://dictionary.cambridge.org/dictionary/learner-english/case"),
    "season": ("CEFR1000-A2-0228", "noun", "https://dictionary.cambridge.org/dictionary/learner-english/season"),
    "service": ("CEFR1000-A2-0227", "noun", "https://dictionary.cambridge.org/dictionary/learner-english/service"),
    "system": ("CEFR1000-A2-0214", "noun", "https://dictionary.cambridge.org/us/dictionary/learner-english/system"),
    "power": ("CEFR1000-A2-0220", "noun", "https://dictionary.cambridge.org/dictionary/learner-english/power")
}
EXPECTED_CAMBRIDGE_LEVELS = {
    "world": {"A1", "A2", "B1"},
    "team": {"A2", "B1"},
    "someone": {"A2"},
    "company": {"A2", "B2"},
    "business": {"A1", "A2", "B1"},
    "case": {"A2", "B1", "B2"},
    "season": {"B1", "B2"},
    "service": {"B1"},
    "system": {"B1", "B2"},
    "power": {"B1", "B2"},
}
DIMENSIONS = (
    "english_definition_review", "myanmar_meaning_review", "original_example_review",
    "exact_sense_cefr_review", "pronunciation_review", "named_entity_review",
    "legacy_wordnet_provenance_review", "cross_level_conflict_review",
    "unsubstantiated_cefr_risk_review",
)

def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))

def git_blob_sha(path: Path) -> str:
    data = path.read_bytes()
    header = f"blob {len(data)}\0".encode("ascii")
    return hashlib.sha1(header + data).hexdigest()

def validate_data(shortlist: dict, tasks: dict, packet: dict) -> list[str]:
    errors: list[str] = []
    if packet.get("schema") != 1 or packet.get("scope") != "CEFR-1000 ONLY":
        errors.append("packet schema/scope mismatch")
    if packet.get("status") != "AUTHOR_SIDE_RESEARCH_LEADS_ONLY_NOT_INDEPENDENT_VERIFICATION":
        errors.append("packet must remain author-side and non-independent")
    frozen = packet.get("frozen_inputs", {})
    if frozen.get("shortlist_path") != "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json" or frozen.get("shortlist_blob_sha") != SHORTLIST_SHA:
        errors.append("frozen shortlist pointer mismatch")
    if frozen.get("review_tasks_path") != "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json" or frozen.get("review_tasks_blob_sha") != TASKS_SHA:
        errors.append("frozen review-task pointer mismatch")
    if packet.get("provenance", {}).get("observed_on") != "2026-12-02":
        errors.append("source observation date mismatch")
    if packet.get("provenance", {}).get("author_side_only") is not True or packet.get("provenance", {}).get("independent_signoff") is not False or packet.get("provenance", {}).get("independent_reviewer") is not None:
        errors.append("independent review/signoff must not be claimed")
    if packet.get("legacy_wordnet_context", {}).get("headword_synset_mapping_performed") is not False:
        errors.append("historical WordNet mapping must not be claimed")
    if packet.get("named_entity_screening", {}).get("status") != "NOT_PERFORMED":
        errors.append("named-entity screening status mismatch")
    if packet.get("cross_level_conflict_screening", {}).get("status") != "TEN_RECORD_SENSE_TRIAGE_ONLY":
        errors.append("cross-level scope overclaim")
    rows = packet.get("records", [])
    if len(rows) != 10 or {r.get("headword") for r in rows} != set(EXPECTED):
        errors.append("packet must contain exactly the ten expected A2 headwords")
        return errors
    if len({r.get("task_id") for r in rows}) != 10:
        errors.append("duplicate task IDs in packet")
    shortlist_rows = {(r.get("level"), r.get("word")): r for r in shortlist.get("entries", [])}
    task_rows = {(r.get("level"), r.get("headword")): r for r in tasks.get("tasks", [])}
    for row in rows:
        word = row.get("headword")
        task_id, pos, cambridge_url = EXPECTED[word]
        if (row.get("task_id"), row.get("level"), row.get("part_of_speech")) != (task_id, "A2", pos):
            errors.append(f"{word}: task/level/POS mismatch")
        canonical = shortlist_rows.get(("A2", word))
        task = task_rows.get(("A2", word))
        if canonical is None or task is None:
            errors.append(f"{word}: canonical shortlist/task row missing")
            continue
        if canonical.get("editorial_hold") is not True or canonical.get("release_approved") is not False:
            errors.append(f"{word}: canonical editorial hold/approval boundary changed")
        if any(canonical.get(k) is not False for k in ("reviewed_english","reviewed_burmese","reviewed_example","reviewed_level","reviewed_pronunciation")):
            errors.append(f"{word}: canonical review flags must remain false")
        snapshot = row.get("shortlist_snapshot", {})
        if snapshot != {k: canonical.get(k) for k in ("english_definition","burmese_meaning","example_sentence")}:
            errors.append(f"{word}: shortlist snapshot mismatch")
        if task.get("task_id") != task_id or task.get("review_status") != "PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False:
            errors.append(f"{word}: review task must remain pending/unapproved")
        if task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None:
            errors.append(f"{word}: reviewer identity/signature must remain empty")
        if any(task.get(k) != "PENDING" for k in DIMENSIONS):
            errors.append(f"{word}: review dimensions must remain PENDING")
        if row.get("status") != "AUTHOR_SIDE_OBSERVATION_NOT_REVIEWED" or row.get("independent_review_status") != "NOT_REVIEWED":
            errors.append(f"{word}: packet review status mismatch")
        if row.get("independent_reviewer") is not None or row.get("independent_signoff") is not False or row.get("release_approval") is not False:
            errors.append(f"{word}: packet cannot claim reviewer/signoff/release approval")
        if not row.get("risk_codes") or not row.get("cross_level_and_sense_risks"):
            errors.append(f"{word}: exact-sense/cross-level risk notes missing")
        obs = row.get("source_observations", [])
        cam = [o for o in obs if o.get("publisher") == "Cambridge University Press"]
        if not cam or not any(o.get("source_url") == cambridge_url and o.get("label_scope") == "EXACT_SENSE_CEFR" for o in cam):
            errors.append(f"{word}: Cambridge exact-sense source missing")
        if any(o.get("source_url") != cambridge_url for o in cam):
            errors.append(f"{word}: Cambridge source URL mismatch across exact/alternate senses")
        if {o.get("cefr_label") for o in cam if o.get("label_scope") == "EXACT_SENSE_CEFR"} != EXPECTED_CAMBRIDGE_LEVELS[word]:
            errors.append(f"{word}: Cambridge exact-sense level set mismatch")
        for o in obs:
            if o.get("observed_on") != "2026-12-02" or o.get("independent_review") is not False:
                errors.append(f"{word}: source date/independence provenance mismatch")
            if o.get("capture_method") != "OFFICIAL_SEARCH_RESULT_EXTRACT":
                errors.append(f"{word}: unsupported source capture method")
            if o.get("direct_page_access") != "NOT_CONFIRMED_ACCESS_ERROR":
                errors.append(f"{word}: direct page access must not be overstated")
            if o.get("publisher") == "Cambridge University Press" and o.get("part_of_speech") != pos:
                errors.append(f"{word}: Cambridge POS mismatch")
            if o.get("label_scope") == "HEADWORD_POS_ONLY" and o.get("exact_sense_summary") is not None:
                errors.append(f"{word}: Oxford headword/POS evidence cannot certify an exact sense")
            if o.get("label_scope") == "TOPIC_TAG_NOT_CEFR" and o.get("cefr_label") is not None:
                errors.append(f"{word}: Oxford topic tag must not be promoted to a CEFR label")
            if o.get("label_scope") == "NO_CEFR_LABEL_IN_CAPTURED_EXTRACT" and o.get("cefr_label") is not None:
                errors.append(f"{word}: unlabelled sense must not be assigned a guessed CEFR level")
        if not row.get("english_qa", {}).get("review_prompt") or not row.get("myanmar_qa", {}).get("review_prompt") or not row.get("example_grammar_qa", {}).get("review_prompt"):
            errors.append(f"{word}: independent English/Myanmar/example review prompts missing")
    if packet.get("counts", {}).get("records") != 10 or packet.get("counts", {}).get("independent_approvals") != 0:
        errors.append("packet summary counts mismatch")
    return errors

def main() -> int:
    for label, path, expected in (("shortlist", SHORTLIST_PATH, SHORTLIST_SHA), ("tasks", TASKS_PATH, CURRENT_TASKS_SHA), ("packet", PACKET_PATH, PACKET_SHA)):
        if not path.is_file() or git_blob_sha(path) != expected:
            print(f"FAIL: {label} blob SHA mismatch")
            return 1
    errors = validate_data(read_json(SHORTLIST_PATH), read_json(TASKS_PATH), read_json(PACKET_PATH))
    if errors:
        print("FAIL: A2 foundational noun/polysemy audit")
        for error in errors:
            print(" - " + error)
        return 1
    print("PASS: 10 A2 noun/polysemy research records are source-bound; Cambridge exact-sense labels are separated from Oxford headword/topic evidence; all canonical tasks and shortlist rows remain pending/on hold; no independent or release approval was written.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
