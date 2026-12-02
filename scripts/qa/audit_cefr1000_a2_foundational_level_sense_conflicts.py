#!/usr/bin/env python3
"""Fail-closed audit for A2 foundational CEFR-level and exact-sense conflicts."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[2]
SHORTLIST_PATH = ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH = ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-02-A2-FOUNDATIONAL-LEVEL-AND-SENSE-CONFLICTS.json"
SHORTLIST_SHA = "475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA = "2a4a098a23910ebdf56d1507fe69e5d822848477"  # packet-era snapshot
CURRENT_TASKS_SHA = "b69eb17ce4bef363c774024439c2e2f928e68500"
SOURCE_SHA = "b04dd85db5cfae131c25aa4c73109778991b6fdc"
DATE = "2026-12-02"
OXFORD_URL = "https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/The_Oxford_3000_by_CEFR_level.pdf"
ALLOWED_HOSTS = {"dictionary.cambridge.org", "www.oxfordlearnersdictionaries.com"}
EXPECTED = {
    "life": ("CEFR1000-A2-0202", "A1", 2, 444, "life n.", ["A1", "B1", "B2"]),
    "through": ("CEFR1000-A2-0203", "A1", 3, 805, "through prep., adv.", [None, "B1"]),
    "part": ("CEFR1000-A2-0205", "A1", 3, 583, "part n.", ["A1", "A2"]),
    "better": ("CEFR1000-A2-0206", "A1", 1, 80, "better adj.", ["A1", "A2"]),
    "must": ("CEFR1000-A2-0209", "A1", 2, 511, "must modal v.", ["A2"]),
    "show": ("CEFR1000-A2-0210", "A1", 3, 702, "show v., n.", ["A1", "A2", "B1"]),
    "group": ("CEFR1000-A2-0212", "A1", 2, 345, "group n.", ["A1"]),
    "system": ("CEFR1000-A2-0214", "A2", 7, 1704, "system n.", ["B1", "B2"]),
    "case": ("CEFR1000-A2-0215", "A2", 4, 1040, "case n.", ["A2", "B1"]),
    "enough": ("CEFR1000-A2-0218", "A1", 1, 245, "enough det., pron., adv.", ["A2"]),
    "later": ("CEFR1000-A2-0224", "A1", 2, 433, "later adv.", ["A2", "B1", "B2"]),
    "service": ("CEFR1000-A2-0227", "A2", 6, 1616, "service n.", ["B1"]),
    "season": ("CEFR1000-A2-0228", "A2", 6, 1604, "season n.", ["B1"]),
    "however": ("CEFR1000-A2-0231", "A1", 2, 387, "however adv.", ["A2", "B2"]),
}
REVIEW_FIELDS = (
    "english_definition_review", "myanmar_meaning_review", "original_example_review",
    "exact_sense_cefr_review", "pronunciation_review", "named_entity_review",
    "legacy_wordnet_provenance_review", "cross_level_conflict_review",
    "unsubstantiated_cefr_risk_review",
)

def read(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))

def git_blob_sha(path: Path) -> str:
    data = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

def validate_data(shortlist, tasks, packet):
    errors = []
    if packet.get("scope") != "CEFR-1000 ONLY":
        errors.append("packet scope is not CEFR-1000 only")
    if packet.get("status") != "AUTHOR_SIDE_RESEARCH_LEADS_ONLY_NOT_INDEPENDENT_VERIFICATION":
        errors.append("packet status must remain author-side and non-independent")
    frozen = packet.get("frozen_inputs", {})
    if frozen.get("shortlist_blob_sha") != SHORTLIST_SHA or frozen.get("review_tasks_blob_sha") != TASKS_SHA:
        errors.append("frozen shortlist/review-task blob SHA mismatch")
    if frozen.get("source_blob_sha") != SOURCE_SHA or frozen.get("source_path") != "draft/A2-C1-EDITORIAL-STARTER.json":
        errors.append("frozen source starter provenance mismatch")
    if packet.get("provenance", {}).get("author_side_only") is not True:
        errors.append("packet must be author-side only")
    if packet.get("provenance", {}).get("independent_signoff") is not False or packet.get("provenance", {}).get("independent_reviewer") is not None:
        errors.append("packet must not claim independent signoff")
    if git_blob_sha(SHORTLIST_PATH) != SHORTLIST_SHA:
        errors.append("canonical shortlist blob SHA mismatch")
    if git_blob_sha(TASKS_PATH) != CURRENT_TASKS_SHA:
        errors.append("independent-review task blob SHA mismatch")
    entries = {(e.get("word"), e.get("level")): e for e in shortlist.get("entries", [])}
    task_by_id = {t.get("task_id"): t for t in tasks.get("tasks", [])}
    records = packet.get("records", [])
    if len(records) != len(EXPECTED):
        errors.append("packet must contain exactly fourteen records")
    if {r.get("headword") for r in records} != set(EXPECTED):
        errors.append("packet headword set mismatch")
    seen = set()
    for r in records:
        word = r.get("headword")
        if word not in EXPECTED:
            continue
        task_id, ox_level, page, line, ox_text, cam_labels = EXPECTED[word]
        if word in seen:
            errors.append(f"{word}: duplicate record")
        seen.add(word)
        if r.get("task_id") != task_id or r.get("level") != "A2":
            errors.append(f"{word}: task ID or level mismatch")
        task = task_by_id.get(task_id)
        entry = entries.get((word, "A2"))
        if task is None or entry is None:
            errors.append(f"{word}: missing frozen shortlist entry or review task")
            continue
        if r.get("part_of_speech") != entry.get("part_of_speech"):
            errors.append(f"{word}: POS mismatch")
        snapshot = r.get("shortlist_snapshot", {})
        for field in ("english_definition", "burmese_meaning", "example_sentence"):
            if snapshot.get(field) != entry.get({"english_definition":"english_definition","burmese_meaning":"burmese_meaning","example_sentence":"example_sentence"}[field]):
                errors.append(f"{word}: shortlist snapshot mismatch for {field}")
        source = r.get("shortlist_source", {})
        if source.get("source_path") != entry.get("source_path") or source.get("source_index") != entry.get("source_index") or source.get("source_blob_sha") != entry.get("source_blob_sha"):
            errors.append(f"{word}: original source pointer mismatch")
        if entry.get("editorial_hold") is not True or entry.get("release_approved") is not False:
            errors.append(f"{word}: canonical shortlist hold/approval boundary changed")
        for field in ("reviewed_english","reviewed_burmese","reviewed_example","reviewed_level","reviewed_pronunciation"):
            if entry.get(field) is not False:
                errors.append(f"{word}: canonical {field} must remain false")
        if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW" or task.get("reviewer_assigned") is not None:
            errors.append(f"{word}: independent review task must remain pending/unassigned")
        if task.get("approval") is not False or task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None:
            errors.append(f"{word}: independent approval/reviewer identity must remain absent")
        for field in REVIEW_FIELDS:
            if task.get(field) != "PENDING":
                errors.append(f"{word}: review dimension {field} must remain PENDING")
        if r.get("status") != "AUTHOR_SIDE_OBSERVATION_NOT_REVIEWED" or r.get("independent_review_status") != "NOT_REVIEWED":
            errors.append(f"{word}: record must remain not reviewed")
        if r.get("independent_reviewer") is not None or r.get("independent_signoff") is not False or r.get("release_approval") is not False:
            errors.append(f"{word}: record must not claim reviewer, signoff or release approval")
        if not r.get("candidate_level_assessment") or not r.get("myanmar_qa", {}).get("review_prompt") or not r.get("example_grammar_qa", {}).get("review_prompt"):
            errors.append(f"{word}: missing editorial triage/reviewer prompts")
        observations = r.get("source_observations", [])
        cam = [o for o in observations if o.get("publisher") == "Cambridge University Press"]
        ox = [o for o in observations if o.get("publisher") == "Oxford University Press"]
        if not cam or len(ox) != 1:
            errors.append(f"{word}: requires Cambridge evidence and exactly one Oxford PDF placement")
            continue
        labels = sorted({o.get("cefr_label") for o in cam}, key=lambda x: "" if x is None else x)
        expected_labels = sorted(cam_labels, key=lambda x: "" if x is None else x)
        if labels != expected_labels:
            errors.append(f"{word}: Cambridge label/sense set mismatch")
        for o in cam:
            if o.get("observed_on") != DATE or o.get("independent_review") is not False:
                errors.append(f"{word}: Cambridge observation date/independence mismatch")
            if o.get("direct_page_access") != "NOT_CONFIRMED":
                errors.append(f"{word}: Cambridge direct access must remain NOT_CONFIRMED")
            if o.get("label_scope") not in {"EXACT_SENSE_CEFR","OTHER_SENSE_ONLY","OTHER_PART_OF_SPEECH","CONSTRUCTION_NOT_SELECTED_ADJECTIVE_SENSE","NO_CEFR_LABEL_FOR_SELECTED_SPATIAL_SENSE","ALTERNATE_SENSE_CEFR","OTHER_SENSE_CEFR","OTHER_VERB_SENSE","OTHER_PHRASE_SENSE","OTHER_ADVERB_SENSE"}:
                errors.append(f"{word}: invalid Cambridge label scope")
            if o.get("source_url") is None or urlparse(o["source_url"]).hostname != "dictionary.cambridge.org":
                errors.append(f"{word}: Cambridge URL host mismatch")
            if not o.get("capture_ref") or not o.get("search_extract"):
                errors.append(f"{word}: Cambridge capture provenance missing")
        o = ox[0]
        if o.get("source_url") != OXFORD_URL or o.get("observed_on") != DATE or o.get("cefr_label") != ox_level:
            errors.append(f"{word}: Oxford URL/date/level mismatch")
        if o.get("label_scope") != "HEADWORD_POS_ONLY" or o.get("direct_page_access") != "CONFIRMED" or o.get("capture_method") != "DIRECT_OPENED_PDF_TEXT":
            errors.append(f"{word}: Oxford evidence scope/access mismatch")
        if o.get("pdf_page") != page or o.get("pdf_line") != line or o.get("search_extract") != ox_text or o.get("independent_review") is not False:
            errors.append(f"{word}: Oxford PDF line/POS evidence mismatch")
    counts = packet.get("interpretation", {}).get("counts", {})
    for key, value in {
        "records":14,
        "cambridge_a2_exact_sense_records":4,
        "cambridge_b1_selected_sense_challenges":4,
        "cambridge_a1_selected_sense_challenges":4,
        "cambridge_life_sense_ambiguity_records":1,
        "cambridge_spatial_through_without_cefr":1,
        "oxford_a1_headword_pos_placements":10,
        "oxford_a2_headword_pos_placements":4,
        "independent_approvals":0,
    }.items():
        if counts.get(key) != value:
            errors.append(f"packet count mismatch: {key}")
    return errors

def main():
    errors = validate_data(read(SHORTLIST_PATH), read(TASKS_PATH), read(PACKET_PATH))
    if errors:
        raise SystemExit("A2 foundational level/sense audit failed:\\n- " + "\\n- ".join(errors))
    print("A2 foundational level/sense audit passed: 14 author-side records; all review tasks pending; independent approvals 0.")

if __name__ == "__main__":
    main()
