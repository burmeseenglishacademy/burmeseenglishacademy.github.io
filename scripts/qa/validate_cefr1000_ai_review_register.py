#!/usr/bin/env python3
"""Validate the separate AI-review register without changing human review or release flags."""
from __future__ import annotations
import hashlib
import json
import sys
from collections import Counter
from datetime import date
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
SHORTLIST_PATH = ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH = ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
SOURCE_REGISTER_PATH = ROOT / "draft/CEFR-1000-SOURCE-EVIDENCE-REGISTER.json"
PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-02-B2-THIRD-TRANCHE-EXACT-SENSE-TRIAGE.json"
A1_PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-02-A1-COMMON-VERB-EXACT-SENSE-TRIAGE.json"
A1_HOME_NOUNS_PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-02-A1-HOME-AND-ROOM-NOUNS-EXACT-SENSE-TRIAGE.json"
A2_PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-02-A2-CROSS-PUBLISHER-EXACT-SENSE-TRIAGE.json"
B1_PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-02-B1-NEXT-TRANCHE-EXACT-SENSE-TRIAGE.json"
C1_PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-02-C1-CROSS-PUBLISHER-EXACT-SENSE-TRIAGE.json"
C1_NEXT_PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-02-C1-NEXT-TRANCHE-EXACT-SENSE-TRIAGE.json"
C1_THIRD_PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-02-C1-THIRD-TRANCHE-EXACT-SENSE-TRIAGE.json"
C1_FOURTH_PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-02-C1-FOURTH-TRANCHE-EXACT-SENSE-TRIAGE.json"
B1_EARLY_PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-02-B1-EARLY-TRANCHE-EXACT-SENSE-TRIAGE.json"
REGISTER_PATH = ROOT / "draft/CEFR-1000-AI-REVIEW-REGISTER.json"
LEVELS = ("A1", "A2", "B1", "B2", "C1")
DIMENSIONS = ("english_definition", "myanmar_meaning", "example_sentence", "exact_sense_cefr",
              "cross_level_conflict", "legacy_wordnet_provenance", "named_entity_risk",
              "unsubstantiated_cefr_risk")
