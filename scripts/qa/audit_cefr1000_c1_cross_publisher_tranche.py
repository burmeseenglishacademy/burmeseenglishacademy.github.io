#!/usr/bin/env python3
"""Fail-closed source, sense and no-approval audit for the C1 cross-publisher tranche."""
from __future__ import annotations
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "qa"))
from validate_cefr1000_ai_review_register import (
    SHORTLIST_PATH, TASKS_PATH, REGISTER_PATH, C1_PACKET_PATH, read, git_blob_sha
)
DATE = "2026-12-02"
PACKET_TASKS_SHA = "2a4a098a23910ebdf56d1507fe69e5d822848477"
CURRENT_TASKS_SHA = "b69eb17ce4bef363c774024439c2e2f928e68500"
EXPECTED = {
    "asset": ("CEFR1000-C1-0826", "C1", "B2"),
    "burden": ("CEFR1000-C1-0827", "C1", "C1"),
    "charter": ("CEFR1000-C1-0828", None, "C1"),
    "civilian": ("CEFR1000-C1-0829", "C2", "C1"),
    "coalition": ("CEFR1000-C1-0830", None, "C1"),
    "controversial": ("CEFR1000-C1-0831", "B2", "B2"),
    "discipline": ("CEFR1000-C1-0832", "B2", "B2"),
    "dominant": ("CEFR1000-C1-0833", None, "B2"),
    "furthermore": ("CEFR1000-C1-0834", "B2", None),
    "invasion": ("CEFR1000-C1-0835", "B2", "B2"),
}
REVIEW_FIELDS = (
    "english_definition_review", "myanmar_meaning_review", "original_example_review",
    "exact_sense_cefr_review", "cross_level_conflict_review", "legacy_wordnet_provenance_review",
    "named_entity_review", "unsubstantiated_cefr_risk_review",
)

