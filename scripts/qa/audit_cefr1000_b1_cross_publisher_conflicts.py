#!/usr/bin/env python3
"""Fail-closed provenance and approval-boundary audit for the B1 cross-publisher tranche."""
from __future__ import annotations
import hashlib, json, sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
SHORTLIST_PATH = ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH = ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-02-B1-CROSS-PUBLISHER-LEVEL-AND-SENSE-CONFLICTS.json"
SOURCE_PATH = ROOT / "draft/A2-C1-EDITORIAL-STARTER.json"
SHORTLIST_SHA = "475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA = "2a4a098a23910ebdf56d1507fe69e5d822848477"  # packet-era snapshot
CURRENT_TASKS_SHA = "b69eb17ce4bef363c774024439c2e2f928e68500"
SOURCE_SHA = "b04dd85db5cfae131c25aa4c73109778991b6fdc"
SOURCE_AUDIT_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-11-28-SOURCE-PROVENANCE-GAP-AUDIT.md"
SOURCE_AUDIT_SHA = "3ea7daa91d56378c9dfb57be4e7a8a26a6a3161a"
OBSERVED = "2026-12-02"
PDF_URL = "https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/The_Oxford_3000_by_CEFR_level.pdf"
OXFORD_LIST_URL = "https://www.oxfordlearnersdictionaries.com/wordlists/oxford3000-5000"
TASK_REVIEW_FIELDS = (
    "english_definition_review", "myanmar_meaning_review", "original_example_review",
    "exact_sense_cefr_review", "pronunciation_review", "named_entity_review",
    "legacy_wordnet_provenance_review", "cross_level_conflict_review",
    "unsubstantiated_cefr_risk_review",
)
SHORTLIST_FLAGS = (
    "reviewed_english", "reviewed_burmese", "reviewed_example",
    "reviewed_level", "reviewed_pronunciation", "release_approved",
)
EXPECTED = {
    "direction": ("CEFR1000-B1-0401","noun","B1","A2",1141,4,"A2","https://dictionary.cambridge.org/dictionary/english/direction"),
    "independent": ("CEFR1000-B1-0402","adjective","B2","A2",1313,5,"A2","https://dictionary.cambridge.org/dictionary/learner-english/independent"),
    "weekend": ("CEFR1000-B1-0403","noun","A1","A1",879,3,None,"https://dictionary.cambridge.org/dictionary/english/weekend"),
    "wonder": ("CEFR1000-B1-0404","verb","B1","B2",2611,9,"B1","https://dictionary.cambridge.org/dictionary/english/wonder"),
    "cash": ("CEFR1000-B1-0405","noun","A2","A2",1041,4,"A2","https://dictionary.cambridge.org/dictionary/english/cash"),
    "clearly": ("CEFR1000-B1-0406","adverb","A2","A2",1063,4,None,"https://dictionary.cambridge.org/us/dictionary/learner-english/clearly"),
    "effort": ("CEFR1000-B1-0407","noun","B1","B1",2028,7,None,"https://dictionary.cambridge.org/dictionary/english/effort"),
    "imagine": ("CEFR1000-B1-0408","verb","B1","A1",396,2,"A1","https://dictionary.cambridge.org/dictionary/english/imagine"),
    "impact": ("CEFR1000-B1-0409","noun","B2","B1",2157,8,"B1","https://dictionary.cambridge.org/dictionary/english/impact"),
    "cancer": ("CEFR1000-B1-0410","noun","B1","B2",2680,10,"B2","https://dictionary.cambridge.org/dictionary/english/cancer"),
}

def read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"{path.name} must contain a JSON object")
    return value

def git_blob_sha(path: Path) -> str:
    raw = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + bytes([0]) + raw).hexdigest()