BLOCKING_PASS_STATUSES = {"HOLD", "REVISE", "UNVERIFIED", "SURFACE_SCAN_ONLY", "NOT_REVIEWED", "UNKNOWN", "MISSING", "REVIEWED_WITH_LIMITATION"}
REVIEWED_BY_PACKET = {
    "draft/CEFR-1000-EVIDENCE-2026-12-02-B2-THIRD-TRANCHE-EXACT-SENSE-TRIAGE.json": {
        "CEFR1000-B2-0625", "CEFR1000-B2-0626", "CEFR1000-B2-0627", "CEFR1000-B2-0628",
        "CEFR1000-B2-0629", "CEFR1000-B2-0630", "CEFR1000-B2-0631", "CEFR1000-B2-0632",
        "CEFR1000-B2-0633", "CEFR1000-B2-0635"
    },
    "draft/CEFR-1000-EVIDENCE-2026-12-02-A1-COMMON-VERB-EXACT-SENSE-TRIAGE.json": {
        "CEFR1000-A1-0031", "CEFR1000-A1-0034", "CEFR1000-A1-0041", "CEFR1000-A1-0045",
        "CEFR1000-A1-0046", "CEFR1000-A1-0048", "CEFR1000-A1-0049", "CEFR1000-A1-0050",
        "CEFR1000-A1-0053", "CEFR1000-A1-0055"
    },
    "draft/CEFR-1000-EVIDENCE-2026-12-02-A2-CROSS-PUBLISHER-EXACT-SENSE-TRIAGE.json": {
        "CEFR1000-A2-0204", "CEFR1000-A2-0207", "CEFR1000-A2-0208", "CEFR1000-A2-0211",
        "CEFR1000-A2-0217", "CEFR1000-A2-0222", "CEFR1000-A2-0229", "CEFR1000-A2-0233",
        "CEFR1000-A2-0238", "CEFR1000-A2-0239", "CEFR1000-A2-0242", "CEFR1000-A2-0254",
        "CEFR1000-A2-0265", "CEFR1000-A2-0269", "CEFR1000-A2-0298"
    },
    "draft/CEFR-1000-EVIDENCE-2026-12-02-B1-NEXT-TRANCHE-EXACT-SENSE-TRIAGE.json": {
        "CEFR1000-B1-0411", "CEFR1000-B1-0412", "CEFR1000-B1-0413", "CEFR1000-B1-0414",
        "CEFR1000-B1-0415", "CEFR1000-B1-0416", "CEFR1000-B1-0417", "CEFR1000-B1-0418",
        "CEFR1000-B1-0419", "CEFR1000-B1-0420"
    },
    "draft/CEFR-1000-EVIDENCE-2026-12-02-C1-CROSS-PUBLISHER-EXACT-SENSE-TRIAGE.json": {
        "CEFR1000-C1-0826", "CEFR1000-C1-0827", "CEFR1000-C1-0828", "CEFR1000-C1-0829",
        "CEFR1000-C1-0830", "CEFR1000-C1-0831", "CEFR1000-C1-0832", "CEFR1000-C1-0833",
        "CEFR1000-C1-0834", "CEFR1000-C1-0835"
    }
}
REVIEWED_BY_PACKET["draft/CEFR-1000-EVIDENCE-2026-12-02-C1-NEXT-TRANCHE-EXACT-SENSE-TRIAGE.json"] = {"CEFR1000-C1-0801", "CEFR1000-C1-0802", "CEFR1000-C1-0803", "CEFR1000-C1-0804", "CEFR1000-C1-0805", "CEFR1000-C1-0806", "CEFR1000-C1-0807", "CEFR1000-C1-0808", "CEFR1000-C1-0809", "CEFR1000-C1-0810"}
REVIEWED_BY_PACKET["draft/CEFR-1000-EVIDENCE-2026-12-02-C1-THIRD-TRANCHE-EXACT-SENSE-TRIAGE.json"] = {"CEFR1000-C1-0811", "CEFR1000-C1-0812", "CEFR1000-C1-0813", "CEFR1000-C1-0814", "CEFR1000-C1-0815", "CEFR1000-C1-0816", "CEFR1000-C1-0817", "CEFR1000-C1-0818", "CEFR1000-C1-0819", "CEFR1000-C1-0820"}
REVIEWED_BY_PACKET["draft/CEFR-1000-EVIDENCE-2026-12-02-C1-FOURTH-TRANCHE-EXACT-SENSE-TRIAGE.json"] = {"CEFR1000-C1-0821", "CEFR1000-C1-0822", "CEFR1000-C1-0823", "CEFR1000-C1-0824", "CEFR1000-C1-0825", "CEFR1000-C1-0836", "CEFR1000-C1-0837", "CEFR1000-C1-0838", "CEFR1000-C1-0839", "CEFR1000-C1-0840"}
REVIEWED_BY_PACKET["draft/CEFR-1000-EVIDENCE-2026-12-02-B1-EARLY-TRANCHE-EXACT-SENSE-TRIAGE.json"] = {"CEFR1000-B1-0402","CEFR1000-B1-0404","CEFR1000-B1-0406","CEFR1000-B1-0408","CEFR1000-B1-0410","CEFR1000-B1-0421","CEFR1000-B1-0422","CEFR1000-B1-0423","CEFR1000-B1-0425","CEFR1000-B1-0426"}
REVIEWED_BY_PACKET["draft/CEFR-1000-EVIDENCE-2026-12-02-A1-HOME-AND-ROOM-NOUNS-EXACT-SENSE-TRIAGE.json"] = {"CEFR1000-A1-0094", "CEFR1000-A1-0095", "CEFR1000-A1-0096", "CEFR1000-A1-0097", "CEFR1000-A1-0164", "CEFR1000-A1-0165", "CEFR1000-A1-0166", "CEFR1000-A1-0167", "CEFR1000-A1-0168", "CEFR1000-A1-0169"}
REVIEWED_IDS = set().union(*REVIEWED_BY_PACKET.values())
PACKET_SHA_KEYS = {
    "draft/CEFR-1000-EVIDENCE-2026-12-02-C1-NEXT-TRANCHE-EXACT-SENSE-TRIAGE.json": "c1_next_tranche_packet_blob_sha",
    "draft/CEFR-1000-EVIDENCE-2026-12-02-B2-THIRD-TRANCHE-EXACT-SENSE-TRIAGE.json": "b2_third_tranche_packet_blob_sha",
    "draft/CEFR-1000-EVIDENCE-2026-12-02-A1-COMMON-VERB-EXACT-SENSE-TRIAGE.json": "a1_common_verb_packet_blob_sha",
    "draft/CEFR-1000-EVIDENCE-2026-12-02-A1-HOME-AND-ROOM-NOUNS-EXACT-SENSE-TRIAGE.json": "a1_home_nouns_packet_blob_sha",
    "draft/CEFR-1000-EVIDENCE-2026-12-02-A2-CROSS-PUBLISHER-EXACT-SENSE-TRIAGE.json": "a2_cross_publisher_packet_blob_sha",
    "draft/CEFR-1000-EVIDENCE-2026-12-02-B1-NEXT-TRANCHE-EXACT-SENSE-TRIAGE.json": "b1_next_tranche_packet_blob_sha",
    "draft/CEFR-1000-EVIDENCE-2026-12-02-C1-CROSS-PUBLISHER-EXACT-SENSE-TRIAGE.json": "c1_cross_publisher_packet_blob_sha",
    "draft/CEFR-1000-EVIDENCE-2026-12-02-C1-THIRD-TRANCHE-EXACT-SENSE-TRIAGE.json": "c1_third_tranche_packet_blob_sha",
    "draft/CEFR-1000-EVIDENCE-2026-12-02-C1-FOURTH-TRANCHE-EXACT-SENSE-TRIAGE.json": "c1_fourth_tranche_packet_blob_sha",
    "draft/CEFR-1000-EVIDENCE-2026-12-02-B1-EARLY-TRANCHE-EXACT-SENSE-TRIAGE.json": "b1_early_tranche_packet_blob_sha"
}
PACKET_PATH_KEYS = {
    "draft/CEFR-1000-EVIDENCE-2026-12-02-C1-NEXT-TRANCHE-EXACT-SENSE-TRIAGE.json": "c1_next_tranche_packet_path",
    "draft/CEFR-1000-EVIDENCE-2026-12-02-B2-THIRD-TRANCHE-EXACT-SENSE-TRIAGE.json": "b2_third_tranche_packet_path",
    "draft/CEFR-1000-EVIDENCE-2026-12-02-A1-COMMON-VERB-EXACT-SENSE-TRIAGE.json": "a1_common_verb_packet_path",
    "draft/CEFR-1000-EVIDENCE-2026-12-02-A1-HOME-AND-ROOM-NOUNS-EXACT-SENSE-TRIAGE.json": "a1_home_nouns_packet_path",
    "draft/CEFR-1000-EVIDENCE-2026-12-02-A2-CROSS-PUBLISHER-EXACT-SENSE-TRIAGE.json": "a2_cross_publisher_packet_path",
    "draft/CEFR-1000-EVIDENCE-2026-12-02-B1-NEXT-TRANCHE-EXACT-SENSE-TRIAGE.json": "b1_next_tranche_packet_path",
    "draft/CEFR-1000-EVIDENCE-2026-12-02-C1-CROSS-PUBLISHER-EXACT-SENSE-TRIAGE.json": "c1_cross_publisher_packet_path",
    "draft/CEFR-1000-EVIDENCE-2026-12-02-C1-THIRD-TRANCHE-EXACT-SENSE-TRIAGE.json": "c1_third_tranche_packet_path",
    "draft/CEFR-1000-EVIDENCE-2026-12-02-C1-FOURTH-TRANCHE-EXACT-SENSE-TRIAGE.json": "c1_fourth_tranche_packet_path",
    "draft/CEFR-1000-EVIDENCE-2026-12-02-B1-EARLY-TRANCHE-EXACT-SENSE-TRIAGE.json": "b1_early_tranche_packet_path"
}

