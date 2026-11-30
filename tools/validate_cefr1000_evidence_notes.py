#!/usr/bin/env python3
"""Read-only provenance guard for CEFR-1000 author-side evidence notes.

This validates documentary completeness only. It never writes review fields,
assigns reviewers, or grants independent approval or release permission.
"""
from __future__ import annotations

import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DRAFT = ROOT / "draft"
TASKS_PATH = DRAFT / "CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
SHORTLIST_PATH = DRAFT / "CEFR-1000-PROVISIONAL-SHORTLIST.json"
A1_YES_NO_PACKET_PATH = DRAFT / "CEFR-1000-EVIDENCE-2026-11-30-A1-YES-TO-NOT-EXACT-SENSE-TRIAGE.json"
SOURCE_REGISTER_PATH = DRAFT / "CEFR-1000-SOURCE-EVIDENCE-REGISTER.json"
NOTE_GLOB = "CEFR-1000-EVIDENCE-*.md"
TASK_ID_RE = re.compile(r"\bCEFR1000-(A1|A2|B1|B2|C1)-(\d{4})\b")
URL_RE = re.compile(r"https?://[^\s<>()\]]+", re.IGNORECASE)
SHA_RE = re.compile(r"\b[0-9a-f]{40}\b", re.IGNORECASE)

# Accept the date styles already used by the historical evidence notes:
# "**Observed:** 2026-11-29", "Observed 2026-11-24", and
# "**Observation date:** 2026-11-28". The date itself is still parsed strictly.
DATE_RE = re.compile(
    r"\b(?:Observation date|Observed)\b[^\r\n]{0,160}?(\d{4}-\d{2}-\d{2})",
    re.IGNORECASE,
)
AUTHOR_RE = re.compile(r"author[- ](?:side|collected)", re.IGNORECASE)
NON_INDEPENDENT_RE = re.compile(
    r"(?:"
    r"not\s+(?:an?\s+)?independent(?:\s+[a-z-]+){0,3}\s+"
    r"(?:review|signoff|approval|verification)"
    r"|does\s+not\s+constitute\s+(?:an?\s+)?independent"
    r"|no\s+independent(?:\s+[a-z-]+){0,3}\s+"
    r"(?:review|signoff|approval|verification)"
    r")",
    re.IGNORECASE,
)


