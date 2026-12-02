#!/usr/bin/env python3
"""Fail-closed integrity audit for the 2026-12-03 B2 publisher/sense tranche."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[2]
SHORTLIST_PATH = ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH = ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-03-B2-PUBLISHER-LEVEL-AND-SENSE-CONFLICTS-TRIAGE.json"
SHORTLIST_SHA = "475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA = "dbf5ba31fdec1d07e19dff23ca7625faec41d915"  # packet-era task snapshot
CURRENT_TASKS_SHA = "b69eb17ce4bef363c774024439c2e2f928e68500"
PACKET_SHA = "12b4b611350a13b0c74d24e97f8cb8fd242af80f"
DATE = "2026-12-03"
PACKET_REL = "draft/CEFR-1000-EVIDENCE-2026-12-03-B2-PUBLISHER-LEVEL-AND-SENSE-CONFLICTS-TRIAGE.json"
EXPECTED = {
    "absolute": "CEFR1000-B2-0608",
    "advertising": "CEFR1000-B2-0609",
    "constant": "CEFR1000-B2-0610",
    "personality": "CEFR1000-B2-0601",
    "relief": "CEFR1000-B2-0602",
    "resistance": "CEFR1000-B2-0603",
    "retail": "CEFR1000-B2-0604",
    "shame": "CEFR1000-B2-0605",
    "somewhat": "CEFR1000-B2-0606",
    "surely": "CEFR1000-B2-0607",
}
CAMBRIDGE_SELECTED = {
    "absolute": "B2", "advertising": "B2", "constant": "B2",
    "personality": "B2", "relief": "B2", "resistance": "C2",
    "retail": "C1", "shame": "C1", "somewhat": "C1", "surely": "B2",
}
OXFORD_LABELS = {
    "absolute": "B2", "advertising": "A2", "constant": "B2",
    "personality": "A2", "relief": "B2", "resistance": "C1",
    "retail": "B2", "shame": "B2", "somewhat": "B2", "surely": "B1",
}
UNRESOLVED = {"advertising", "constant", "personality", "resistance", "retail", "shame", "somewhat", "surely"}
ALIGNED = {"absolute", "relief"}
REVIEW_FIELDS = (
    "english_definition_review", "myanmar_meaning_review", "original_example_review",
    "exact_sense_cefr_review", "pronunciation_review", "named_entity_review",
    "legacy_wordnet_provenance_review", "cross_level_conflict_review",
    "unsubstantiated_cefr_risk_review",
)
REVIEW_FLAGS = ("reviewed_english", "reviewed_burmese", "reviewed_example", "reviewed_level", "reviewed_pronunciation")
ALLOWED_HOSTS = {
    "dictionary.cambridge.org", "www.oxfordlearnersdictionaries.com",
    "oxfordlearnersdictionaries.com",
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
    if packet.get("schema") != "bea.cefr1000.publisher-level-sense-conflict-triage.v1":
        errors.append("packet schema mismatch")
    if packet.get("created_on") != DATE or packet.get("scope") != "CEFR-1000 ONLY":
        errors.append("packet date/scope mismatch")
    if packet.get("status") != "AUTHOR_SIDE_RESEARCH_LEADS_ONLY_NOT_INDEPENDENT_VERIFICATION":
        errors.append("packet must remain author-side only")
    frozen = packet.get("frozen_inputs", {})
    if frozen.get("shortlist_blob_sha") != SHORTLIST_SHA or git_blob_sha(SHORTLIST_PATH) != SHORTLIST_SHA:
        errors.append("frozen shortlist blob SHA mismatch")
    if frozen.get("review_tasks_blob_sha_before_research") != "2a4a098a23910ebdf56d1507fe69e5d822848477":
        errors.append("pre-research task blob SHA mismatch")
    if git_blob_sha(TASKS_PATH) != CURRENT_TASKS_SHA:
        errors.append("current review-task blob SHA mismatch")
    if git_blob_sha(PACKET_PATH) != PACKET_SHA:
        errors.append("packet blob SHA mismatch")
    if len(shortlist.get("entries", [])) != 1000 or shortlist.get("scope_target") != {k: 200 for k in ("A1","A2","B1","B2","C1")}:
        errors.append("shortlist must remain 1,000 entries / 200 per level")
    counts = {level: sum(1 for row in shortlist.get("entries", []) if row.get("level") == level) for level in ("A1","A2","B1","B2","C1")}
    if counts != {k: 200 for k in ("A1","A2","B1","B2","C1")}:
        errors.append(f"shortlist level counts changed: {counts}")
    if len(tasks.get("tasks", [])) != 1000:
        errors.append("review task inventory must remain 1,000")
    if any(row.get("editorial_hold") is not True or row.get("release_approved") is not False for row in shortlist.get("entries", [])):
        errors.append("every shortlist entry must remain on hold and unapproved")
    if any(row.get(flag) is not False for row in shortlist.get("entries", []) for flag in REVIEW_FLAGS):
        errors.append("a shortlist reviewed flag was promoted")
    if shortlist.get("independently_approved_by_level") != {k: 0 for k in ("A1","A2","B1","B2","C1")}:
        errors.append("independent approval counts must remain zero")
    prov = packet.get("provenance", {})
    if prov.get("observed_on") != DATE or prov.get("author_side_only") is not True or prov.get("independent_signoff") is not False:
        errors.append("provenance date/author-side boundary invalid")
    if prov.get("cambridge_direct_page_access") != "NOT_CONFIRMED_SEARCH_INDEX_ONLY":
        errors.append("Cambridge direct access must remain unconfirmed")
    if prov.get("oxford_3000_pdf_direct_access") != "CONFIRMED_DIRECT_PDF_OPEN":
        errors.append("Oxford 3000 PDF direct-open evidence missing")
    if prov.get("oxford_5000_page_direct_access") != "NOT_CONFIRMED_SEARCH_INDEX_ONLY":
        errors.append("Oxford online list direct access cannot be claimed")
    if prov.get("oxford_dictionary_page_direct_access") != "NOT_CONFIRMED_SEARCH_INDEX_ONLY":
        errors.append("Oxford dictionary direct access cannot be claimed")
    if prov.get("independent_reviewer") is not None:
        errors.append("independent reviewer cannot be fabricated")
    if packet.get("legacy_wordnet_context", {}).get("headword_synset_mapping_performed") is not False:
        errors.append("historical WordNet mapping cannot be claimed")
    if packet.get("legacy_wordnet_context", {}).get("historical_source_lineage_verified") is not False:
        errors.append("historical WordNet lineage cannot be claimed")
    if packet.get("named_entity_screening", {}).get("status") != "NOT_PERFORMED_EXHAUSTIVELY":
        errors.append("exhaustive named-entity clearance cannot be claimed")
    if packet.get("cross_level_conflict_screening", {}).get("status") != "PARTIAL_TEN_B2_WORDS_ONLY":
        errors.append("project-wide conflict clearance cannot be claimed")
    if packet.get("cross_level_conflict_screening", {}).get("unresolved_conflicts") != 8:
        errors.append("expected eight unresolved B2 publisher/sense conflicts")
    boundary = packet.get("release_boundary", {})
    required_boundary = {
        "editorial_hold": True, "independent_approvals": 0,
        "shortlist_rows_changed": False, "shortlist_level_assignments_changed": False,
        "review_task_statuses_changed": False, "review_task_reviewer_fields_changed": False,
        "review_task_metadata_updated": True, "review_flags_promoted": False,
        "audio_generated_or_listened": False, "physical_iphone_safari_review": False,
        "production_deployment": False,
    }
    for key, expected in required_boundary.items():
        if boundary.get(key) != expected:
            errors.append(f"release boundary {key} must be {expected!r}")
    records = packet.get("records", [])
    if not isinstance(records, list) or len(records) != len(EXPECTED):
        return errors + [f"packet must contain exactly {len(EXPECTED)} records"]
    by_word = {r.get("headword"): r for r in records if isinstance(r, dict)}
    if len(by_word) != len(records) or set(by_word) != set(EXPECTED):
        errors.append("packet headword set/uniqueness mismatch")
    shortlist_rows = shortlist.get("entries", [])
    task_by_id = {t.get("task_id"): t for t in tasks.get("tasks", [])}
    for word, task_id in EXPECTED.items():
        record = by_word.get(word)
        if not record:
            continue
        if record.get("task_id") != task_id or record.get("level") != "B2":
            errors.append(f"{word}: frozen task/level mismatch")
        entry_matches = [e for e in shortlist_rows if e.get("word", "").lower() == word and e.get("level") == "B2"]
        if len(entry_matches) != 1:
            errors.append(f"{word}: expected exactly one frozen B2 shortlist row")
            continue
        entry = entry_matches[0]
        snapshot = {k: entry.get(k) for k in ("english_definition", "burmese_meaning", "example_sentence")}
        if record.get("shortlist_snapshot") != snapshot:
            errors.append(f"{word}: shortlist bilingual/example snapshot mismatch")
        if entry.get("editorial_hold") is not True or entry.get("release_approved") is not False:
            errors.append(f"{word}: shortlist hold/approval boundary changed")
        for flag in REVIEW_FLAGS:
            if entry.get(flag) is not False:
                errors.append(f"{word}: {flag} must remain false")
        task = task_by_id.get(task_id)
        if not task or task.get("headword") != word or task.get("level") != "B2" or task.get("part_of_speech") != entry.get("part_of_speech"):
            errors.append(f"{word}: independent-review task linkage mismatch")
            continue
        if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False:
            errors.append(f"{word}: task must remain pending/unapproved")
        if task.get("reviewer_assigned") is not None or task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None:
            errors.append(f"{word}: reviewer assignment/identity/signature cannot be fabricated")
        for field in REVIEW_FIELDS:
            if task.get(field) != "PENDING":
                errors.append(f"{word}: {field} must remain PENDING")
        old = record.get("task_snapshot_before_research", {})
        if old.get("source_evidence_urls") != task.get("source_evidence_urls") or old.get("source_observed_on") != task.get("source_observed_on"):
            errors.append(f"{word}: pre-existing task source URLs/date were not preserved")
        if old.get("review_status") != task.get("review_status") or old.get("reviewer_assigned") != task.get("reviewer_assigned") or old.get("reviewer_identity") != task.get("reviewer_identity") or old.get("reviewer_signed_at") != task.get("reviewer_signed_at") or old.get("approval") != task.get("approval"):
            errors.append(f"{word}: task snapshot review state changed")
        dims = old.get("review_dimensions", {})
        if any(dims.get(field) != "PENDING" for field in REVIEW_FIELDS):
            errors.append(f"{word}: packet snapshot must preserve all review dimensions as PENDING")
        observations = record.get("source_observations", [])
        if not isinstance(observations, list) or not observations:
            errors.append(f"{word}: source observations missing")
            continue
        cam = [o for o in observations if o.get("publisher") == "Cambridge University Press" and o.get("sense_role") == "SELECTED_SENSE" and o.get("label_scope") == "EXACT_SENSE_CEFR"]
        if len(cam) != 1 or cam[0].get("cefr_label") != CAMBRIDGE_SELECTED[word] or cam[0].get("part_of_speech") != entry.get("part_of_speech"):
            errors.append(f"{word}: Cambridge selected-sense label/POS mismatch")
        ox = [o for o in observations if o.get("publisher") == "Oxford University Press" and o.get("label_scope") in {"HEADWORD_POS_ONLY", "TOPIC_TAG_NOT_WORD_SENSE_CEFR"}]
        if not any(o.get("cefr_label") == OXFORD_LABELS[word] for o in ox):
            errors.append(f"{word}: expected Oxford headword/topic evidence missing")
        for obs in observations:
            if obs.get("observed_on") != DATE or obs.get("independent_review") is not False:
                errors.append(f"{word}: observation date/independence boundary invalid")
            parsed = urlparse(str(obs.get("source_url", "")))
            if parsed.scheme != "https" or parsed.hostname not in ALLOWED_HOSTS:
                errors.append(f"{word}: unapproved publisher URL host")
            if obs.get("capture_method") == "OFFICIAL_PDF_OPENED_TEXT":
                if obs.get("direct_page_access") != "DIRECT_PDF_OPENED" or parsed.hostname != "www.oxfordlearnersdictionaries.com":
                    errors.append(f"{word}: Oxford PDF direct-open provenance mismatch")
            elif obs.get("direct_page_access") != "NOT_CONFIRMED_SEARCH_INDEX_ONLY":
                errors.append(f"{word}: search extract cannot claim direct page access")
            if obs.get("label_scope") == "HEADWORD_POS_ONLY" and obs.get("sense_role") != "HEADWORD_LEVEL_LEAD":
                errors.append(f"{word}: Oxford headword/POS evidence scope was promoted")
        if record.get("independent_review_status") != "NOT_REVIEWED" or record.get("status") != "AUTHOR_SIDE_OBSERVATION_NOT_REVIEWED":
            errors.append(f"{word}: record must remain not reviewed")
        if record.get("independent_reviewer") is not None or record.get("independent_signoff") is not False or record.get("release_approval") is not False:
            errors.append(f"{word}: independent reviewer/signoff/approval cannot be fabricated")
        if record.get("example_grammar_qa", {}).get("originality_check") != "NOT_PERFORMED":
            errors.append(f"{word}: example originality cannot be claimed")
        if record.get("myanmar_accuracy_qa", {}).get("independent_fluent_myanmar_review") != "NOT_PERFORMED":
            errors.append(f"{word}: independent Myanmar review cannot be claimed")
        if record.get("example_grammar_qa", {}).get("independent_english_review") != "NOT_PERFORMED":
            errors.append(f"{word}: independent English example review cannot be claimed")
    conflict_words = {w for row in packet.get("source_conflicts", []) if row.get("status") == "UNRESOLVED_HOLD" for w in row.get("headwords", [])}
    if conflict_words != UNRESOLVED:
        errors.append("unresolved conflict set mismatch")
    for row in packet.get("source_conflicts", []):
        if row.get("status") != "UNRESOLVED_HOLD":
            errors.append("source conflict cannot be silently resolved")
    updates = [u for u in tasks.get("author_side_evidence_updates", []) if u.get("packet_path") == PACKET_REL]
    if len(updates) != 1 or set(updates[0].get("task_ids", [])) != set(EXPECTED.values()) or updates[0].get("observed_on") != DATE:
        errors.append("review task author-side evidence update pointer missing or incorrect")
    return errors

def main() -> int:
    shortlist = read_json(SHORTLIST_PATH)
    tasks = read_json(TASKS_PATH)
    packet = read_json(PACKET_PATH)
    errors = validate_data(shortlist, tasks, packet)
    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1
    print("PASS: 10 B2 source packets, 8 unresolved conflicts, 2 broad alignments; all 1,000 rows frozen, all reviews pending, no independent approval or release claims.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