def validate_c1_data(shortlist: dict[str, Any], tasks: dict[str, Any], packet: dict[str, Any],
                     register: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if packet.get("scope") != "CEFR-1000 ONLY" or packet.get("status") != "AUTHOR_SIDE_RESEARCH_LEADS_ONLY_NOT_INDEPENDENT_VERIFICATION":
        errors.append("C1 packet scope/status must remain author-side only")
    if packet.get("created_on") != DATE or packet.get("provenance", {}).get("observed_on") != DATE:
        errors.append("C1 packet observation date mismatch")
    provenance = packet.get("provenance", {})
    if provenance.get("author_side_only") is not True or provenance.get("independent_reviewer") is not None or provenance.get("independent_signoff") is not False:
        errors.append("C1 packet cannot claim independent review/signoff")
    frozen = packet.get("frozen_inputs", {})
    if frozen.get("shortlist_blob_sha") != git_blob_sha(SHORTLIST_PATH):
        errors.append("C1 packet shortlist blob SHA mismatch")
    if frozen.get("review_tasks_blob_sha") != PACKET_TASKS_SHA or git_blob_sha(TASKS_PATH) != CURRENT_TASKS_SHA:
        errors.append("C1 packet review-task blob SHA mismatch")
    if frozen.get("source_blob_sha") != "b04dd85db5cfae131c25aa4c73109778991b6fdc":
        errors.append("C1 packet starter-source blob SHA mismatch")
    if len(packet.get("records", [])) != 10:
        errors.append("C1 packet must contain exactly ten records")
    if {r.get("headword") for r in packet.get("records", [])} != set(EXPECTED):
        errors.append("C1 packet headword set mismatch")

    shortlist_by_key = {
        (r.get("level"), r.get("word"), r.get("part_of_speech"), r.get("source_path"), r.get("source_index"), r.get("source_blob_sha")): r
        for r in shortlist.get("entries", [])
    }
    tasks_by_id = {r.get("task_id"): r for r in tasks.get("tasks", [])}
    register_by_id = {r.get("task_id"): r for r in register.get("entries", [])}
    if len(shortlist.get("entries", [])) != 1000 or len(tasks.get("tasks", [])) != 1000:
        errors.append("canonical shortlist/tasks must remain exactly 1,000 rows")

    seen_ids: set[str] = set()
    for record in packet.get("records", []):
        word = record.get("headword")
        expected_id, cam_label, ox_label = EXPECTED.get(word, (None, None, None))
        task_id = record.get("task_id")
        if task_id != expected_id or task_id in seen_ids:
            errors.append(f"{word}: unexpected or duplicate task ID")
        seen_ids.add(task_id)
        source = record.get("shortlist_source", {})
        key = ("C1", word, record.get("part_of_speech"), source.get("source_path"), source.get("source_index"), source.get("source_blob_sha"))
        row = shortlist_by_key.get(key)
        if row is None:
            errors.append(f"{word}: frozen shortlist row not found")
            continue
        expected_snapshot = {"english_definition": row.get("english_definition"), "burmese_meaning": row.get("burmese_meaning"), "example_sentence": row.get("example_sentence")}
        if record.get("shortlist_snapshot") != expected_snapshot:
            errors.append(f"{word}: packet snapshot differs from canonical shortlist")
        if record.get("shortlist_sense") != row.get("english_definition") or record.get("shortlist_myanmar_meaning") != row.get("burmese_meaning") or record.get("shortlist_example") != row.get("example_sentence"):
            errors.append(f"{word}: packet text differs from canonical shortlist")
        if row.get("editorial_hold") is not True or row.get("release_approved") is not False:
            errors.append(f"{word}: canonical editorial hold/release flags changed")
        for field in ("reviewed_english", "reviewed_burmese", "reviewed_example", "reviewed_level", "reviewed_pronunciation"):
            if row.get(field) is not False:
                errors.append(f"{word}: canonical {field} must remain false")
        task = tasks_by_id.get(task_id, {})
        if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False:
            errors.append(f"{word}: human review task must remain pending/unapproved")
        if task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None:
            errors.append(f"{word}: human reviewer identity/signature must remain empty")
        for field in REVIEW_FIELDS:
            if task.get(field) != "PENDING":
                errors.append(f"{word}: canonical {field} must remain PENDING")

        observations = record.get("source_observations", [])
        if len(observations) < 2:
            errors.append(f"{word}: two publisher observations required")
        if any(not str(o.get("source_url", "")).startswith("https://") or o.get("observed_on") != DATE or o.get("independent_review") is not False for o in observations):
            errors.append(f"{word}: invalid source URL/date/independence boundary")
        cam = next((o for o in observations if o.get("publisher") == "Cambridge University Press"), None)
        ox = next((o for o in observations if o.get("publisher") == "Oxford University Press"), None)
        if cam is None or ox is None:
            errors.append(f"{word}: Cambridge and Oxford observations required")
        else:
            if cam.get("cefr_label") != cam_label or ox.get("cefr_label") != ox_label:
                errors.append(f"{word}: publisher CEFR observation changed")
            if ox.get("cefr_label") is not None and ox.get("label_scope") != "HEADWORD_POS_ONLY":
                errors.append(f"{word}: Oxford CEFR marker must remain headword/POS only")

        if record.get("status") != "AUTHOR_SIDE_OBSERVATION_NOT_REVIEWED" or record.get("independent_review_status") != "NOT_REVIEWED" or record.get("independent_reviewer") is not None or record.get("independent_signoff") is not False or record.get("release_approval") is not False:
            errors.append(f"{word}: packet row cannot claim independent review or release approval")
        ai = register_by_id.get(task_id, {})
        if ai.get("ai_review_status") != "AI_REVIEWED_HOLD" or not isinstance(ai.get("ai_review"), dict):
            errors.append(f"{word}: AI register row must remain AI_REVIEWED_HOLD")
            continue
        review = ai["ai_review"]
        if review.get("overall_verdict") != "HOLD" or review.get("source_packet_path") != "draft/CEFR-1000-EVIDENCE-2026-12-02-C1-CROSS-PUBLISHER-EXACT-SENSE-TRIAGE.json":
            errors.append(f"{word}: AI review packet binding/verdict mismatch")
        if review.get("source_packet_blob_sha") != git_blob_sha(C1_PACKET_PATH):
            errors.append(f"{word}: AI review packet blob SHA mismatch")
        if review.get("source_observations") != observations:
            errors.append(f"{word}: AI source observations differ from frozen packet")
        if ai.get("source_evidence_urls") != list(dict.fromkeys(o.get("source_url") for o in observations)):
            errors.append(f"{word}: AI source URL list differs from packet")
        if ai.get("source_observed_on") != [DATE]:
            errors.append(f"{word}: AI source observation dates mismatch")
        for field in ("independent_review", "human_signoff", "approval", "release_eligible"):
            if review.get(field) is not False:
                errors.append(f"{word}: AI assessment must keep {field}=false")
        if set(review.get("dimensions", {})) != {"english_definition", "myanmar_meaning", "example_sentence", "exact_sense_cefr", "cross_level_conflict", "legacy_wordnet_provenance", "named_entity_risk", "unsubstantiated_cefr_risk"}:
            errors.append(f"{word}: AI review dimensions incomplete")
    if packet.get("counts", {}).get("records") != 10 or packet.get("counts", {}).get("independent_approvals") != 0:
        errors.append("C1 packet counts/approval boundary mismatch")
    if register.get("counts_by_level", {}).get("C1") != {"total":200,"ai_reviewed":40,"pending":160,"hold":40,"pass":0}:
        errors.append("C1 AI register counts mismatch")
    return errors

def main() -> int:
    errors = validate_c1_data(read(SHORTLIST_PATH), read(ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"), read(C1_PACKET_PATH), read(REGISTER_PATH))
    if errors:
        for error in errors:
            print("FAIL:", error)
        return 1
    print("PASS: ten C1 source rows are frozen, Cambridge/Oxford observations are dated, all ten AI rows remain HOLD, and no human/release approvals were written.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