def validate_a1_yes_no_packet(packet: dict, shortlist: dict, task_by_id: dict) -> list[str]:
    """Validate the 20-record A1 author-side packet against frozen task/shortlist data.

    This checks source provenance and honest hold boundaries only. It does not
    independently verify dictionary senses, Burmese, examples or CEFR labels.
    """
    errors: list[str] = []
    expected_ids = {f"CEFR1000-A1-{n:04d}" for n in range(15, 35)}
    observed = packet.get("observed_on")
    try:
        date.fromisoformat(observed)
    except (TypeError, ValueError):
        errors.append("A1 yes/no packet: invalid observation date")
    if packet.get("scope") != "CEFR-1000 ONLY; author-side research, not independent signoff":
        errors.append("A1 yes/no packet: scope must remain CEFR-1000 author-side research only")
    provenance = packet.get("frozen_provenance", {})
    if provenance.get("shortlist_blob_sha") != "475e68ae17ab97bd937e73e5ce4794e0dcd76551":
        errors.append("A1 yes/no packet: shortlist provenance SHA mismatch")
    if provenance.get("review_tasks_blob_sha") != "77abf35146825f05e3e58cfdd7a73b3c7302c967":
        errors.append("A1 yes/no packet: review-task provenance SHA mismatch")
    if provenance.get("starter_path") != "draft/A1-EDITORIAL-STARTER.json" or provenance.get("starter_blob_sha") != "ff1e93f60828ef2f94c9146522ce94075183b0ae":
        errors.append("A1 yes/no packet: A1 starter provenance mismatch")
    if provenance.get("source_indices") != "14-33":
        errors.append("A1 yes/no packet: source-index range mismatch")

    oxford = packet.get("oxford_source", {})
    oxford_url = "https://www.oxfordlearnersdictionaries.com/us/external/pdf/wordlists/oxford-3000-5000/The_Oxford_3000.pdf"
    if oxford.get("url") != oxford_url or oxford.get("opened_directly_on") != observed:
        errors.append("A1 yes/no packet: Oxford 3000 publisher source/date mismatch")
    cambridge_observation = packet.get("cambridge_source_observation", {})
    if (cambridge_observation.get("publisher") != "Cambridge University Press"
            or cambridge_observation.get("observed_on") != observed
            or "search-index" not in str(cambridge_observation.get("evidence_type", "")).lower()):
        errors.append("A1 yes/no packet: Cambridge search-index provenance/date must be explicit")

    records = packet.get("entries")
    if not isinstance(records, list) or len(records) != 20:
        errors.append("A1 yes/no packet: exactly 20 task records required")
        records = records if isinstance(records, list) else []
    seen: set[str] = set()
    shortlist_entries = shortlist.get("entries", []) if isinstance(shortlist, dict) else []
    shortlist_by_key = {
        (str(row.get("level", "")), str(row.get("word", "")).strip().casefold(),
         str(row.get("part_of_speech", "")).strip().casefold()): row
        for row in shortlist_entries if isinstance(row, dict)
    }
    for record in records:
        if not isinstance(record, dict):
            errors.append("A1 yes/no packet: malformed entry")
            continue
        task_id = record.get("task_id")
        if task_id not in expected_ids or task_id in seen:
            errors.append(f"A1 yes/no packet: unexpected or duplicate task ID {task_id}")
            continue
        seen.add(task_id)
        task = task_by_id.get(task_id)
        word = str(record.get("headword", "")).strip()
        pos = str(record.get("part_of_speech", "")).strip()
        if not task or task.get("level") != "A1" or task.get("headword") != word or task.get("part_of_speech") != pos:
            errors.append(f"A1 yes/no packet: task/headword/POS mismatch for {task_id}")
            continue
        serial = int(task_id.rsplit("-", 1)[1])
        expected_index = serial - 1
        if task.get("source_index") != expected_index or task.get("source_index") not in range(14, 34):
            errors.append(f"A1 yes/no packet: source-index mismatch for {task_id}")
        if (task.get("source_path") != provenance.get("starter_path")
                or task.get("source_blob_sha") != provenance.get("starter_blob_sha")
                or task.get("shortlist_blob_sha") != provenance.get("shortlist_blob_sha")):
            errors.append(f"A1 yes/no packet: task source provenance mismatch for {task_id}")
        frozen = shortlist_by_key.get(("A1", word.casefold(), pos.casefold()))
        if not frozen or frozen.get("source_index") != expected_index:
            errors.append(f"A1 yes/no packet: frozen shortlist identity mismatch for {task_id}")
        else:
            if frozen.get("editorial_hold") is not True or frozen.get("release_approved") is not False:
                errors.append(f"A1 yes/no packet: editorial hold changed for {task_id}")
            for field in ("reviewed_english", "reviewed_burmese", "reviewed_example", "reviewed_level", "reviewed_pronunciation"):
                if frozen.get(field) is not False:
                    errors.append(f"A1 yes/no packet: {field} changed for {task_id}")
        if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False:
            errors.append(f"A1 yes/no packet: independent task is no longer pending for {task_id}")
        if task.get("reviewer_identity") or task.get("reviewer_signed_at"):
            errors.append(f"A1 yes/no packet: reviewer identity/signature must not be fabricated for {task_id}")

        ox = record.get("oxford_3000", {})
        if ox.get("level") != "A1" or type(ox.get("line")) is not int or ox.get("line") <= 0 or ox.get("exact_sense_verified") is not False:
            errors.append(f"A1 yes/no packet: Oxford A1 word/POS lead must not be represented as exact-sense approval for {task_id}")
        cam = record.get("cambridge", {})
        url = cam.get("url", "")
        if not specific_packet_cambridge_url(url):
            errors.append(f"A1 yes/no packet: Cambridge publisher URL invalid for {task_id}")
        if cam.get("observed_on") != observed or not isinstance(cam.get("sense_lead"), str) or len(cam.get("sense_lead", "").strip()) < 15:
            errors.append(f"A1 yes/no packet: missing dated Cambridge sense lead for {task_id}")
        if cam.get("independent_verification") is not False:
            errors.append(f"A1 yes/no packet: Cambridge lead must remain unverified independently for {task_id}")
        if task_id == "CEFR1000-A1-0020" and "phrase" not in cam.get("sense_lead", "").lower():
            errors.append("A1 thank packet must explicitly distinguish the 'thank you' phrase from the verb")

    if seen != expected_ids:
        errors.append(f"A1 yes/no packet: task coverage mismatch ({len(seen)}/20)")

    triage = packet.get("editorial_triage", {})
    def has_flag(group: str, task_id: str) -> bool:
        return any(isinstance(item, dict) and item.get("task_id") == task_id
                   for item in triage.get(group, []))
    for group, task_id in (("example_flags", "CEFR1000-A1-0023"),
                           ("example_flags", "CEFR1000-A1-0020"),
                           ("definition_flags", "CEFR1000-A1-0028"),
                           ("definition_flags", "CEFR1000-A1-0030"),
                           ("myanmar_register_flags", "CEFR1000-A1-0017"),
                           ("myanmar_register_flags", "CEFR1000-A1-0019"),
                           ("myanmar_register_flags", "CEFR1000-A1-0029"),
                           ("myanmar_register_flags", "CEFR1000-A1-0033")):
        if not has_flag(group, task_id):
            errors.append(f"A1 yes/no packet: missing editorial triage {group} for {task_id}")
    if len(triage.get("cross_level_risks", [])) < 7:
        errors.append("A1 yes/no packet: cross-level conflict list incomplete")

    boundary = packet.get("release_boundary", {})
    required_boundary = {
        "editorial_hold": True,
        "independent_approvals": 0,
        "shortlist_or_task_fields_changed": False,
        "audio_generated_or_listened": False,
        "physical_iphone_safari_review": False,
        "production_deployment": False,
    }
    for key, value in required_boundary.items():
        if boundary.get(key) != value:
            errors.append(f"A1 yes/no packet: release boundary {key} must remain {value!r}")
    return errors


