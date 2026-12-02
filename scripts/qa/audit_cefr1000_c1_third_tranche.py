#!/usr/bin/env python3
"""Fail-closed source, exact-sense and no-approval audit for the C1 third tranche."""
from __future__ import annotations
import sys
from pathlib import Path
from typing import Any
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "qa"))
from validate_cefr1000_ai_review_register import SHORTLIST_PATH, TASKS_PATH, REGISTER_PATH, git_blob_sha, read
PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-02-C1-THIRD-TRANCHE-EXACT-SENSE-TRIAGE.json"
PACKET_TASKS_SHA = "2a4a098a23910ebdf56d1507fe69e5d822848477"
CURRENT_TASKS_SHA = "b69eb17ce4bef363c774024439c2e2f928e68500"
DATE = "2026-12-02"
EXPECTED = {
    "functional": ("CEFR1000-C1-0811", "B2"),
    "divine": ("CEFR1000-C1-0812", None),
    "municipal": ("CEFR1000-C1-0813", "C1"),
    "naval": ("CEFR1000-C1-0814", "C2"),
    "neutral": ("CEFR1000-C1-0815", "C1"),
    "popularity": ("CEFR1000-C1-0816", "B2"),
    "sacred": ("CEFR1000-C1-0817", "C1"),
    "spy": ("CEFR1000-C1-0818", "B1"),
    "noble": ("CEFR1000-C1-0819", "C1"),
    "suspension": ("CEFR1000-C1-0820", None),
}
DIMENSIONS = {"english_definition","myanmar_meaning","example_sentence","exact_sense_cefr",
              "cross_level_conflict","legacy_wordnet_provenance","named_entity_risk","unsubstantiated_cefr_risk"}

