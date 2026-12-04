#!/usr/bin/env python3
"""Fail-closed integrity audit for A1 CEFR-1000 family/relationship research leads."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[2]
SHORTLIST_PATH = ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH = ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-02-A1-FAMILY-RELATIONSHIPS-EXACT-SENSE-TRIAGE.json"
SHORTLIST_SHA = "475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA = "2a4a098a23910ebdf56d1507fe69e5d822848477"  # packet-era task snapshot
CURRENT_TASKS_SHA = "65eba56ded2367065c69c0aaf7e7a07a5eff2d72"
PACKET_SHA = "ade0849c20a9d86811f0d989ba2c28a014140e31"
DATE = "2026-12-02"
EXPECTED = {
    "family": "CEFR1000-A1-0024",
    "mother": "CEFR1000-A1-0025",
    "father": "CEFR1000-A1-0026",
    "child": "CEFR1000-A1-0087",
    "brother": "CEFR1000-A1-0148",
    "sister": "CEFR1000-A1-0149",
    "son": "CEFR1000-A1-0150",
    "daughter": "CEFR1000-A1-0151",
    "grandmother": "CEFR1000-A1-0152",
    "grandfather": "CEFR1000-A1-0153",
    "uncle": "CEFR1000-A1-0154",
    "aunt": "CEFR1000-A1-0155",
}
CAMBRIDGE_LEVELS = {
    "family": "A1", "mother": "A1", "father": "A1", "child": "A1",
    "brother": "A1", "sister": "A1", "son": "A1", "daughter": "A1",
    "grandmother": "A2", "grandfather": "A2", "uncle": "A2", "aunt": "A2",
}
CONFLICT_WORDS = {"grandmother", "grandfather", "uncle", "aunt"}
REVIEW_FIELDS = (
    "english_definition_review", "myanmar_meaning_review", "original_example_review",
    "exact_sense_cefr_review", "pronunciation_review", "named_entity_review",
    "legacy_wordnet_provenance_review", "cross_level_conflict_review",
    "unsubstantiated_cefr_risk_review",
)
REVIEW_FLAGS = (
    "reviewed_english", "reviewed_burmese", "reviewed_example",
    "reviewed_level", "reviewed_pronunciation",
)

def read_json(path):
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"{path.name} must contain a JSON object")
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
        errors.append("frozen shortlist/task blob SHA mismatch")
    if len(shortlist.get("entries", [])) != 1000 or shortlist.get("scope_target") != {k: 200 for k in ("A1","A2","B1","B2","C1")}:
        errors.append("frozen shortlist must remain 1,000 / 200 per level")
    level_counts = {k: sum(1 for e in shortlist.get("entries", []) if e.get("level") == k) for k in ("A1","A2","B1","B2","C1")}
    if level_counts != {k: 200 for k in ("A1","A2","B1","B2","C1")}:
        errors.append("shortlist per-level count changed")
    if len(tasks.get("tasks", [])) != 1000:
        errors.append("review task inventory must remain 1,000")
    prov = packet.get("provenance", {})
    for key in ("cambridge_direct_page_access","oxford_direct_page_access"):
        if prov.get(key) != "NOT_CONFIRMED_SEARCH_INDEX_ONLY":
            errors.append(f"{key} must remain unconfirmed")
    if prov.get("independent_reviewer") is not None or prov.get("independent_signoff") is not False or prov.get("author_side_only") is not True:
        errors.append("author-side provenance/signoff boundary changed")
    if packet.get("legacy_wordnet_context", {}).get("headword_synset_mapping_performed") is not False:
        errors.append("historical WordNet mapping cannot be claimed")
    if packet.get("named_entity_screening", {}).get("status") != "NOT_PERFORMED":
        errors.append("named-entity clearance cannot be claimed")
    if packet.get("cross_level_conflict_screening", {}).get("status") != "PARTIAL_TWELVE_WORD_SENSE_AND_PUBLISHER_NOTES_ONLY":
        errors.append("project-wide cross-level clearance cannot be claimed")
    boundary = packet.get("release_boundary", {})
    expected_boundary = {
        "editorial_hold": True, "independent_approvals": 0,
        "shortlist_or_task_fields_changed": False, "audio_generated_or_listened": False,
        "physical_iphone_safari_review": False, "production_deployment": False,
    }
    for key, value in expected_boundary.items():
        if boundary.get(key) != value:
            errors.append(f"release boundary {key} must remain {value!r}")
    records = packet.get("records", [])
    if not isinstance(records, list) or len(records) != len(EXPECTED):
        return errors + [f"packet must contain exactly {len(EXPECTED)} frozen records"]
    by_word = {r.get("headword"): r for r in records if isinstance(r, dict)}
    if set(by_word) != set(EXPECTED) or len(by_word) != len(records):
        errors.append("packet headword set/uniqueness mismatch")
    shortlist_rows = [e for e in shortlist.get("entries", []) if isinstance(e, dict)]
    task_by_id = {t.get("task_id"): t for t in tasks.get("tasks", []) if isinstance(t, dict)}
    for word, task_id in EXPECTED.items():
        record = by_word.get(word)
        if record is None:
            continue
        if record.get("task_id") != task_id or record.get("level") != "A1" or record.get("part_of_speech") != "noun":
            errors.append(f"{word}: frozen task/level/POS mismatch")
        matches = [e for e in shortlist_rows if e.get("word") == word and e.get("level") == "A1" and e.get("part_of_speech") == "noun"]
        if len(matches) != 1:
            errors.append(f"{word}: expected exactly one frozen A1 noun row")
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
            errors.append(f"{word}: shortlist hold/approval boundary changed")
        for flag in REVIEW_FLAGS:
            if entry.get(flag) is not False:
                errors.append(f"{word}: {flag} must remain false")
        task = task_by_id.get(task_id)
        if not task or task.get("headword") != word or task.get("level") != "A1" or task.get("part_of_speech") != "noun":
            errors.append(f"{word}: independent-review task linkage mismatch")
            continue
        if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False:
            errors.append(f"{word}: task must remain pending/unapproved")
        task_snapshot = {key: task.get(key) for key in ("source_blob_sha","shortlist_blob_sha","source_evidence_urls","source_observed_on","review_status","reviewer_assigned","reviewer_identity","reviewer_signed_at","approval")}
        if record.get("task_snapshot") != task_snapshot:
            errors.append(f"{word}: pre-existing source URLs/dates/provenance or review-task snapshot changed")
        if task.get("reviewer_assigned") is not None:
            errors.append(f"{word}: reviewer assignment cannot be fabricated")
        if task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None:
            errors.append(f"{word}: reviewer identity/signature cannot be fabricated")
        for field in REVIEW_FIELDS:
            if task.get(field) != "PENDING":
                errors.append(f"{word}: {field} must remain PENDING")
        observations = record.get("source_observations", [])
        if not isinstance(observations, list) or not observations:
            errors.append(f"{word}: publisher source observations missing")
            continue
        selected = [o for o in observations if o.get("publisher") == "Cambridge University Press" and o.get("sense_role") == "SELECTED_SENSE"]
        if len(selected) != 1:
            errors.append(f"{word}: exactly one Cambridge selected-sense observation required")
        elif (selected[0].get("cefr_label"), selected[0].get("label_scope"), selected[0].get("part_of_speech")) != (CAMBRIDGE_LEVELS[word], "EXACT_SENSE_CEFR", "noun"):
            errors.append(f"{word}: Cambridge exact-sense label/POS mismatch")
        for obs in observations:
            if obs.get("observed_on") != DATE or obs.get("independent_review") is not False:
                errors.append(f"{word}: observation date/independence boundary invalid")
            if obs.get("direct_page_access") != "NOT_CONFIRMED_SEARCH_INDEX_ONLY":
                errors.append(f"{word}: direct source access cannot be fabricated")
            parsed = urlparse(str(obs.get("source_url", "")))
            if parsed.scheme != "https" or parsed.hostname not in {"dictionary.cambridge.org","www.oxfordlearnersdictionaries.com","oxfordlearnersdictionaries.com","www.languagecert.org","languagecert.org"}:
                errors.append(f"{word}: source URL host is not an approved publisher")
        if record.get("independent_review_status") != "NOT_REVIEWED" or record.get("status") != "AUTHOR_SIDE_OBSERVATION_NOT_REVIEWED":
            errors.append(f"{word}: record must remain not reviewed")
        if record.get("independent_reviewer") is not None or record.get("independent_signoff") is not False or record.get("release_approval") is not False:
            errors.append(f"{word}: reviewer/signoff/approval cannot be fabricated")
        if record.get("myanmar_qa", {}).get("current_gloss") != entry.get("burmese_meaning") or not record.get("myanmar_qa", {}).get("observation"):
            errors.append(f"{word}: Myanmar snapshot/QA prompt missing")
        if record.get("example_grammar_qa", {}).get("current_example") != entry.get("example_sentence") or not record.get("example_grammar_qa", {}).get("grammar"):
            errors.append(f"{word}: example snapshot/grammar prompt missing")
        if record.get("example_grammar_qa", {}).get("originality_check") != "NOT_PERFORMED":
            errors.append(f"{word}: example originality cannot be claimed")
        if not record.get("cross_level_and_sense_risks"):
            errors.append(f"{word}: sense-risk notes missing")
    conflicts = {tuple(sorted(x.get("headwords", []))) for x in packet.get("source_conflicts", []) if x.get("status") == "UNRESOLVED_HOLD"}
    for word in CONFLICT_WORDS:
        if not any(word in pair for pair in conflicts):
            errors.append(f"{word}: unresolved Cambridge/Oxford level conflict must be recorded")
    candidates = packet.get("adjacent_unlisted_candidates", [])
    candidate_words = {x.get("headword") for x in candidates if x.get("not_in_shortlist") is True and x.get("recommendation") == "REVIEW_AS_POSSIBLE_REPLACEMENT_ONLY_NO_AUTOMATIC_INSERTION"}
    if candidate_words != {"parent","mum","dad"}:
        errors.append("adjacent parent/mum/dad candidates must remain advisory and uninserted")
    for word in candidate_words:
        if any(e.get("word") == word for e in shortlist_rows):
            errors.append(f"adjacent candidate {word} was inserted into frozen shortlist")
    return errors

def main():
    for label, path, expected in (
        ("shortlist", SHORTLIST_PATH, SHORTLIST_SHA),
        ("tasks", TASKS_PATH, CURRENT_TASKS_SHA),
        ("packet", PACKET_PATH, PACKET_SHA),
    ):
        if git_blob_sha(path) != expected:
            print(f"ERROR: {label} Git blob SHA mismatch")
            return 1
    errors = validate_data(read_json(SHORTLIST_PATH), read_json(TASKS_PATH), read_json(PACKET_PATH))
    if errors:
        for error in errors:
            print("ERROR:", error)
        return 1
    print("PASS: twelve A1 family/relationship research leads are pinned; four Cambridge A2/Oxford A1 conflicts remain unresolved; no independent review or release approval is claimed.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