def specific_packet_cambridge_url(value: str) -> bool:
    from urllib.parse import urlparse
    if not isinstance(value, str) or not value.startswith("https://"):
        return False
    parsed = urlparse(value)
    return parsed.hostname == "dictionary.cambridge.org" and len([p for p in parsed.path.split("/") if p]) >= 3



def validate_source_register(register: dict, shortlist: dict, task_by_id: dict) -> list[str]:
    """Validate author-side Cambridge search leads without upgrading them to receipts."""
    errors: list[str] = []
    expected_status = "AUTHOR_SIDE_SEARCH_INDEXED_PUBLISHER_LEADS_ONLY_NOT_INDEPENDENT_REVIEW"
    if register.get("scope") != "CEFR-1000 ONLY":
        errors.append("source register: scope must be CEFR-1000 ONLY")
    if register.get("status") != expected_status:
        errors.append("source register: must remain explicitly author-side and non-independent")
    observed = register.get("observed_on")
    try:
        date.fromisoformat(observed)
    except (TypeError, ValueError):
        errors.append("source register: invalid observation date")
    access = register.get("source_access_policy", {})
    if access.get("observation_type") != "SEARCH_INDEXED_PUBLISHER_EXTRACT":
        errors.append("source register: Cambridge evidence must remain labelled search-indexed")
    if access.get("direct_page_inspection") is not False:
        errors.append("source register: direct publisher-page inspection must not be claimed")
    if "403" not in str(access.get("direct_open_attempts", "")):
        errors.append("source register: representative Cambridge HTTP 403 limitation must be retained")

    records = register.get("records")
    if not isinstance(records, list) or len(records) != 16:
        errors.append("source register: exactly 16 source-lead records required")
        records = records if isinstance(records, list) else []
    seen: set[str] = set()
    counts: dict[str, int] = {level: 0 for level in ("A1", "A2", "B1", "B2", "C1")}
    explicit = matching = mismatches = unlabelled = 0
    shortlist_by_key = {
        (str(row.get("level", "")), str(row.get("word", "")).strip().casefold(),
         str(row.get("part_of_speech", "")).strip().casefold()): row
        for row in shortlist.get("entries", []) if isinstance(row, dict)
    }
    for record in records:
        if not isinstance(record, dict):
            errors.append("source register: malformed record")
            continue
        task_id = record.get("task_id")
        if not isinstance(task_id, str) or task_id in seen:
            errors.append(f"source register: missing or duplicate task ID {task_id!r}")
            continue
        seen.add(task_id)
        task = task_by_id.get(task_id)
        level = record.get("shortlist_level")
        word = str(record.get("headword", "")).strip()
        pos = str(record.get("part_of_speech", "")).strip()
        if not task or task.get("level") != level or task.get("headword") != word or task.get("part_of_speech") != pos:
            errors.append(f"source register: task/headword/POS mismatch for {task_id}")
            continue
        counts[level] += 1
        frozen = shortlist_by_key.get((level, word.casefold(), pos.casefold()))
        if not frozen:
            errors.append(f"source register: frozen shortlist row missing for {task_id}")
        else:
            if frozen.get("editorial_hold") is not True or frozen.get("release_approved") is not False:
                errors.append(f"source register: author-side lead cannot lift editorial hold for {task_id}")
            for flag in ("reviewed_english", "reviewed_burmese", "reviewed_example", "reviewed_level", "reviewed_pronunciation"):
                if frozen.get(flag) is not False:
                    errors.append(f"source register: {flag} must remain false for {task_id}")

        url = record.get("source_url")
        try:
            from urllib.parse import urlparse
            parsed = urlparse(url or "")
            last_segment = parsed.path.rstrip("/").split("/")[-1]
            if parsed.scheme != "https" or parsed.hostname != "dictionary.cambridge.org" or last_segment.casefold() != word.casefold():
                errors.append(f"source register: URL must be the Cambridge publisher entry for {word} ({task_id})")
        except Exception:
            errors.append(f"source register: malformed Cambridge URL for {task_id}")
        if not isinstance(record.get("source_name"), str) or not record.get("source_name", "").strip():
            errors.append(f"source register: source name missing for {task_id}")
        if not valid_source_date(record.get("source_observed_on"), observed):
            errors.append(f"source register: invalid/mismatched observation date for {task_id}")
        if not isinstance(record.get("exact_sense_summary"), str) or len(record.get("exact_sense_summary", "").strip()) < 10:
            errors.append(f"source register: exact-sense summary missing for {task_id}")
        if record.get("source_observation_type") != "SEARCH_INDEXED_PUBLISHER_EXTRACT" or record.get("direct_page_inspection") is not False:
            errors.append(f"source register: search-index access limitation missing for {task_id}")
        if record.get("independent_review_status") != "NOT_REVIEWED" or record.get("independent_approval") is not False:
            errors.append(f"source register: author-side source lead cannot claim independent approval for {task_id}")
        if "search-indexed" not in str(record.get("provenance", "")).lower():
            errors.append(f"source register: provenance must say search-indexed for {task_id}")
        if not isinstance(record.get("editorial_observations"), list) or not record.get("editorial_observations"):
            errors.append(f"source register: editorial observations missing for {task_id}")

        urls = task.get("source_evidence_urls")
        if not isinstance(urls, list) or url not in urls or task.get("source_observed_on") != observed:
            errors.append(f"source register: review-task source lead/date does not match for {task_id}")
        if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False:
            errors.append(f"source register: task must remain pending for {task_id}")
        if task.get("reviewer_identity") or task.get("reviewer_signed_at"):
            errors.append(f"source register: no reviewer identity/signature may be invented for {task_id}")

        cefr = record.get("source_cefr_label")
        if cefr is None:
            unlabelled += 1
        elif cefr in ("A1", "A2", "B1", "B2", "C1"):
            explicit += 1
            if cefr == level:
                matching += 1
            else:
                mismatches += 1
        else:
            errors.append(f"source register: invalid CEFR label for {task_id}")

    summary = register.get("summary", {})
    if summary.get("records") != len(records):
        errors.append("source register: summary record count mismatch")
    if summary.get("records_by_shortlist_level") != counts:
        errors.append("source register: per-level source-lead counts mismatch")
    if summary.get("records_with_explicit_cefr_label") != explicit:
        errors.append("source register: explicit CEFR-label lead count mismatch")
    if summary.get("explicit_label_matches") != matching or summary.get("explicit_label_mismatches") != mismatches:
        errors.append("source register: CEFR match/mismatch summary is inconsistent")
    if summary.get("sense_sources_without_explicit_cefr_label") != unlabelled:
        errors.append("source register: unlabelled sense-source count mismatch")
    if summary.get("independently_approved") != 0:
        errors.append("source register: independent approvals must remain zero")
    if seen != {record.get("task_id") for record in records if isinstance(record, dict)}:
        errors.append("source register: duplicate/invalid task record coverage")
    return errors


