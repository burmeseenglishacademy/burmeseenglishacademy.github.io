#!/usr/bin/env python3
"""Fail-closed source, exact-sense and no-approval audit for the C1 fourth tranche."""
from __future__ import annotations
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "qa"))
from validate_cefr1000_ai_review_register import (
    SHORTLIST_PATH, TASKS_PATH, REGISTER_PATH, git_blob_sha, read
)

PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-02-C1-FOURTH-TRANCHE-EXACT-SENSE-TRIAGE.json"
PACKET_TASKS_SHA = "2a4a098a23910ebdf56d1507fe69e5d822848477"
CURRENT_TASKS_SHA = "65eba56ded2367065c69c0aaf7e7a07a5eff2d72"
DATE = "2026-12-02"
ALLOWED_OBSERVATION_DATES = {"2026-11-02", "2026-12-01", "2026-12-02"}
OXFORD_PDF_LINES = {
    "terrorism": (1851, "turn483084view0"),
    "upgrade": (1951, "turn483084view1"),
    "warrant": (2003, "turn483084view2"),
    "legendary": (1072, "turn483084view3"),
    "regulatory": (1530, "turn483084view4"),
    "subsequently": (1773, "turn483084view5"),
    "integration": (1003, "turn483084view6"),
    "integrity": (1004, "turn483084view7"),
}
OXFORD_PDF_OPEN_REF = "turn769929view0"
HISTORICAL_PACKETS = {
    "draft/CEFR-1000-C1-SIX-UPGRADE-LEGALLY-SLAVERY-PERMIT-WARRANT-CENSUS-2026-11-02.json": "485ba9bd42d5f2cee6e5e7353fee0f96ddb9f070",
    "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-RACISM-SPY-TREASURY-TRIAGE.json": "dbe59c40f7a20b760828250896ec01c7c7995777",
    "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-SPY-SACRED-LEGENDARY-POS-SENSE-TRIAGE.json": "7f6920006eff3712ce364f880bfe0f40f48f79d7",
}
EXPECTED = {
    "terrorism": ("CEFR1000-C1-0821", "B2"),
    "treasury": ("CEFR1000-C1-0822", None),
    "upgrade": ("CEFR1000-C1-0823", "B2"),
    "warrant": ("CEFR1000-C1-0824", None),
    "actively": ("CEFR1000-C1-0825", "B2"),
    "legendary": ("CEFR1000-C1-0836", "C1"),
    "regulatory": ("CEFR1000-C1-0837", None),
    "subsequently": ("CEFR1000-C1-0838", "C1"),
    "integration": ("CEFR1000-C1-0839", "C1"),
    "integrity": ("CEFR1000-C1-0840", "C2"),
}
DIMENSIONS = {
    "english_definition", "myanmar_meaning", "example_sentence", "exact_sense_cefr",
    "cross_level_conflict", "legacy_wordnet_provenance", "named_entity_risk",
    "unsubstantiated_cefr_risk",
}
REQUIRED_LIMITATIONS = (
    "Historical WordNet release/synset mapping and original shortlist lineage are not recovered.",
    "Named-entity and homonym screening is surface-level only, not exhaustive.",
    "No independent human review, fluent Myanmar signoff, audio listening, physical iPhone Safari testing or release approval is claimed.",
)

