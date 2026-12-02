#!/usr/bin/env python3
"""Fail-closed integrity audit for the 2 Dec 2026 A2 noun/function-word research packet.

This validates frozen inputs, provenance, exact-sense observations and editorial holds.
It never edits shortlist/tasks, performs independent review, or promotes a CEFR level.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
SHORTLIST = "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS = "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
PACKET = "draft/CEFR-1000-EVIDENCE-2026-12-02-A2-NOUN-FUNCTION-WORD-EXACT-SENSE-TRIAGE.json"
EXPECTED_SHORTLIST_BLOB = "475e68ae17ab97bd937e73e5ce4794e0dcd76551"
EXPECTED_TASKS_BLOB = "b69eb17ce4bef363c774024439c2e2f928e68500"  # current frozen review-task manifest
CURRENT_TASKS_BLOB = "b69eb17ce4bef363c774024439c2e2f928e68500"
EXPECTED_PACKET_BLOB = "8d496a852762d5c927cede3f49dafc1a5154d7b0"
OXFORD_URL = "https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/The_Oxford_3000_by_CEFR_level.pdf"
EXPECTED = {
    "season": ("CEFR1000-A2-0228", "noun", "B1", "A2", 1604, True),
    "important": ("CEFR1000-A2-0241", "adjective", "A1", "A1", 397, False),
    "price": ("CEFR1000-A2-0302", "noun", "A2", "A1", 630, True),
    "account": ("CEFR1000-A2-0303", "noun", "B1", "A2", 1802, True),
    "clear": ("CEFR1000-A2-0306", "adjective", "A2", "A2", 1062, False),
    "contact": ("CEFR1000-A2-0309", "verb", "A2", "B1", 1952, True),
    "plan": ("CEFR1000-A2-0297", "noun", "A2", "A1", 607, True),
    "cost": ("CEFR1000-A2-0307", "noun", "A2", "A1", 174, True),
    "project": ("CEFR1000-A2-0308", "noun", "A2", "A1", 635, True),
    "offer": ("CEFR1000-A2-0310", "verb", "A2", "A2", 1446, False),
}
REVIEW_FIELDS = (
    "english_definition_review", "myanmar_meaning_review",
    "original_example_review", "exact_sense_cefr_review",
    "pronunciation_review", "named_entity_review",
    "legacy_wordnet_provenance_review", "cross_level_conflict_review",
    "unsubstantiated_cefr_risk_review",
)


def load_json(path: Path) -> dict[str, Any]:
    with path.open(encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, dict):
        raise ValueError(f"{path} must contain a JSON object")
    return value


def git_blob_sha(path: Path) -> str:
    data = path.read_bytes()
    header = b"blob " + str(len(data)).encode("ascii") + bytes([0])
    return hashlib.sha1(header + data).hexdigest()


def _record(packet: dict[str, Any], word: str) -> dict[str, Any] | None:
    return next((r for r in packet.get("records", []) if r.get("headword") == word), None)


def _entry(shortlist: dict[str, Any], word: str) -> dict[str, Any] | None:
    return next((e for e in shortlist.get("entries", [])
                 if e.get("level") == "A2" and e.get("word") == word), None)


def _task(tasks: dict[str, Any], task_id: str) -> dict[str, Any] | None:
    return next((t for t in tasks.get("tasks", []) if t.get("task_id") == task_id), None)


def audit_documents(shortlist: dict[str, Any], tasks: dict[str, Any],
                    packet: dict[str, Any], shortlist_blob: str = EXPECTED_SHORTLIST_BLOB,
                    tasks_blob: str = CURRENT_TASKS_BLOB,
                    packet_blob: str = EXPECTED_PACKET_BLOB) -> list[str]:
    errors: list[str] = []
    if packet.get("project_scope") != "USER_APPROVED_1000_TOTAL_A1_C1_NOT_SUPERSEDED_5000":
        errors.append("packet project scope is not the approved 1,000-word A1-C1 scope")
    if packet.get("status") != "AUTHOR_SIDE_RESEARCH_ONLY_NOT_INDEPENDENT_REVIEW_OR_APPROVAL":
        errors.append("packet status must remain author-side research only")
    if packet.get("observed_on") != "2026-12-02":
        errors.append("packet observation date must remain 2026-12-02")
    if packet.get("shortlist_blob_sha") != EXPECTED_SHORTLIST_BLOB or shortlist_blob != EXPECTED_SHORTLIST_BLOB:
        errors.append("shortlist blob SHA does not match the frozen shortlist")
    if packet.get("review_tasks_blob_sha") != EXPECTED_TASKS_BLOB or tasks_blob != CURRENT_TASKS_BLOB:
        errors.append("review-task blob SHA does not match the frozen review-task file")
    if packet_blob != EXPECTED_PACKET_BLOB:
        errors.append("research packet blob SHA does not match the reviewed packet")
    if tasks.get("source_shortlist_blob_sha") != EXPECTED_SHORTLIST_BLOB:
        errors.append("review tasks no longer point to the frozen shortlist blob")
    if packet.get("counts_by_level") != {level: 200 for level in ("A1", "A2", "B1", "B2", "C1")}:
        errors.append("packet must preserve the 200-per-level target")
    if packet.get("independently_approved_by_level") != {level: 0 for level in ("A1", "A2", "B1", "B2", "C1")}:
        errors.append("packet must report zero independent approvals at every level")

    records = packet.get("records")
    if not isinstance(records, list) or len(records) != len(EXPECTED):
        errors.append("packet must contain exactly ten research records")
        records = records if isinstance(records, list) else []
    words = [r.get("headword") for r in records if isinstance(r, dict)]
    if len(words) != len(set(words)):
        errors.append("duplicate headword research record")
    ids = [r.get("task_id") for r in records if isinstance(r, dict)]
    if len(ids) != len(set(ids)):
        errors.append("duplicate canonical task ID in research packet")

    for word, (task_id, pos, cam_level, ox_level, ox_line, disagreement) in EXPECTED.items():
        rec = _record(packet, word)
        if rec is None:
            errors.append(f"missing research record: {word}")
            continue
        if rec.get("task_id") != task_id:
            errors.append(f"{word}: canonical task ID mismatch")
        if rec.get("level") != "A2":
            errors.append(f"{word}: packet must identify the frozen provisional A2 level")
        if rec.get("part_of_speech") != pos:
            errors.append(f"{word}: packet POS mismatch")
        if rec.get("independent_review_status") != "NOT_REVIEWED":
            errors.append(f"{word}: independent review must remain NOT_REVIEWED")
        if rec.get("independent_reviewer") is not None or rec.get("independent_signoff") is not False:
            errors.append(f"{word}: independent reviewer/signoff must remain absent")
        if rec.get("release_approval") is not False:
            errors.append(f"{word}: release approval must remain false")
        if rec.get("cross_publisher_level_disagreement") is not disagreement:
            errors.append(f"{word}: cross-publisher disagreement flag mismatch")
        if not rec.get("example_sense_alignment") or not rec.get("myanmar_editorial_prompt") or not rec.get("example_grammar_editorial_prompt"):
            errors.append(f"{word}: bilingual/example editorial prompts are required")

        snapshot = rec.get("frozen_shortlist", {})
        entry = _entry(shortlist, word)
        if entry is None:
            errors.append(f"{word}: frozen shortlist entry missing")
        else:
            for field in ("english_definition", "burmese_meaning", "source_path", "source_index"):
                if snapshot.get(field) != entry.get(field):
                    errors.append(f"{word}: frozen {field} snapshot mismatch")
            if snapshot.get("example_sentence") != entry.get("example_sentence"):
                errors.append(f"{word}: frozen example snapshot mismatch")
            if entry.get("editorial_hold") is not True:
                errors.append(f"{word}: editorial hold was removed")
            for field in ("reviewed_english", "reviewed_burmese", "reviewed_example",
                          "reviewed_level", "reviewed_pronunciation", "release_approved"):
                if entry.get(field) is not False:
                    errors.append(f"{word}: shortlist {field} must remain false")

        task = _task(tasks, task_id)
        if task is None:
            errors.append(f"{word}: canonical pending review task missing")
        else:
            if task.get("level") != "A2" or task.get("headword") != word or task.get("part_of_speech") != pos:
                errors.append(f"{word}: canonical task linkage mismatch")
            if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW":
                errors.append(f"{word}: task is not pending independent review")
            if task.get("approval") is not False:
                errors.append(f"{word}: task approval must remain false")
            if task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None:
                errors.append(f"{word}: reviewer identity/signature must remain empty")
            if task.get("source_evidence_urls") != [] or task.get("source_observed_on") is not None:
                errors.append(f"{word}: canonical task source fields changed; packet must remain separate")
            for field in REVIEW_FIELDS:
                if task.get(field) != "PENDING":
                    errors.append(f"{word}: task {field} must remain PENDING")

        observations = rec.get("source_observations")
        if not isinstance(observations, list) or len(observations) != 2:
            errors.append(f"{word}: exactly two publisher observations are required")
            continue
        cam, ox = observations
        if cam.get("publisher") != "Cambridge University Press" or "dictionary.cambridge.org" not in str(cam.get("source_url", "")):
            errors.append(f"{word}: Cambridge observation must use an official Cambridge Dictionary URL")
        if cam.get("observed_on") != "2026-12-02" or cam.get("independent_review") is not False:
            errors.append(f"{word}: Cambridge observation date/review provenance invalid")
        if cam.get("capture_method") != "PUBLISHER_OWNED_SEARCH_RESULT_EXTRACT":
            errors.append(f"{word}: Cambridge capture method must remain a search-result extract")
        if cam.get("direct_page_access") != "HTTP_403_FORBIDDEN_ON_DIRECT_OPEN":
            errors.append(f"{word}: Cambridge direct-page access must not be overstated")
        sense_rows = cam.get("sense_level_observations")
        if not isinstance(sense_rows, list) or not any(x.get("cefr_label") == cam_level for x in sense_rows):
            errors.append(f"{word}: Cambridge exact-sense CEFR observation missing or incorrect")
        if ox.get("publisher") != "Oxford University Press" or ox.get("source_url") != OXFORD_URL:
            errors.append(f"{word}: Oxford observation must cite the official CEFR PDF")
        if ox.get("observed_on") != "2026-12-02" or ox.get("direct_page_access") != "PDF_DIRECTLY_OPENED_AND_TEXT_LINES_INSPECTED":
            errors.append(f"{word}: Oxford observation date/direct PDF provenance invalid")
        if ox.get("evidence_scope") != "HEADWORD_POS_WORDLIST_LEVEL_ONLY_NOT_EXACT_SENSE":
            errors.append(f"{word}: Oxford evidence must remain headword/POS-only")
        if ox.get("cefr_label") != ox_level or ox.get("line_reference") != ox_line:
            errors.append(f"{word}: Oxford CEFR label or PDF line reference mismatch")
        if ox.get("section_label") not in ("A1", "A2", "B1"):
            errors.append(f"{word}: Oxford section label missing")

    limitations = packet.get("source_access_limitations", {})
    if "HTTP 403" not in limitations.get("cambridge", ""):
        errors.append("Cambridge direct-page access limitation must be explicit")
    if "directly opened" not in limitations.get("oxford", "").lower():
        errors.append("Oxford direct-PDF inspection provenance must be explicit")
    if packet.get("historical_wordnet", {}).get("synset_mapping_performed") is not False:
        errors.append("historical WordNet mapping must not be claimed")
    if packet.get("named_entity_screen", {}).get("status") != "NOT_A_COMPREHENSIVE_MANUAL_SCREEN":
        errors.append("named-entity screening must not be claimed comprehensive")
    boundary = packet.get("release_boundary", {})
    for field in ("shortlist_modified", "review_tasks_modified", "audio_generated",
                  "audio_listened", "physical_iphone_safari_review", "production_deployment"):
        if boundary.get(field) is not False:
            errors.append(f"release boundary {field} must remain false")
    if boundary.get("editorial_hold") is not True or boundary.get("independent_approvals") != 0:
        errors.append("release boundary must retain editorial hold and zero approvals")
    return errors


def audit(root: Path = ROOT) -> list[str]:
    shortlist_path, tasks_path, packet_path = root / SHORTLIST, root / TASKS, root / PACKET
    shortlist = load_json(shortlist_path)
    tasks = load_json(tasks_path)
    packet = load_json(packet_path)
    return audit_documents(shortlist, tasks, packet,
                           git_blob_sha(shortlist_path), git_blob_sha(tasks_path),
                           git_blob_sha(packet_path))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    errors = audit(args.root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print(f"FAIL: {len(errors)} A2 noun/function-word research integrity errors", file=sys.stderr)
        return 1
    print("PASS: 10 A2 noun/function-word records; frozen shortlist/task blobs; Cambridge/Oxford provenance; exact-sense, bilingual prompts and pending review state intact.")
    print("AUTHOR-SIDE RESEARCH ONLY — no independent review, approval or release readiness is certified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