def valid_source_date(value, expected):
    try:
        return date.fromisoformat(value) == date.fromisoformat(expected)
    except (TypeError, ValueError):
        return False

def validate_note_text(text: str, task_by_id: dict, label: str = "<note>") -> list[str]:
    errors: list[str] = []

    date_match = DATE_RE.search(text)
    if not date_match:
        errors.append(f"{label}: missing observation date (YYYY-MM-DD)")
    else:
        try:
            date.fromisoformat(date_match.group(1))
        except ValueError:
            errors.append(f"{label}: invalid observation date {date_match.group(1)!r}")

    if not AUTHOR_RE.search(text):
        errors.append(f"{label}: missing explicit author-side scope")
    if not NON_INDEPENDENT_RE.search(text):
        errors.append(f"{label}: missing explicit statement that this is not independent signoff")
    if not URL_RE.search(text):
        errors.append(f"{label}: no retained source URL")
    if not SHA_RE.search(text):
        errors.append(f"{label}: no 40-character source/provenance SHA")

    for match in TASK_ID_RE.finditer(text):
        level, serial = match.groups()
        task_id = f"CEFR1000-{level}-{serial}"
        task = task_by_id.get(task_id)
        if task is None:
            errors.append(f"{label}: unknown review task {task_id}")
        elif task.get("level") != level:
            errors.append(f"{label}: task-level mismatch for {task_id}")

    return errors