def validate_data(shortlist: dict[str, Any], tasks: dict[str, Any], packet: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if packet.get("scope") != "CEFR-1000 ONLY":
        errors.append("packet scope mismatch")
    if packet.get("status") != "AUTHOR_SIDE_RESEARCH_LEADS_ONLY_NOT_INDEPENDENT_VERIFICATION":
        errors.append("packet status must remain author-side only")
    if packet.get("created_on") != OBSERVED or packet.get("provenance",{}).get("observed_on") != OBSERVED:
        errors.append("observation date mismatch")
    frozen = packet.get("frozen_inputs",{})
    if frozen.get("shortlist_blob_sha") != SHORTLIST_SHA or git_blob_sha(SHORTLIST_PATH) != SHORTLIST_SHA:
        errors.append("shortlist blob pin mismatch")
    if frozen.get("review_tasks_blob_sha") != TASKS_SHA or git_blob_sha(TASKS_PATH) != CURRENT_TASKS_SHA:
        errors.append("review-task blob pin mismatch")
    if frozen.get("source_blob_sha") != SOURCE_SHA or git_blob_sha(SOURCE_PATH) != SOURCE_SHA:
        errors.append("original editorial starter blob pin mismatch")
    prov = packet.get("provenance",{})
    if prov.get("independent_reviewer") is not None or prov.get("independent_signoff") is not False or prov.get("author_side_only") is not True:
        errors.append("packet must not claim independent review or signoff")

    if len(shortlist.get("entries",[])) != 1000 or len(tasks.get("tasks",[])) != 1000:
        errors.append("canonical shortlist and review-task inventories must each remain 1,000")
    if shortlist.get("counts_by_level") != {"A1":200,"A2":200,"B1":200,"B2":200,"C1":200}:
        errors.append("shortlist level counts changed")
    if tasks.get("counts_by_level") != {"A1":200,"A2":200,"B1":200,"B2":200,"C1":200}:
        errors.append("review-task level counts changed")

    entry_by_key = {(e.get("level"),e.get("word"),e.get("part_of_speech"),e.get("source_path"),e.get("source_index"),e.get("source_blob_sha")):e for e in shortlist.get("entries",[]) if isinstance(e,dict)}
    task_by_id = {t.get("task_id"):t for t in tasks.get("tasks",[]) if isinstance(t,dict)}
    records = packet.get("records",[])
    if len(records) != len(EXPECTED):
        errors.append(f"expected ten B1 records, got {len(records)}")
    seen_words: set[str] = set()
    seen_tasks: set[str] = set()
    challenged = 0
    cross_publisher = 0
    version_conflict = 0
    aligned = 0
    all_packet_urls: set[str] = set()

    for rec in records:
        word = rec.get("headword")
        if word in seen_words or rec.get("task_id") in seen_tasks:
            errors.append(f"duplicate record/task: {word}")
        seen_words.add(word)
        seen_tasks.add(rec.get("task_id"))
        exp = EXPECTED.get(word)
        if exp is None:
            errors.append(f"unexpected B1 headword: {word}")
            continue
        task_id,pos,cam_label,pdf_label,pdf_line,pdf_page,dynamic_label,cam_url = exp
        if (rec.get("task_id"),rec.get("part_of_speech")) != (task_id,pos):
            errors.append(f"{word}: task/POS binding mismatch")
        if rec.get("candidate_level") != "B1" or rec.get("source_observed_on") != OBSERVED:
            errors.append(f"{word}: candidate level or observation date mismatch")
        if rec.get("provenance") != "AUTHOR_SIDE_CAMBRIDGE_SEARCH_INDEX_AND_OXFORD_WORDLIST_RESEARCH_ONLY":
            errors.append(f"{word}: provenance label mismatch")
        if rec.get("independent_review_status") != "NOT_REVIEWED" or rec.get("independent_reviewer") is not None or rec.get("independent_signoff") is not False:
            errors.append(f"{word}: fabricated independent review identity/signoff")
        if rec.get("editorial_hold") is not True or rec.get("release_approval") is not False:
            errors.append(f"{word}: editorial hold/approval boundary changed")

        src = rec.get("shortlist_source",{})
        entry = entry_by_key.get(("B1",word,pos,src.get("source_path"),src.get("source_index"),src.get("source_blob_sha")))
        if entry is None:
            errors.append(f"{word}: frozen shortlist pointer does not resolve")
        else:
            if src.get("source_blob_sha") != SOURCE_SHA:
                errors.append(f"{word}: starter source SHA mismatch")
            if rec.get("shortlist_sense") != entry.get("english_definition"):
                errors.append(f"{word}: English definition snapshot mismatch")
            if rec.get("shortlist_myanmar_meaning") != entry.get("burmese_meaning"):
                errors.append(f"{word}: Myanmar meaning snapshot mismatch")
            if rec.get("shortlist_example") != entry.get("example_sentence"):
                errors.append(f"{word}: example snapshot mismatch")
            if entry.get("editorial_hold") is not True or any(entry.get(flag) is not False for flag in SHORTLIST_FLAGS):
                errors.append(f"{word}: shortlist approval/hold flags changed")

        task = task_by_id.get(task_id)
        if task is None:
            errors.append(f"{word}: independent review task missing")
        else:
            if task.get("headword") != word or task.get("level") != "B1" or task.get("part_of_speech") != pos:
                errors.append(f"{word}: task headword/level/POS mismatch")
            if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False:
                errors.append(f"{word}: task is not pending/unapproved")
            if task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None or task.get("reviewer_assigned") is not None:
                errors.append(f"{word}: reviewer identity/assignment/signature must remain absent")
            for field in TASK_REVIEW_FIELDS:
                if task.get(field) != "PENDING":
                    errors.append(f"{word}: task review field {field} is not pending")
            for field in ("source_path","source_index","source_blob_sha"):
                if task.get(field) != src.get(field):
                    errors.append(f"{word}: task {field} pointer mismatch")

        observations = rec.get("source_observations",[])
        cam = next((o for o in observations if o.get("publisher") == "Cambridge University Press"),None)
        pdf = next((o for o in observations if o.get("resource") == "The Oxford 3000 by CEFR level static PDF"),None)
        dynamic = next((o for o in observations if o.get("resource") == "Oxford 3000 and 5000 current online wordlist search-index extract"),None)
        if not cam or cam.get("source_url") != cam_url or cam.get("cefr_label") != cam_label:
            errors.append(f"{word}: Cambridge exact-sense source/label mismatch")
        elif cam.get("direct_page_access") != "HTTP_403_FORBIDDEN":
            errors.append(f"{word}: Cambridge direct-access limitation was altered")
        if not pdf or pdf.get("source_url") != PDF_URL or pdf.get("cefr_label") != pdf_label:
            errors.append(f"{word}: Oxford static PDF source/label mismatch")
        elif (pdf.get("direct_page_access") != "CONFIRMED" or pdf.get("pdf_line") != pdf_line or
              pdf.get("pdf_page") != pdf_page or pdf.get("cefr_section") != pdf_label or
              pdf.get("sense_alignment") != "HEADWORD_POS_ONLY_NOT_EXACT_SENSE"):
            errors.append(f"{word}: Oxford PDF line/page/scope provenance mismatch")
        if dynamic_label is None:
            if dynamic is not None:
                errors.append(f"{word}: unexpected current Oxford online-list observation")
        else:
            if not dynamic or dynamic.get("source_url") != OXFORD_LIST_URL or dynamic.get("cefr_label") != dynamic_label:
                errors.append(f"{word}: current Oxford online-list observation missing or altered")
            elif dynamic.get("direct_page_access") != "HTTP_403_FORBIDDEN":
                errors.append(f"{word}: Oxford online-list access limitation was altered")

        urls = rec.get("source_urls",[])
        if len(urls) != len(set(urls)) or set(urls) != {o.get("source_url") for o in observations}:
            errors.append(f"{word}: source URL list does not exactly match observations")
        all_packet_urls.update(urls)
        assessment = rec.get("editorial_assessment","")
        if assessment.startswith("CHALLENGED_") or assessment.startswith("CROSS_PUBLISHER_") or assessment.startswith("CAMBRIDGE_B") or assessment.startswith("CAMBRIDGE_B1_"):
            challenged += 1
        if assessment.startswith("CROSS_PUBLISHER_") or "VS_OXFORD" in assessment:
            cross_publisher += 1
        if assessment.startswith("OXFORD_VERSION_DISAGREEMENT"):
            version_conflict += 1
        if assessment.startswith("B1_ALIGNMENT"):
            aligned += 1

    if seen_words != set(EXPECTED):
        errors.append("B1 headword set does not match frozen expected set")
    counts = packet.get("counts",{})
    if counts.get("records") != 10 or counts.get("challenged_b1_lane_entries") != 8 or counts.get("cross_publisher_level_disagreements") != 5 or counts.get("oxford_static_vs_current_online_version_disagreements") != 1 or counts.get("clear_b1_alignment") != 1 or counts.get("independent_approvals") != 0:
        errors.append("research count metadata mismatch")
    if counts.get("unique_packet_source_urls") != len(all_packet_urls):
        errors.append("unique packet URL count mismatch")
    prior = packet.get("prior_global_source_audit",{})
    if (prior.get("path") != "draft/CEFR-1000-EVIDENCE-2026-11-28-SOURCE-PROVENANCE-GAP-AUDIT.md" or
        prior.get("blob_sha") != SOURCE_AUDIT_SHA or git_blob_sha(SOURCE_AUDIT_PATH) != SOURCE_AUDIT_SHA or
        prior.get("observed_on") != "2026-11-28"):
        errors.append("prior global source-provenance audit path/SHA/date mismatch")
    source_risk = packet.get("source_metadata_risk",{})
    expected_distribution = {
        "DRAFT_PENDING_INDEPENDENT_REVIEW":200,
        "AI_ASSISTED_DRAFT_PENDING_INDEPENDENT_REVIEW":704,
        "SOURCE_RECOVERY_FIRST_PASS_PENDING_DEDUP_AND_INDEPENDENT_REVIEW":74,
        "FIRST_PASS_UNVERIFIED_REQUIRES_INDEPENDENT_EVIDENCE":7,
        "FIRST_PASS_UNVERIFIED_PENDING_CROSS_CORPUS_TRIAGE":14,
        "REVERSIBLE_QUARANTINE_LEVEL_UNSUPPORTED":1,
    }
    if (source_risk.get("prior_audit_observed_on") != "2026-11-28" or
        source_risk.get("original_entries") != 1000 or
        source_risk.get("exact_sense_cefr_labels_in_original_source_metadata") != 0 or
        source_risk.get("a1_generic_oxford_info_url_only") != 200 or
        source_risk.get("a2_c1_source_level_english_burmese_fields_empty") != 800 or
        source_risk.get("review_tasks_empty_source_evidence_urls_as_of_2026_11_28") != 1000 or
        source_risk.get("original_source_status_distribution") != expected_distribution or
        sum(source_risk.get("original_source_status_distribution",{}).values()) != 1000):
        errors.append("historical original-source CEFR gap/status distribution mismatch")
    wordnet = packet.get("legacy_wordnet_context",{})
    prior_wordnet = wordnet.get("prior_surface_audit",{})
    if (wordnet.get("status") != "UNRESOLVED_NO_HEADWORD_SYNSET_MAPPING_PERFORMED" or
        wordnet.get("headword_synset_mapping_performed") is not False or
        wordnet.get("independent_review_status") != "NOT_REVIEWED" or
        prior_wordnet.get("blob_sha") != SOURCE_AUDIT_SHA or
        prior_wordnet.get("shortlist_wordnet_marker_found") is not False or
        prior_wordnet.get("original_source_wordnet_marker_found") is not False or
        prior_wordnet.get("source_paths_pointing_to_wordnet_file") != 0 or
        prior_wordnet.get("full_historical_lineage_verified") is not False):
        errors.append("historical WordNet surface finding must remain scoped and unresolved")
    entity = packet.get("named_entity_screen",{})
    prior_entity = entity.get("prior_surface_audit",{})
    if (entity.get("completed") is not False or
        entity.get("status") != "TARGETED_COLLISION_NOTES_ONLY_FULL_SCREEN_PENDING" or
        prior_entity.get("blob_sha") != SOURCE_AUDIT_SHA or
        prior_entity.get("selected_headwords_unique_after_nfc_casefold") is not True or
        prior_entity.get("proper_noun_pos_count") != 0 or
        prior_entity.get("full_named_entity_screen_completed") is not False or
        prior_entity.get("common_proper_homograph_review_complete") is not False):
        errors.append("named-entity surface heuristic must not be presented as a completed screen")
    boundary = packet.get("decision_boundary",{})
    if boundary.get("canonical_shortlist_modified") is not False or boundary.get("provisional_levels_changed") is not False or boundary.get("review_status_changed") is not False or boundary.get("reviewer_identity_added") is not False or boundary.get("reviewer_signature_added") is not False or boundary.get("approvals_added") != 0 or boundary.get("editorial_holds_removed") != 0:
        errors.append("decision boundary must preserve all holds and zero approvals")
    return errors

def main() -> int:
    errors = validate_data(read_json(SHORTLIST_PATH),read_json(TASKS_PATH),read_json(PACKET_PATH))
    print(json.dumps({"audit":"B1_CROSS_PUBLISHER_RESEARCH_INTEGRITY","errors":errors,"records":10,"independent_approvals":0},ensure_ascii=False,indent=2))
    return 1 if errors else 0

if __name__ == "__main__":
    raise SystemExit(main())
