#!/usr/bin/env python3
"""Fail-closed integrity audit for the 2026-12-03 A1 education/social-noun research packet."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[2]
SHORTLIST_PATH = ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH = ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-03-A1-EDUCATION-READING-SOCIAL-NOUNS-TRIAGE.json"
SHORTLIST_SHA = "475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA = "65eba56ded2367065c69c0aaf7e7a07a5eff2d72"
PACKET_SHA = "af78bdbac621024db8a5c7655c4a3d64caab2f0b"
DATE = "2026-12-03"
OXFORD_URL = "https://www.oup.com.cn/oxfordselect/-wen-jian-1-niu-jin-3000ci-zhuan-lian-jie-shang-chuan-the-oxford-3000-by-cefr-level.pdf"
LEVELS = ("A1", "A2", "B1", "B2", "C1")
REVIEW_FIELDS = (
    "english_definition_review", "myanmar_meaning_review", "original_example_review",
    "exact_sense_cefr_review", "pronunciation_review", "named_entity_review",
    "legacy_wordnet_provenance_review", "cross_level_conflict_review",
    "unsubstantiated_cefr_risk_review",
)
EXPECTED = {
    "home": ("CEFR1000-A1-0023", 22, "https://dictionary.cambridge.org/dictionary/learner-english/home", "turn972194search5", 375, 2),
    "house": ("CEFR1000-A1-0062", 62, "https://dictionary.cambridge.org/dictionary/essential-british-english/house", "turn243834search1", 383, 2),
    "school": ("CEFR1000-A1-0027", 26, "https://dictionary.cambridge.org/dictionary/essential-british-english/school", "turn243834search0", 676, 3),
    "teacher": ("CEFR1000-A1-0028", 27, "https://dictionary.cambridge.org/dictionary/essential-british-english/teacher", "turn243834search5", 772, 3),
    "student": ("CEFR1000-A1-0029", 28, "https://dictionary.cambridge.org/dictionary/essential-british-english/student", "turn243834search3", 751, 3),
    "book": ("CEFR1000-A1-0030", 29, "https://dictionary.cambridge.org/dictionary/learner-english/book", "turn243834search12", 94, 1),
    "friend": ("CEFR1000-A1-0077", 77, "https://dictionary.cambridge.org/dictionary/essential-british-english/friend", "turn243834search2", 317, 2),
    "name": ("CEFR1000-A1-0078", 78, "https://dictionary.cambridge.org/dictionary/essential-british-english/name", "turn243834search8", 511, 2),
}

def read_json(path: Path) -> dict:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"{path.name} must contain a JSON object")
    return value

def git_blob_sha(path: Path) -> str:
    raw = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + bytes([0]) + raw).hexdigest()

def validate_data(shortlist: dict, tasks: dict, packet: dict) -> list[str]:
    errors: list[str] = []
    if packet.get("scope") != "CEFR-1000 ONLY" or packet.get("status") != "AUTHOR_SIDE_RESEARCH_LEADS_ONLY_NOT_INDEPENDENT_VERIFICATION":
        errors.append("packet scope/status mismatch")
    if packet.get("created_on") != DATE or packet.get("provenance", {}).get("observed_on") != DATE:
        errors.append("packet observation date mismatch")
    frozen = packet.get("frozen_inputs", {})
    if frozen.get("shortlist_blob_sha") != SHORTLIST_SHA or frozen.get("review_tasks_blob_sha") != TASKS_SHA:
        errors.append("frozen shortlist/task SHA mismatch")
    overlap = packet.get("prior_research_overlap", {})
    prior_ids = {"CEFR1000-A1-0023", "CEFR1000-A1-0027", "CEFR1000-A1-0028", "CEFR1000-A1-0029", "CEFR1000-A1-0030"}
    new_ids = {"CEFR1000-A1-0062", "CEFR1000-A1-0077", "CEFR1000-A1-0078"}
    if overlap.get("prior_packet_path") != "draft/CEFR-1000-EVIDENCE-2026-11-30-A1-YES-TO-NOT-EXACT-SENSE-TRIAGE.json" or overlap.get("prior_packet_blob_sha") != "3cbd317b291d22d2976efcf60a283b828750e262":
        errors.append("prior A1 packet overlap provenance mismatch")
    if set(overlap.get("overlap_task_ids", [])) != prior_ids or set(overlap.get("new_task_ids", [])) != new_ids:
        errors.append("five supplemental and three new task IDs must be distinguished")
    if "not count the five overlaps as new unique tasks" not in overlap.get("accounting_note", "").lower():
        errors.append("overlap accounting note must prevent double-counting")
    if shortlist.get("scope_target") != {level: 200 for level in LEVELS} or len(shortlist.get("entries", [])) != 1000:
        errors.append("shortlist must remain exactly 1,000 entries / 200 per level")
    if len(tasks.get("tasks", [])) != 1000 or tasks.get("source_shortlist_blob_sha") != SHORTLIST_SHA:
        errors.append("review-task manifest scope/provenance mismatch")
    prov = packet.get("provenance", {})
    if prov.get("author_side_only") is not True or prov.get("independent_reviewer") is not None or prov.get("independent_signoff") is not False:
        errors.append("author-side/no-independent-signoff boundary mismatch")
    if prov.get("cambridge_direct_page_access") != "NOT_CONFIRMED_SEARCH_INDEX_ONLY; eight dictionary page opens were inaccessible through the web reader":
        errors.append("Cambridge direct-page limitation must remain explicit")
    if prov.get("oxford_direct_page_access") != "CONFIRMED_DIRECT_PDF_OPEN":
        errors.append("Oxford PDF direct-open evidence mismatch")
    if packet.get("legacy_wordnet_context", {}).get("headword_synset_mapping_performed") is not False:
        errors.append("historical WordNet mapping cannot be claimed")
    if packet.get("named_entity_screening", {}).get("status") != "NOT_PERFORMED":
        errors.append("named-entity screening cannot be claimed")
    if packet.get("cross_level_conflict_screening", {}).get("status") != "PARTIAL_SENSE_NOTES_ONLY" or packet.get("cross_level_conflict_screening", {}).get("project_wide_screen") is not False:
        errors.append("project-wide cross-level review cannot be claimed")
    boundary = packet.get("release_boundary", {})
    required_boundary = {
        "editorial_hold": True, "independent_approvals": 0,
        "shortlist_or_task_fields_changed": False, "review_task_fields_changed": False,
        "audio_generated_or_listened": False, "physical_iphone_safari_review": False,
        "production_deployment": False,
    }
    for key, expected in required_boundary.items():
        if boundary.get(key) != expected:
            errors.append(f"release boundary {key} must remain {expected!r}")
    records = packet.get("records", [])
    if not isinstance(records, list) or len(records) != len(EXPECTED):
        return errors + [f"packet must contain exactly {len(EXPECTED)} records"]
    by_word = {r.get("headword"): r for r in records if isinstance(r, dict)}
    if len(by_word) != len(records) or set(by_word) != set(EXPECTED):
        errors.append("packet headword set/uniqueness mismatch")
    shortlist_rows = [e for e in shortlist.get("entries", []) if isinstance(e, dict)]
    task_by_id = {t.get("task_id"): t for t in tasks.get("tasks", []) if isinstance(t, dict)}
    for word, (task_id, source_index, cam_url, cam_ref, ox_line, ox_page) in EXPECTED.items():
        record = by_word.get(word)
        if record is None:
            continue
        if (record.get("task_id"), record.get("level"), record.get("part_of_speech"), record.get("source_index")) != (task_id, "A1", "noun", source_index):
            errors.append(f"{word}: task/level/POS/index mismatch")
        matches = [e for e in shortlist_rows if e.get("word") == word and e.get("level") == "A1" and e.get("part_of_speech") == "noun"]
        if len(matches) != 1:
            errors.append(f"{word}: expected exactly one frozen A1 noun row")
            continue
        entry = matches[0]
        snapshot = {k: entry.get(k) for k in ("english_definition", "burmese_meaning", "example_sentence")}
        if record.get("shortlist_snapshot") != snapshot:
            errors.append(f"{word}: frozen bilingual/example snapshot mismatch")
        if entry.get("source_index") != source_index or entry.get("editorial_hold") is not True or entry.get("release_approved") is not False:
            errors.append(f"{word}: source index/hold/approval boundary mismatch")
        for field in ("reviewed_english", "reviewed_burmese", "reviewed_example", "reviewed_level", "reviewed_pronunciation"):
            if entry.get(field) is not False:
                errors.append(f"{word}: {field} must remain false")
        task = task_by_id.get(task_id)
        if not task or task.get("headword") != word or task.get("level") != "A1" or task.get("part_of_speech") != "noun" or task.get("source_index") != source_index:
            errors.append(f"{word}: canonical task linkage mismatch")
            continue
        if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False:
            errors.append(f"{word}: task must remain pending/unapproved")
        if task.get("source_evidence_urls") != [] or task.get("source_observed_on") is not None:
            errors.append(f"{word}: canonical review-task source fields must remain untouched")
        if any(task.get(k) is not None for k in ("reviewer_assigned", "reviewer_identity", "reviewer_signed_at")):
            errors.append(f"{word}: reviewer identity/signature must remain null")
        for field in REVIEW_FIELDS:
            if task.get(field) != "PENDING":
                errors.append(f"{word}: {field} must remain PENDING")
        observations = record.get("source_observations", [])
        if not isinstance(observations, list) or len(observations) != 2:
            errors.append(f"{word}: exactly two publisher observations required")
            continue
        cam, ox = observations
        if (cam.get("source_url"), cam.get("observed_on"), cam.get("cefr_label"), cam.get("label_scope"), cam.get("part_of_speech"), cam.get("retrieval_ref"), cam.get("direct_page_access")) != (cam_url, DATE, "A1", "EXACT_SENSE_CEFR", "noun", cam_ref, "NOT_CONFIRMED_SEARCH_INDEX_ONLY"):
            errors.append(f"{word}: Cambridge selected-sense observation mismatch")
        if cam.get("publisher") != "Cambridge University Press" or cam.get("capture_method") != "OFFICIAL_SEARCH_RESULT_EXTRACT" or cam.get("independent_review") is not False:
            errors.append(f"{word}: Cambridge publisher provenance/independence boundary mismatch")
        cp = urlparse(str(cam.get("source_url", "")))
        if cp.scheme != "https" or cp.hostname != "dictionary.cambridge.org" or cp.path.rstrip("/").split("/")[-1] != word:
            errors.append(f"{word}: invalid Cambridge publisher entry URL")
        if (ox.get("source_url"), ox.get("observed_on"), ox.get("cefr_label"), ox.get("label_scope"), ox.get("pdf_page"), ox.get("pdf_line_start"), ox.get("pdf_line_end"), ox.get("direct_page_access"), ox.get("retrieval_ref")) != (OXFORD_URL, DATE, "A1", "HEADWORD_POS_ONLY", ox_page, ox_line, ox_line, "CONFIRMED_DIRECT_PDF_OPEN", "turn774983view0"):
            errors.append(f"{word}: Oxford headword/POS PDF locator mismatch")
        if ox.get("publisher") != "Oxford University Press" or ox.get("independent_review") is not False:
            errors.append(f"{word}: Oxford provenance/independence boundary mismatch")
        op = urlparse(str(ox.get("source_url", "")))
        if op.scheme != "https" or op.hostname != "www.oup.com.cn" or not op.path.endswith(".pdf"):
            errors.append(f"{word}: non-official or malformed Oxford PDF URL")
        if record.get("status") != "AUTHOR_SIDE_OBSERVATION_NOT_REVIEWED" or record.get("independent_review_status") != "NOT_REVIEWED":
            errors.append(f"{word}: record must remain not reviewed")
        if record.get("independent_reviewer") is not None or record.get("independent_signoff") is not False or record.get("release_approval") is not False:
            errors.append(f"{word}: reviewer/signoff/approval cannot be fabricated")
        expected_overlap = word in {"home", "school", "teacher", "student", "book"}
        prior = record.get("prior_research_overlap", {})
        if prior.get("prior_task_record") is not expected_overlap:
            errors.append(f"{word}: prior research overlap classification mismatch")
        if expected_overlap and (prior.get("prior_packet_blob_sha") != "3cbd317b291d22d2976efcf60a283b828750e262" or prior.get("prior_packet_path") != overlap.get("prior_packet_path")):
            errors.append(f"{word}: prior research packet pointer mismatch")
        if not expected_overlap and (prior.get("prior_packet_blob_sha") is not None or prior.get("prior_packet_path") is not None):
            errors.append(f"{word}: new task must not claim prior packet coverage")
        if record.get("myanmar_qa", {}).get("current_gloss") != entry.get("burmese_meaning") or not record.get("myanmar_qa", {}).get("observation"):
            errors.append(f"{word}: Myanmar snapshot/editorial note missing")
        example = record.get("example_grammar_qa", {})
        if example.get("current_example") != entry.get("example_sentence") or not example.get("grammar"):
            errors.append(f"{word}: example snapshot/grammar note missing")
        if example.get("candidate_status") != "AUTHOR_SIDE_DRAFT_NOT_INDEPENDENTLY_CHECKED" or example.get("originality_check") != "NOT_PERFORMED" or not example.get("candidate_original_example"):
            errors.append(f"{word}: candidate example must remain explicitly unverified")
        if not record.get("cross_level_and_sense_risks"):
            errors.append(f"{word}: alternate-sense/cross-level risks missing")
    home = by_word.get("home", {})
    if "adverb" not in " ".join(home.get("cross_level_and_sense_risks", [])).lower() or "adverb" not in home.get("example_grammar_qa", {}).get("grammar", "").lower():
        errors.append("home: noun/POS versus directional-adverb example mismatch must be explicit")
    name = by_word.get("name", {})
    risks = " ".join(name.get("cross_level_and_sense_risks", [])).lower()
    if "thing or place" not in risks and "things and places" not in risks:
        errors.append("name: person-only definition scope risk must explicitly include the non-person scope")
    teacher = by_word.get("teacher", {})
    if "mentor" not in " ".join(teacher.get("cross_level_and_sense_risks", [])).lower():
        errors.append("teacher: over-broad definition risk must be explicit")
    return errors

def main() -> int:
    try:
        shortlist = read_json(SHORTLIST_PATH)
        tasks = read_json(TASKS_PATH)
        packet = read_json(PACKET_PATH)
        for label, path, expected in (("shortlist", SHORTLIST_PATH, SHORTLIST_SHA), ("tasks", TASKS_PATH, TASKS_SHA), ("packet", PACKET_PATH, PACKET_SHA)):
            if git_blob_sha(path) != expected:
                print(f"ERROR: {label} Git blob SHA mismatch")
                return 1
        errors = validate_data(shortlist, tasks, packet)
        if errors:
            for error in errors:
                print("ERROR:", error)
            return 1
        print("PASS: eight A1 publisher research leads, exact-sense/POS boundaries and bilingual/example triage are pinned; no independent review or release approval is claimed.")
        return 0
    except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as exc:
        print("ERROR:", exc)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