def main() -> int:
    try:
        tasks_data = json.loads(TASKS_PATH.read_text(encoding="utf-8"))
        tasks = tasks_data.get("tasks")
        if not isinstance(tasks, list) or len(tasks) != 1000:
            raise ValueError("review-task inventory must contain exactly 1000 tasks")
        task_by_id = {task.get("task_id"): task for task in tasks if isinstance(task, dict)}
        if len(task_by_id) != 1000:
            raise ValueError("review-task IDs must be unique and complete")
        shortlist_data = json.loads(SHORTLIST_PATH.read_text(encoding="utf-8"))
        packet_data = json.loads(A1_YES_NO_PACKET_PATH.read_text(encoding="utf-8"))

        notes = sorted(DRAFT.glob(NOTE_GLOB))
        if not notes:
            raise ValueError(f"no {NOTE_GLOB} files found")

        errors: list[str] = []
        referenced: set[tuple[str, str]] = set()
        for path in notes:
            content = path.read_text(encoding="utf-8")
            errors.extend(validate_note_text(content, task_by_id, path.relative_to(ROOT).as_posix()))
            referenced.update(TASK_ID_RE.findall(content))

        errors.extend(validate_a1_yes_no_packet(packet_data, shortlist_data, task_by_id))
        source_register = json.loads(SOURCE_REGISTER_PATH.read_text(encoding="utf-8"))
        errors.extend(validate_source_register(source_register, shortlist_data, task_by_id))

        if errors:
            for error in errors:
                print("FAIL:", error)
            print(f"BLOCKED: {len(errors)} evidence-note provenance failure(s); no approval inferred")
            return 1

        unique_ids = {f"CEFR1000-{level}-{serial}" for level, serial in referenced}
        print(
            f"PASS: {len(notes)} author-side evidence notes; "
            f"{len(unique_ids)} canonical task IDs referenced; "
            "dates, source URLs, provenance SHAs and non-independent scope present."
        )
        print("READ-ONLY: no shortlist, task, reviewer, approval or release fields changed.")
        return 0
    except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as exc:
        print(f"BLOCKED: unable to validate evidence-note inventory: {exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