def read(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"{path.name} must be a JSON object")
    return value

def git_blob_sha(path: Path) -> str:
    raw = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()

def validate_data(shortlist: dict[str, Any], tasks: dict[str, Any], source_register: dict[str, Any],
                  packet: dict[str, Any], register: dict[str, Any],
                  a1_packet: dict[str, Any] | None = None,
                  a2_packet: dict[str, Any] | None = None,
                  b1_packet: dict[str, Any] | None = None,
                  c1_packet: dict[str, Any] | None = None,
                  c1_next_packet: dict[str, Any] | None = None,
                  c1_third_packet: dict[str, Any] | None = None,
                  c1_fourth_packet: dict[str, Any] | None = None,
                  b1_early_packet: dict[str, Any] | None = None,
                  a1_home_nouns_packet: dict[str, Any] | None = None) -> list[str]:
    errors: list[str] = []
    packet_docs = {PACKET_PATH.relative_to(ROOT).as_posix(): packet}
    if a1_packet is not None:
        packet_docs[A1_PACKET_PATH.relative_to(ROOT).as_posix()] = a1_packet
    if a2_packet is not None:
        packet_docs[A2_PACKET_PATH.relative_to(ROOT).as_posix()] = a2_packet
    if b1_packet is not None:
        packet_docs[B1_PACKET_PATH.relative_to(ROOT).as_posix()] = b1_packet
    if c1_packet is not None:
        packet_docs[C1_PACKET_PATH.relative_to(ROOT).as_posix()] = c1_packet
    if c1_next_packet is not None:
        packet_docs[C1_NEXT_PACKET_PATH.relative_to(ROOT).as_posix()] = c1_next_packet
    if c1_third_packet is not None:
        packet_docs[C1_THIRD_PACKET_PATH.relative_to(ROOT).as_posix()] = c1_third_packet
    if c1_fourth_packet is not None:
        packet_docs[C1_FOURTH_PACKET_PATH.relative_to(ROOT).as_posix()] = c1_fourth_packet
    if b1_early_packet is not None:
        packet_docs[B1_EARLY_PACKET_PATH.relative_to(ROOT).as_posix()] = b1_early_packet
    if a1_home_nouns_packet is not None:
        packet_docs[A1_HOME_NOUNS_PACKET_PATH.relative_to(ROOT).as_posix()] = a1_home_nouns_packet
    if register.get("scope") != "CEFR-1000 ONLY":
        errors.append("AI register scope must be CEFR-1000 ONLY")
    if register.get("status") != "AI_REVIEW_IN_PROGRESS_NOT_RELEASE_READY":
        errors.append("AI register must remain in progress and not release-ready")
    if register.get("review_mode") != "AI_REVIEWED_NOT_INDEPENDENT":
        errors.append("AI review mode must not claim independence")
    model = register.get("model", {})
    if model.get("name") != "GPT-6" or model.get("independent") is not False:
        errors.append("AI model provenance/independence boundary is invalid")
    policy = register.get("policy", {})
    for field in ("canonical_shortlist_is_read_only", "canonical_review_tasks_are_read_only",
                  "human_review_fields_must_remain_pending", "ai_review_never_sets_release_approval",
                  "ai_review_never_claims_independent_verification"):
        if policy.get(field) is not True:
            errors.append(f"AI policy boundary missing/false: {field}")
    if register.get("created_on") != "2026-12-02":
        errors.append("AI register creation date mismatch")

    entries = shortlist.get("entries", [])
    task_rows = tasks.get("tasks", [])
    records = register.get("entries", [])
    if len(entries) != 1000 or len(task_rows) != 1000 or len(records) != 1000:
        errors.append("shortlist, review tasks and AI register must each contain exactly 1,000 rows")
    if shortlist.get("scope_target") != {level: 200 for level in LEVELS}:
        errors.append("shortlist target must remain exactly 200 per CEFR level")
    if tasks.get("scope") != "CEFR-1000 ONLY":
        errors.append("review-task scope mismatch")
    task_by_id = {row.get("task_id"): row for row in task_rows if isinstance(row, dict)}
    shortlist_by_key = {
        (row.get("level"), row.get("word"), row.get("part_of_speech"), row.get("source_path"),
         row.get("source_index"), row.get("source_blob_sha")): row
        for row in entries if isinstance(row, dict)
    }
    record_by_id = {row.get("task_id"): row for row in records if isinstance(row, dict)}
    if len(record_by_id) != len(records):
        errors.append("duplicate or malformed AI register task IDs")
    if set(record_by_id) != set(task_by_id):
        errors.append("AI register task IDs do not match the 1,000 review tasks")

    actual_counts = Counter(row.get("level") for row in entries if isinstance(row, dict))
    task_counts = Counter(row.get("level") for row in task_rows if isinstance(row, dict))
    reviewed_counts = Counter()
    pending_counts = Counter()
    hold_counts = Counter()
    pass_counts = Counter()
    seen_senses = set()

    for task_id, task in task_by_id.items():
        key = (task.get("level"), task.get("headword"), task.get("part_of_speech"), task.get("source_path"),
               task.get("source_index"), task.get("source_blob_sha"))
        source = shortlist_by_key.get(key)
        record = record_by_id.get(task_id)
        if source is None or record is None:
            errors.append(f"{task_id}: missing matching shortlist or AI register row")
            continue
        sense_key = (str(source.get("level")), str(source.get("word")).casefold(),
                     str(source.get("part_of_speech")).casefold(), " ".join(str(source.get("english_definition","")).casefold().split()))
        if sense_key in seen_senses:
            errors.append(f"{task_id}: duplicate headword/POS/sense")
        seen_senses.add(sense_key)
        expected_snapshot = {
            "english_definition": source.get("english_definition"),
            "burmese_meaning": source.get("burmese_meaning"),
            "example_sentence": source.get("example_sentence")
        }
        if record.get("input_snapshot") != expected_snapshot:
            errors.append(f"{task_id}: AI review input snapshot differs from the frozen shortlist")
        for field in ("headword", "level", "part_of_speech", "source_path", "source_index",
                      "source_blob_sha", "shortlist_blob_sha"):
            expected = task.get("headword" if field == "headword" else field)
            if record.get(field) != expected:
                errors.append(f"{task_id}: AI register {field} does not match review task")
        if record.get("source_evidence_urls") is None or not isinstance(record.get("source_evidence_urls"), list):
            errors.append(f"{task_id}: source_evidence_urls must be an array")
        else:
            for url in record["source_evidence_urls"]:
                if not isinstance(url, str) or not url.startswith("https://"):
                    errors.append(f"{task_id}: non-HTTPS source URL")
        if not isinstance(record.get("evidence_refs"), list):
            errors.append(f"{task_id}: evidence_refs must be an array")
        if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False:
            errors.append(f"{task_id}: canonical human review task was changed")
        if task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None:
            errors.append(f"{task_id}: human reviewer identity/signature must remain empty")
        for field in DIMENSIONS:
            task_field = {
                "english_definition":"english_definition_review",
                "myanmar_meaning":"myanmar_meaning_review",
                "example_sentence":"original_example_review",
                "exact_sense_cefr":"exact_sense_cefr_review",
                "cross_level_conflict":"cross_level_conflict_review",
                "legacy_wordnet_provenance":"legacy_wordnet_provenance_review",
                "named_entity_risk":"named_entity_review",
                "unsubstantiated_cefr_risk":"unsubstantiated_cefr_risk_review"
            }[field]
            if task.get(task_field) != "PENDING":
                errors.append(f"{task_id}: canonical {task_field} must remain PENDING")
        if source.get("editorial_hold") is not True:
            errors.append(f"{task_id}: canonical editorial hold was removed")
        for field in ("reviewed_english", "reviewed_burmese", "reviewed_example",
                      "reviewed_level", "reviewed_pronunciation", "release_approved"):
            if source.get(field) is not False:
                errors.append(f"{task_id}: canonical {field} must remain false")

        status = record.get("ai_review_status")
        ai_review = record.get("ai_review")
        if task_id in REVIEWED_IDS:
            reviewed_counts[task.get("level")] += 1
            if status == "AI_REVIEWED_HOLD":
                hold_counts[task.get("level")] += 1
                expected_verdict = "HOLD"
            elif status == "AI_REVIEWED_PASS":
                pass_counts[task.get("level")] += 1
                expected_verdict = "PASS"
            else:
                errors.append(f"{task_id}: reviewed row must be AI_REVIEWED_HOLD or AI_REVIEWED_PASS")
                continue
            if not isinstance(ai_review, dict):
                errors.append(f"{task_id}: reviewed row requires an AI assessment object")
                continue
            if ai_review.get("reviewer_kind") != "AI_MODEL" or ai_review.get("model_name") != "GPT-6":
                errors.append(f"{task_id}: AI reviewer/model provenance missing")
            if ai_review.get("reviewed_on") != "2026-12-02":
                errors.append(f"{task_id}: AI review date mismatch")
            for field in ("independent_review", "human_signoff", "approval", "release_eligible"):
                if ai_review.get(field) is not False:
                    errors.append(f"{task_id}: AI review must not claim {field}")
            if ai_review.get("overall_verdict") != expected_verdict:
                errors.append(f"{task_id}: AI verdict does not match AI review status")
            expected_packet_path = next((path for path, ids in REVIEWED_BY_PACKET.items() if task_id in ids), None)
            if expected_packet_path is None:
                errors.append(f"{task_id}: reviewed task has no registered source packet")
                continue
            expected_sha_key = PACKET_SHA_KEYS[expected_packet_path]
            frozen_inputs = register.get("frozen_inputs", {})
            if frozen_inputs.get(PACKET_PATH_KEYS[expected_packet_path]) != expected_packet_path:
                errors.append(f"{task_id}: frozen source packet path mismatch")
            if ai_review.get("source_packet_path") != expected_packet_path:
                errors.append(f"{task_id}: source packet path mismatch")
            if ai_review.get("source_packet_blob_sha") != frozen_inputs.get(expected_sha_key):
                errors.append(f"{task_id}: source packet blob SHA mismatch")
            packet_doc = packet_docs.get(expected_packet_path)
            packet_record = next((r for r in packet_doc.get("records", []) if r.get("task_id") == task_id), None) if packet_doc else None
            if packet_record is None or ai_review.get("source_observations") != packet_record.get("source_observations"):
                errors.append(f"{task_id}: AI review source observations are not bound to the frozen packet")
            if packet_record is not None:
                expected_urls = list(dict.fromkeys(o.get("source_url") for o in packet_record.get("source_observations", []) if o.get("source_url")))
                expected_dates = list(dict.fromkeys(o.get("observed_on") for o in packet_record.get("source_observations", []) if o.get("observed_on")))
                if record.get("source_evidence_urls") != expected_urls:
                    errors.append(f"{task_id}: source URL register differs from packet observations")
                if record.get("source_observed_on") != expected_dates:
                    errors.append(f"{task_id}: source observation dates differ from packet observations")
            dimensions = ai_review.get("dimensions", {})
            if set(dimensions) != set(DIMENSIONS):
                errors.append(f"{task_id}: AI review dimensions incomplete")
            for dimension in DIMENSIONS:
                detail = dimensions.get(dimension, {})
                if not isinstance(detail, dict) or not isinstance(detail.get("finding"), str) or not detail["finding"].strip():
                    errors.append(f"{task_id}: missing AI finding for {dimension}")
                elif detail.get("status") in ("APPROVED", "INDEPENDENTLY_APPROVED", "HUMAN_APPROVED"):
                    errors.append(f"{task_id}: AI must not write an approval status")
                elif status == "AI_REVIEWED_PASS" and detail.get("status") in BLOCKING_PASS_STATUSES:
                    errors.append(f"{task_id}: AI pass cannot contain unresolved {dimension} status {detail.get('status')}")
            if not isinstance(ai_review.get("limitations"), list) or not ai_review["limitations"]:
                errors.append(f"{task_id}: AI limitations must be explicit")
            if not isinstance(ai_review.get("editorial_recommendation"), str) or not ai_review["editorial_recommendation"].strip():
                errors.append(f"{task_id}: editorial recommendation missing")
            observations = ai_review.get("source_observations", [])
            if not observations or any(not str(o.get("source_url","")).startswith("https://") for o in observations):
                errors.append(f"{task_id}: AI review source observations missing/invalid")
        else:
            pending_counts[task.get("level")] += 1
            if status != "PENDING_AI_REVIEW" or ai_review is not None:
                errors.append(f"{task_id}: unreviewed row must remain PENDING_AI_REVIEW with null review")
        if not isinstance(record.get("source_observed_on"), list):
            errors.append(f"{task_id}: source_observed_on must be an array")

    for level in LEVELS:
        if actual_counts[level] != 200 or task_counts[level] != 200:
            errors.append(f"{level}: expected 200 shortlist entries and tasks")
    expected_counts = register.get("counts_by_level", {})
    for level in LEVELS:
        expected = {"total":200,"ai_reviewed":reviewed_counts[level],"pending":pending_counts[level],"hold":hold_counts[level],"pass":pass_counts[level]}
        if expected_counts.get(level) != expected:
            errors.append(f"{level}: AI review counts do not match register rows")
    summary = register.get("summary", {})
    total_reviewed = sum(reviewed_counts.values())
    total_pending = sum(pending_counts.values())
    total_holds = sum(hold_counts.values())
    total_passes = sum(pass_counts.values())
    expected_summary = {"total":1000,"ai_reviewed":total_reviewed,"pending_ai_review":total_pending,
                        "ai_reviewed_hold":total_holds,"ai_reviewed_pass":total_passes,"release_eligible":0}
    if summary != expected_summary:
        errors.append("AI register summary counts mismatch")
    if set(reviewed_counts) - {"A1", "A2", "B1", "B2", "C1"}:
        errors.append("AI-reviewed rows may only come from registered A1, A2, B1, B2 and C1 source packets")
    if register.get("policy", {}).get("release_requires_all_1000_ai_reviewed_and_all_holds_resolved") is not True:
        errors.append("AI release policy must require complete coverage and resolved holds")
    return errors

