#!/usr/bin/env python3
"""Fail-closed integrity audit for the 2 Dec 2026 B1 next-tranche evidence packet."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
SHORTLIST_PATH = ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH = ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-02-B1-NEXT-TRANCHE-EXACT-SENSE-TRIAGE.json"
REGISTER_PATH = ROOT / "draft/CEFR-1000-AI-REVIEW-REGISTER.json"
DATE = "2026-12-02"
PACKET_TASKS_SHA = "2a4a098a23910ebdf56d1507fe69e5d822848477"
CURRENT_TASKS_SHA = "b69eb17ce4bef363c774024439c2e2f928e68500"
EXPECTED = {
    "civil": ("CEFR1000-B1-0411", None, None),
    "none": ("CEFR1000-B1-0412", None, None),
    "ship": ("CEFR1000-B1-0413", "A2", "A2"),
    "worst": ("CEFR1000-B1-0414", "A2", "A2"),
    "band": ("CEFR1000-B1-0415", "A1", "A1"),
    "fan": ("CEFR1000-B1-0416", "B1", "A2"),
    "lack": ("CEFR1000-B1-0417", "B1", "B1"),
    "multiple": ("CEFR1000-B1-0418", None, None),
    "operation": ("CEFR1000-B1-0419", None, "B2"),
    "organization": ("CEFR1000-B1-0420", "B1", "A2"),
}
REVIEW_FIELDS = (
    "english_definition_review", "myanmar_meaning_review", "original_example_review",
    "exact_sense_cefr_review", "cross_level_conflict_review", "legacy_wordnet_provenance_review",
    "named_entity_review", "unsubstantiated_cefr_risk_review",
)

def read(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"{path.name} must be a JSON object")
    return value

def git_blob_sha(path: Path) -> str:
    raw = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()

def validate_data(shortlist: dict[str, Any], tasks: dict[str, Any], packet: dict[str, Any],
                  register: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if packet.get("scope") != "CEFR-1000 ONLY":
        errors.append("packet scope mismatch")
    if packet.get("status") != "AUTHOR_SIDE_RESEARCH_LEADS_ONLY_NOT_INDEPENDENT_VERIFICATION":
        errors.append("packet must remain author-side only")
    if packet.get("created_on") != DATE or packet.get("provenance", {}).get("observed_on") != DATE:
        errors.append("packet observation date mismatch")
    provenance = packet.get("provenance", {})
    if provenance.get("independent_reviewer") is not None or provenance.get("independent_signoff") is not False or provenance.get("author_side_only") is not True:
        errors.append("packet cannot claim independent review or signoff")
    if provenance.get("direct_page_access") != "NOT_CONFIRMED_DIRECT_PAGE_OPEN":
        errors.append("direct-page access limitation must be explicit")
    frozen = packet.get("frozen_inputs", {})
    if frozen.get("shortlist_blob_sha") != git_blob_sha(SHORTLIST_PATH):
        errors.append("shortlist frozen blob SHA mismatch")
    if frozen.get("review_tasks_blob_sha") != PACKET_TASKS_SHA or git_blob_sha(TASKS_PATH) != CURRENT_TASKS_SHA:
        errors.append("review-task frozen blob SHA mismatch")
    if len(packet.get("records", [])) != 10:
        errors.append("packet must contain exactly ten B1 records")
    if {r.get("headword") for r in packet.get("records", [])} != set(EXPECTED):
        errors.append("packet headword set mismatch")
    shortlist_by_key = {
        (r.get("level"), r.get("word"), r.get("part_of_speech"), r.get("source_path"), r.get("source_index"), r.get("source_blob_sha")): r
        for r in shortlist.get("entries", [])
    }
    task_by_id = {r.get("task_id"): r for r in tasks.get("tasks", [])}
    register_by_id = {r.get("task_id"): r for r in register.get("entries", [])}
    if len(shortlist.get("entries", [])) != 1000 or len(tasks.get("tasks", [])) != 1000:
        errors.append("canonical shortlist/tasks must remain 1,000 rows")
    if shortlist.get("scope_target") != {x: 200 for x in ("A1", "A2", "B1", "B2", "C1")}:
        errors.append("canonical shortlist level targets changed")
    seen_ids = set()
    for record in packet.get("records", []):
        word = record.get("headword")
        expected_id, cam_label, ox_label = EXPECTED.get(word, (None, None, None))
        task_id = record.get("task_id")
        if task_id != expected_id or task_id in seen_ids:
            errors.append(f"{word}: unexpected or duplicate task ID")
        seen_ids.add(task_id)
        source = record.get("shortlist_source", {})
        key = ("B1", word, record.get("part_of_speech"), source.get("source_path"), source.get("source_index"), source.get("source_blob_sha"))
        row = shortlist_by_key.get(key)
        if row is None:
            errors.append(f"{word}: source row not found in frozen shortlist")
            continue
        snap = record.get("shortlist_snapshot", {})
        expected_snapshot = {"english_definition": row.get("english_definition"), "burmese_meaning": row.get("burmese_meaning"), "example_sentence": row.get("example_sentence")}
        if snap != expected_snapshot:
            errors.append(f"{word}: shortlist snapshot mismatch")
        if record.get("shortlist_sense") != row.get("english_definition") or record.get("shortlist_myanmar_meaning") != row.get("burmese_meaning") or record.get("shortlist_example") != row.get("example_sentence"):
            errors.append(f"{word}: packet text differs from shortlist")
        if row.get("editorial_hold") is not True or row.get("release_approved") is not False:
            errors.append(f"{word}: canonical editorial hold/release flag changed")
        for field in ("reviewed_english", "reviewed_burmese", "reviewed_example", "reviewed_level", "reviewed_pronunciation"):
            if row.get(field) is not False:
                errors.append(f"{word}: canonical {field} must remain false")
        task = task_by_id.get(task_id, {})
        if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False:
            errors.append(f"{word}: canonical human task must remain pending and unapproved")
        if task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None:
            errors.append(f"{word}: human reviewer identity/signature must remain empty")
        for field in REVIEW_FIELDS:
            if task.get(field) != "PENDING":
                errors.append(f"{word}: canonical {field} must remain PENDING")
        observations = record.get("source_observations", [])
        if len(observations) < 2:
            errors.append(f"{word}: at least two publisher observations are required")
        if any(not str(o.get("source_url", "")).startswith("https://") or o.get("observed_on") != DATE for o in observations):
            errors.append(f"{word}: source URL/date invalid")
        if any(o.get("independent_review") is not False or o.get("direct_page_access") != "NOT_CONFIRMED_DIRECT_PAGE_OPEN" for o in observations):
            errors.append(f"{word}: source observations overclaim independence/direct access")
        cam = next((o for o in observations if o.get("publisher") == "Cambridge University Press"), None)
        ox = next((o for o in observations if o.get("publisher") == "Oxford University Press"), None)
        if cam is None or ox is None:
            errors.append(f"{word}: Cambridge and Oxford observations are both required")
        else:
            if cam.get("cefr_label") != cam_label or ox.get("cefr_label") != ox_label:
                errors.append(f"{word}: captured publisher CEFR marker changed")
            if ox.get("label_scope") == "HEADWORD_POS_ONLY" and ox.get("cefr_label") is not None and "headword/POS" not in ox.get("exact_sense_summary", ""):
                errors.append(f"{word}: Oxford headword/POS scope must be explicit")
        if record.get("independent_review_status") != "NOT_REVIEWED" or record.get("independent_reviewer") is not None or record.get("independent_signoff") is not False or record.get("release_approval") is not False:
            errors.append(f"{word}: packet must not claim independent review or release approval")
        if record.get("status") != "AUTHOR_SIDE_OBSERVATION_NOT_REVIEWED":
            errors.append(f"{word}: packet row status must remain author-side only")
        ai = register_by_id.get(task_id, {})
        review = ai.get("ai_review", {})
        packet_path = "draft/CEFR-1000-EVIDENCE-2026-12-02-B1-NEXT-TRANCHE-EXACT-SENSE-TRIAGE.json"
        packet_sha = register.get("frozen_inputs", {}).get("b1_next_tranche_packet_blob_sha")
        if ai.get("ai_review_status") != "AI_REVIEWED_HOLD" or not isinstance(review, dict):
            errors.append(f"{word}: AI register row must remain AI_REVIEWED_HOLD")
        if review.get("source_packet_path") != packet_path or review.get("source_packet_blob_sha") != packet_sha:
            errors.append(f"{word}: AI assessment source packet binding mismatch")
        if review.get("source_observations") != observations:
            errors.append(f"{word}: AI source observations differ from packet")
        urls = list(dict.fromkeys(o.get("source_url") for o in observations))
        dates = list(dict.fromkeys(o.get("observed_on") for o in observations))
        if ai.get("source_evidence_urls") != urls or ai.get("source_observed_on") != dates:
            errors.append(f"{word}: AI source URL/date register differs from packet")
        for flag in ("independent_review", "human_signoff", "approval", "release_eligible"):
            if review.get(flag) is not False:
                errors.append(f"{word}: AI review must not claim {flag}")
        if review.get("overall_verdict") != "HOLD":
            errors.append(f"{word}: AI verdict must remain HOLD")
    if packet.get("legacy_wordnet_context", {}).get("headword_synset_mapping_performed") is not False:
        errors.append("packet must not claim WordNet mapping")
    if packet.get("named_entity_screening", {}).get("status") != "NOT_PERFORMED":
        errors.append("packet must not claim exhaustive named-entity screening")
    if packet.get("cross_level_conflict_screening", {}).get("status") != "PARTIAL_SENSE_NOTES_ONLY":
        errors.append("packet must not claim project-wide cross-level screening")
    if register.get("summary", {}).get("ai_reviewed") != 105 or register.get("summary", {}).get("ai_reviewed_hold") != 105 or register.get("summary", {}).get("pending_ai_review") != 895 or register.get("summary", {}).get("ai_reviewed_pass") != 0:
        errors.append("AI register summary must show 105 held, 895 pending, zero pass")
    if register.get("counts_by_level", {}).get("B1") != {"total": 200, "ai_reviewed": 20, "pending": 180, "hold": 20, "pass": 0}:
        errors.append("B1 AI register counts mismatch")
    return errors

def main() -> int:
    shortlist = read(SHORTLIST_PATH)
    tasks = read(TASKS_PATH)
    packet = read(PACKET_PATH)
    register = read(REGISTER_PATH)
    errors = validate_data(shortlist, tasks, packet, register)
    if git_blob_sha(SHORTLIST_PATH) != packet.get("frozen_inputs", {}).get("shortlist_blob_sha"):
        errors.append("shortlist Git blob SHA mismatch")
    if git_blob_sha(TASKS_PATH) != CURRENT_TASKS_SHA:
        errors.append("review-task Git blob SHA mismatch")
    if git_blob_sha(PACKET_PATH) != register.get("frozen_inputs", {}).get("b1_next_tranche_packet_blob_sha"):
        errors.append("B1 packet Git blob SHA mismatch")
    if errors:
        for error in errors:
            print("FAIL:", error)
        return 1
    print("PASS: 10 B1 next-tranche source snapshots, Cambridge/Oxford labels, AI HOLD rows, provenance and no-approval boundaries are valid.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