def validate(shortlist: dict[str, Any], tasks: dict[str, Any], packet: dict[str, Any], register: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if packet.get("scope") != "CEFR-1000 ONLY" or packet.get("status") != "AUTHOR_SIDE_RESEARCH_LEADS_ONLY_NOT_INDEPENDENT_VERIFICATION":
        errors.append("packet must remain CEFR-1000 author-side research only")
    if packet.get("created_on") != DATE or packet.get("provenance",{}).get("observed_on") != DATE:
        errors.append("packet observation date mismatch")
    prov = packet.get("provenance",{})
    if prov.get("author_side_only") is not True or prov.get("independent_reviewer") is not None or prov.get("independent_signoff") is not False:
        errors.append("packet cannot claim independent review/signoff")
    required_limitations = (
        "Historical WordNet release/synset mapping and original shortlist lineage are not recovered.",
        "Named-entity and homonym screening is surface-level only, not exhaustive.",
        "No independent human review, Burmese signoff, audio listening, physical iPhone Safari testing or release approval is claimed.",
    )
    limitations = packet.get("limitations")
    if not isinstance(limitations, list) or any(item not in limitations for item in required_limitations):
        errors.append("packet must explicitly retain WordNet, named-entity and non-independent review limitations")
    frozen = packet.get("frozen_inputs",{})
    if frozen.get("shortlist_blob_sha") != git_blob_sha(SHORTLIST_PATH) or frozen.get("review_tasks_blob_sha") != PACKET_TASKS_SHA or git_blob_sha(TASKS_PATH) != CURRENT_TASKS_SHA:
        errors.append("frozen shortlist/review-task blob SHA mismatch")
    if frozen.get("source_blob_sha") != "b04dd85db5cfae131c25aa4c73109778991b6fdc":
        errors.append("C1 starter-source blob SHA mismatch")
    if len(packet.get("records",[])) != 10 or {r.get("headword") for r in packet.get("records",[])} != set(EXPECTED):
        errors.append("packet must contain exactly the ten expected C1 third-tranche headwords")
    if len(shortlist.get("entries",[])) != 1000 or len(tasks.get("tasks",[])) != 1000:
        errors.append("canonical shortlist and review tasks must remain 1,000 rows")
    shortlist_by_key = {(r.get("level"),r.get("word"),r.get("part_of_speech"),r.get("source_path"),r.get("source_index"),r.get("source_blob_sha")):r for r in shortlist.get("entries",[])}
    task_by_id = {r.get("task_id"):r for r in tasks.get("tasks",[])}
    register_by_id = {r.get("task_id"):r for r in register.get("entries",[])}
    packet_sha = git_blob_sha(PACKET_PATH)
    seen = set()
    for row in packet.get("records",[]):
        word = row.get("headword")
        expected_id, expected_cam = EXPECTED.get(word,(None,None))
        task_id = row.get("task_id")
        if task_id != expected_id or task_id in seen:
            errors.append(f"{word}: unexpected or duplicate task ID")
        seen.add(task_id)
        source = row.get("shortlist_source",{})
        key = ("C1",word,row.get("part_of_speech"),source.get("source_path"),source.get("source_index"),source.get("source_blob_sha"))
        canonical = shortlist_by_key.get(key)
        if canonical is None:
            errors.append(f"{word}: frozen shortlist row missing")
            continue
        snapshot = {"english_definition":canonical.get("english_definition"),"burmese_meaning":canonical.get("burmese_meaning"),"example_sentence":canonical.get("example_sentence")}
        if row.get("shortlist_snapshot") != snapshot:
            errors.append(f"{word}: shortlist snapshot mismatch")
        if canonical.get("editorial_hold") is not True or canonical.get("release_approved") is not False:
            errors.append(f"{word}: canonical hold/release flags changed")
        for field in ("reviewed_english","reviewed_burmese","reviewed_example","reviewed_level","reviewed_pronunciation"):
            if canonical.get(field) is not False:
                errors.append(f"{word}: canonical {field} must remain false")
        task = task_by_id.get(task_id,{})
        if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False or task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None:
            errors.append(f"{word}: independent review task must remain pending and unsigned")
        for field in ("english_definition_review","myanmar_meaning_review","original_example_review","exact_sense_cefr_review","pronunciation_review","named_entity_review","legacy_wordnet_provenance_review","cross_level_conflict_review","unsubstantiated_cefr_risk_review"):
            if task.get(field) != "PENDING":
                errors.append(f"{word}: canonical {field} must remain PENDING")
        observations = row.get("source_observations",[])
        if len(observations) != 2:
            errors.append(f"{word}: exactly Cambridge and Oxford observations required")
            continue
        cam = next((o for o in observations if o.get("publisher") == "Cambridge University Press"),None)
        ox = next((o for o in observations if o.get("publisher") == "Oxford University Press"),None)
        if cam is None or ox is None:
            errors.append(f"{word}: publisher pair missing")
            continue
        if cam.get("cefr_label") != expected_cam or cam.get("label_scope") != ("EXACT_SENSE_CEFR" if expected_cam else "NO_CEFR_LABEL_CAPTURED_IN_EXTRACT"):
            errors.append(f"{word}: Cambridge exact-sense label/scope mismatch")
        if ox.get("cefr_label") is not None or ox.get("label_scope") != "TOPIC_TAGS_NOT_CEFR_OR_NO_WORDLIST_MARKER_CAPTURED":
            errors.append(f"{word}: Oxford topic tags must never be represented as CEFR labels")
        if any(not str(o.get("source_url","")).startswith("https://") or o.get("observed_on") != DATE or o.get("independent_review") is not False for o in observations):
            errors.append(f"{word}: invalid source URL/date/independence boundary")
        if any(o.get("capture_method") != "OFFICIAL_SEARCH_RESULT_EXTRACT" or o.get("direct_page_access") != "NOT_CONFIRMED_DIRECT_PAGE_OPEN" for o in observations):
            errors.append(f"{word}: source capture limitations must be explicit")
        ai = register_by_id.get(task_id,{})
        if ai.get("ai_review_status") != "AI_REVIEWED_HOLD" or not isinstance(ai.get("ai_review"),dict):
            errors.append(f"{word}: AI register row must be AI_REVIEWED_HOLD")
            continue
        review = ai["ai_review"]
        if review.get("overall_verdict") != "HOLD" or review.get("source_packet_path") != PACKET_PATH.relative_to(ROOT).as_posix() or review.get("source_packet_blob_sha") != packet_sha:
            errors.append(f"{word}: AI review packet binding/verdict mismatch")
        if review.get("source_observations") != observations:
            errors.append(f"{word}: AI source observations differ from frozen packet")
        if set(review.get("dimensions",{})) != DIMENSIONS:
            errors.append(f"{word}: AI review dimensions incomplete")
        for field in ("independent_review","human_signoff","approval","release_eligible"):
            if review.get(field) is not False:
                errors.append(f"{word}: AI assessment must keep {field}=false")
        if ai.get("source_evidence_urls") != list(dict.fromkeys(o.get("source_url") for o in observations)):
            errors.append(f"{word}: AI source URL list differs from packet")
        if ai.get("source_observed_on") != [DATE]:
            errors.append(f"{word}: AI source dates differ from packet")
    if register.get("frozen_inputs",{}).get("c1_third_tranche_packet_path") != PACKET_PATH.relative_to(ROOT).as_posix():
        errors.append("AI register frozen C1 third-tranche path mismatch")
    if register.get("frozen_inputs",{}).get("c1_third_tranche_packet_blob_sha") != packet_sha:
        errors.append("AI register frozen C1 third-tranche SHA mismatch")
    if register.get("counts_by_level",{}).get("C1") != {"total":200,"ai_reviewed":40,"pending":160,"hold":40,"pass":0}:
        errors.append("C1 AI register counts mismatch")
    if register.get("summary") != {"total":1000,"ai_reviewed":105,"pending_ai_review":895,"ai_reviewed_hold":105,"ai_reviewed_pass":0,"release_eligible":0}:
        errors.append("AI register summary counts mismatch")
    if packet.get("counts",{}).get("records") != 10 or packet.get("counts",{}).get("independent_approvals") != 0:
        errors.append("packet counts/approval boundary mismatch")
    return errors

def main() -> int:
    errors = validate(read(SHORTLIST_PATH),read(TASKS_PATH),read(PACKET_PATH),read(REGISTER_PATH))
    if errors:
        for error in errors: print("FAIL:",error)
        return 1
    print("PASS: ten C1 third-tranche rows are source-bound, Cambridge labels are sense-scoped, Oxford topic tags are not CEFR labels, all ten AI rows remain HOLD, and no human/release approvals were written.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