def main() -> int:
    shortlist = read(SHORTLIST_PATH)
    tasks = read(TASKS_PATH)
    source_register = read(SOURCE_REGISTER_PATH)
    packet = read(PACKET_PATH)
    a1_packet = read(A1_PACKET_PATH)
    a2_packet = read(A2_PACKET_PATH)
    b1_packet = read(B1_PACKET_PATH)
    c1_packet = read(C1_PACKET_PATH)
    c1_next_packet = read(C1_NEXT_PACKET_PATH)
    c1_third_packet = read(C1_THIRD_PACKET_PATH)
    c1_fourth_packet = read(C1_FOURTH_PACKET_PATH)
    b1_early_packet = read(B1_EARLY_PACKET_PATH)
    a1_home_nouns_packet = read(A1_HOME_NOUNS_PACKET_PATH)
    register = read(REGISTER_PATH)
    errors = validate_data(shortlist, tasks, source_register, packet, register, a1_packet, a2_packet, b1_packet, c1_packet, c1_next_packet, c1_third_packet, c1_fourth_packet, b1_early_packet, a1_home_nouns_packet)
    expected_hashes = {
        "shortlist_blob_sha": (SHORTLIST_PATH, register.get("frozen_inputs", {}).get("shortlist_blob_sha")),
        "review_tasks_blob_sha": (TASKS_PATH, register.get("frozen_inputs", {}).get("review_tasks_blob_sha")),
        "source_register_blob_sha": (SOURCE_REGISTER_PATH, register.get("frozen_inputs", {}).get("source_register_blob_sha")),
        "b2_third_tranche_packet_blob_sha": (PACKET_PATH, register.get("frozen_inputs", {}).get("b2_third_tranche_packet_blob_sha")),
        "a1_common_verb_packet_blob_sha": (A1_PACKET_PATH, register.get("frozen_inputs", {}).get("a1_common_verb_packet_blob_sha")),
        "a1_home_nouns_packet_blob_sha": (A1_HOME_NOUNS_PACKET_PATH, register.get("frozen_inputs", {}).get("a1_home_nouns_packet_blob_sha")),
        "a2_cross_publisher_packet_blob_sha": (A2_PACKET_PATH, register.get("frozen_inputs", {}).get("a2_cross_publisher_packet_blob_sha")),
        "b1_next_tranche_packet_blob_sha": (B1_PACKET_PATH, register.get("frozen_inputs", {}).get("b1_next_tranche_packet_blob_sha")),
        "c1_cross_publisher_packet_blob_sha": (C1_PACKET_PATH, register.get("frozen_inputs", {}).get("c1_cross_publisher_packet_blob_sha")),
        "c1_next_tranche_packet_blob_sha": (C1_NEXT_PACKET_PATH, register.get("frozen_inputs", {}).get("c1_next_tranche_packet_blob_sha")),
        "c1_third_tranche_packet_blob_sha": (C1_THIRD_PACKET_PATH, register.get("frozen_inputs", {}).get("c1_third_tranche_packet_blob_sha")),
        "c1_fourth_tranche_packet_blob_sha": (C1_FOURTH_PACKET_PATH, register.get("frozen_inputs", {}).get("c1_fourth_tranche_packet_blob_sha")),
        "b1_early_tranche_packet_blob_sha": (B1_EARLY_PACKET_PATH, register.get("frozen_inputs", {}).get("b1_early_tranche_packet_blob_sha"))
    }
    for label, (path, expected) in expected_hashes.items():
        if git_blob_sha(path) != expected:
            errors.append(f"{label}: frozen input Git blob SHA mismatch")
    if errors:
        for error in errors:
            print("FAIL:", error)
        return 1
    summary = register.get("summary", {})
    print(f"PASS: 1,000 rows are bound to the frozen CEFR-1000 shortlist/tasks; {summary.get('ai_reviewed', 0)} source-packet-bound AI assessments ({summary.get('ai_reviewed_hold', 0)} HOLD, {summary.get('ai_reviewed_pass', 0)} PASS); {summary.get('pending_ai_review', 0)} pending; no human or release approvals were written.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