def validate(shortlist: dict[str, Any], tasks: dict[str, Any], packet: dict[str, Any],
             register: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if packet.get("scope") != "CEFR-1000 ONLY" or packet.get("status") != "AUTHOR_SIDE_RESEARCH_LEADS_ONLY_NOT_INDEPENDENT_VERIFICATION":
        errors.append("packet must remain CEFR-1000 author-side research only")
    provenance = packet.get("provenance", {})
    if packet.get("created_on") != DATE or provenance.get("observed_on") != DATE:
        errors.append("packet observation date mismatch")
    if provenance.get("author_side_only") is not True or provenance.get("independent_reviewer") is not None or provenance.get("independent_signoff") is not False:
        errors.append("packet cannot claim independent review/signoff")
    limitations = packet.get("limitations")
    if not isinstance(limitations, list) or any(item not in limitations for item in REQUIRED_LIMITATIONS):
        errors.append("packet must retain WordNet, named-entity and non-independent review limitations")
    frozen = packet.get("frozen_inputs", {})
    if frozen.get("shortlist_blob_sha") != git_blob_sha(SHORTLIST_PATH) or frozen.get("review_tasks_blob_sha") != PACKET_TASKS_SHA or git_blob_sha(TASKS_PATH) != CURRENT_TASKS_SHA:
        errors.append("frozen shortlist/review-task blob SHA mismatch")
    if frozen.get("source_blob_sha") != "b04dd85db5cfae131c25aa4c73109778991b6fdc":
        errors.append("C1 starter source blob SHA mismatch")
    records = packet.get("records", [])
    if len(records) != 10 or {r.get("headword") for r in records} != set(EXPECTED):
        errors.append("packet must contain exactly the ten expected C1 fourth-tranche headwords")
    if len(shortlist.get("entries", [])) != 1000 or len(tasks.get("tasks", [])) != 1000:
        errors.append("canonical shortlist and review tasks must remain 1,000 rows")

    shortlist_by_key = {
        (r.get("level"), r.get("word"), r.get("part_of_speech"), r.get("source_path"), r.get("source_index"), r.get("source_blob_sha")): r
        for r in shortlist.get("entries", [])
    }
    tasks_by_id = {r.get("task_id"): r for r in tasks.get("tasks", [])}
    register_by_id = {r.get("task_id"): r for r in register.get("entries", [])}
    packet_sha = git_blob_sha(PACKET_PATH)
    for historical_path, expected_sha in HISTORICAL_PACKETS.items():
        path_obj = ROOT / historical_path
        if not path_obj.is_file() or git_blob_sha(path_obj) != expected_sha:
            errors.append(f"historical source packet blob mismatch: {historical_path}")
    seen: set[str] = set()
    for row in records:
        word = row.get("headword")
        expected_id, expected_cambridge = EXPECTED.get(word, (None, None))
        task_id = row.get("task_id")
        if task_id != expected_id or task_id in seen:
            errors.append(f"{word}: unexpected or duplicate task ID")
        seen.add(task_id)
        source = row.get("shortlist_source", {})
        key = ("C1", word, row.get("part_of_speech"), source.get("source_path"), source.get("source_index"), source.get("source_blob_sha"))
        canonical = shortlist_by_key.get(key)
        if canonical is None:
            errors.append(f"{word}: frozen shortlist row missing")
            continue
        snapshot = {
            "english_definition": canonical.get("english_definition"),
            "burmese_meaning": canonical.get("burmese_meaning"),
            "example_sentence": canonical.get("example_sentence"),
        }
        if row.get("shortlist_snapshot") != snapshot:
            errors.append(f"{word}: shortlist snapshot mismatch")
        if canonical.get("editorial_hold") is not True or canonical.get("release_approved") is not False:
            errors.append(f"{word}: canonical hold/release flags changed")
        for field in ("reviewed_english", "reviewed_burmese", "reviewed_example", "reviewed_level", "reviewed_pronunciation"):
            if canonical.get(field) is not False:
                errors.append(f"{word}: canonical {field} must remain false")
        task = tasks_by_id.get(task_id, {})
        if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False or task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None:
            errors.append(f"{word}: independent review task must remain pending and unsigned")
        for field in ("english_definition_review", "myanmar_meaning_review", "original_example_review", "exact_sense_cefr_review",
                      "pronunciation_review", "named_entity_review", "legacy_wordnet_provenance_review",
                      "cross_level_conflict_review", "unsubstantiated_cefr_risk_review"):
            if task.get(field) != "PENDING":
                errors.append(f"{word}: canonical {field} must remain PENDING")
        observations = row.get("source_observations", [])
        if not observations:
            errors.append(f"{word}: source observations are missing")
        for obs in observations:
            if not str(obs.get("source_url", "")).startswith("https://") or obs.get("observed_on") not in ALLOWED_OBSERVATION_DATES:
                errors.append(f"{word}: invalid source URL or observation date")
            if obs.get("independent_review") is not False:
                errors.append(f"{word}: source observation cannot claim independent review")
            if obs.get("label_scope", "").endswith("NOT_CEFR") and obs.get("cefr_label") is not None:
                errors.append(f"{word}: Oxford topic tags cannot be converted to CEFR labels")
        pdf_obs = next((o for o in observations if o.get("resource") == "The Oxford 5000 by CEFR level static PDF"), None)
        expected_line = OXFORD_PDF_LINES.get(word)
        if expected_line is not None and (pdf_obs is None or pdf_obs.get("pdf_line") != expected_line[0] or pdf_obs.get("retrieval_ref") != expected_line[1] or pdf_obs.get("direct_open_ref") != OXFORD_PDF_OPEN_REF or pdf_obs.get("direct_page_access") != "CONFIRMED_DIRECT_PDF_OPEN"):
            errors.append(f"{word}: Oxford 5000 PDF line/open provenance mismatch")
        cambridge = next((o for o in observations if o.get("publisher") == "Cambridge University Press"), None)
        if cambridge is None or cambridge.get("cefr_label") != expected_cambridge:
            errors.append(f"{word}: Cambridge exact-sense label mismatch")

        ai = register_by_id.get(task_id, {})
        if ai.get("ai_review_status") != "AI_REVIEWED_HOLD":
            errors.append(f"{word}: AI register row must remain AI_REVIEWED_HOLD")
        review = ai.get("ai_review", {})
        if review.get("source_packet_path") != PACKET_PATH.relative_to(ROOT).as_posix() or review.get("source_packet_blob_sha") != packet_sha:
            errors.append(f"{word}: AI review source packet binding mismatch")
        if review.get("source_observations") != observations:
            errors.append(f"{word}: AI review observations differ from packet")
        if review.get("overall_verdict") != "HOLD":
            errors.append(f"{word}: AI review must remain HOLD")
        for field in ("independent_review", "human_signoff", "approval", "release_eligible"):
            if review.get(field) is not False:
                errors.append(f"{word}: AI review cannot claim {field}")
        if set(review.get("dimensions", {})) != DIMENSIONS:
            errors.append(f"{word}: AI review dimensions are incomplete")
        for dim in DIMENSIONS:
            detail = review.get("dimensions", {}).get(dim, {})
            if not isinstance(detail.get("finding"), str) or not detail.get("finding", "").strip():
                errors.append(f"{word}: missing AI finding for {dim}")
            if detail.get("status") in ("APPROVED", "INDEPENDENTLY_APPROVED", "HUMAN_APPROVED"):
                errors.append(f"{word}: AI must not write approval status")
        expected_urls = list(dict.fromkeys(o.get("source_url") for o in observations if o.get("source_url")))
        expected_dates = list(dict.fromkeys(o.get("observed_on") for o in observations if o.get("observed_on")))
        if ai.get("source_evidence_urls") != expected_urls or ai.get("source_observed_on") != expected_dates:
            errors.append(f"{word}: AI source URL/date register differs from packet")
    if packet.get("counts", {}).get("historical_observations") != 7:
        errors.append("packet historical-observation count mismatch")
    for row in records:
        for obs in row.get("source_observations", []):
            historical_path = obs.get("historical_packet_path")
            if historical_path:
                if HISTORICAL_PACKETS.get(historical_path) != obs.get("historical_packet_blob_sha"):
                    errors.append(f"{row.get('headword')}: historical packet provenance SHA mismatch")
    treasury = next((r for r in records if r.get("headword") == "treasury"), {})
    treasury_obs = treasury.get("source_observations", [])
    if not any(o.get("surface_form") == "the Treasury" for o in treasury_obs):
        errors.append("treasury capitalization/named-institution surface risk is missing")
    if not any(o.get("topic_tags") and "Money C2" in o.get("topic_tags", []) and o.get("cefr_label") is None for o in treasury_obs):
        errors.append("treasury Money C2 topic tag must remain explicitly non-CEFR")
    warrant = next((r for r in records if r.get("headword") == "warrant"), {})
    if not any(o.get("direct_page_access") == "CONFIRMED_DIRECT_PAGE_OPEN" and o.get("line_range_start") == 88 and o.get("cefr_label") is None for o in warrant.get("source_observations", [])):
        errors.append("historical direct Oxford warrant page observation is missing")
    if register.get("summary", {}).get("ai_reviewed") != 105 or register.get("summary", {}).get("pending_ai_review") != 895:
        errors.append("AI register summary must be 105 reviewed and 895 pending")
    if register.get("counts_by_level", {}).get("C1") != {"total": 200, "ai_reviewed": 40, "pending": 160, "hold": 40, "pass": 0}:
        errors.append("C1 AI register count must be 40 reviewed, 40 HOLD, 160 pending")
    frozen_register = register.get("frozen_inputs", {})
    if frozen_register.get("c1_fourth_tranche_packet_path") != PACKET_PATH.relative_to(ROOT).as_posix():
        errors.append("AI register fourth-tranche packet path is not frozen")
    if frozen_register.get("c1_fourth_tranche_packet_blob_sha") != packet_sha:
        errors.append("AI register fourth-tranche packet SHA is not frozen")
    return errors

def main() -> int:
    shortlist = read(ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json")
    tasks = read(ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json")
    packet = read(PACKET_PATH)
    register = read(ROOT / "draft/CEFR-1000-AI-REVIEW-REGISTER.json")
    errors = validate(shortlist, tasks, packet, register)
    if errors:
        for error in errors:
            print("FAIL:", error)
        return 1
    print("PASS: C1 fourth-tranche packet is bound to ten frozen shortlist/task rows; all ten AI assessments remain HOLD; no human approvals were written.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
