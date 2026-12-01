#!/usr/bin/env python3
"""Read-only author-side audit for C1 signature/diverse/neutral CEFR research.

Validates dated publisher provenance and the frozen task/shortlist binding.
It does not verify linguistic quality, independently review, approve or release.
"""
from __future__ import annotations
import hashlib
import json
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
PACKET_PATH = "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-SIGNATURE-DIVERSE-NEUTRAL-LEVEL-CONFLICTS.json"
SHORTLIST_PATH = "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH = "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
OBSERVED = "2026-12-01"
SHORTLIST_SHA = "475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA = "d9b5dc04b3632ee263a6332b53f9c0d7b5990726"
CURRENT_TASKS_SHA = "c58d1509e507ba5ccc4bf45968811512f164f59a"

EXPECTED = {
    "CEFR1000-C1-0804": {
        "word": "signature", "pos": "noun", "index": 75, "source_blob_sha": "b04dd85db5cfae131c25aa4c73109778991b6fdc",
        "urls": [
            "https://dictionary.cambridge.org/us/dictionary/english/signature",
            "https://dictionary.cambridge.org/dictionary/learner-english/signature",
            "https://www.oxfordlearnersdictionaries.com/definition/english/signature",
            "https://www.oxfordlearnersdictionaries.com/us/wordlists/oxford3000-5000?cc=us&selLanguage=en",
        ],
        "records": [
            ("B1", "EXACT_HEADWORD_POS_SENSE_LABEL", "turn608531search0", "HTTP_403_FORBIDDEN"),
            ("B1", "EXACT_HEADWORD_POS_SENSE_LABEL", "turn608531search1", "NOT_ATTEMPTED"),
            (None, "SENSE_DEFINITION_WITHOUT_VISIBLE_CEFR_LABEL", "turn376748search0", "HTTP_403_FORBIDDEN"),
            ("B1", "WORDLIST_HEADWORD_POS_LEVEL_NOT_SENSE_TAG", "turn787130search5", "HTTP_403_FORBIDDEN"),
        ],
    },
    "CEFR1000-C1-0809": {
        "word": "diverse", "pos": "adjective", "index": 115, "source_blob_sha": "b04dd85db5cfae131c25aa4c73109778991b6fdc",
        "urls": [
            "https://dictionary.cambridge.org/dictionary/english/diverse",
            "https://www.oxfordlearnersdictionaries.com/us/definition/american_english/diverse",
            "https://www.oxfordlearnersdictionaries.com/wordlists/oxford3000-5000?dataset=english&level=c1&list=ox5000",
        ],
        "records": [
            ("B2", "EXACT_HEADWORD_POS_SENSE_LABEL", "turn608531search8", "HTTP_403_FORBIDDEN"),
            (None, "SENSE_DEFINITION_WITHOUT_VISIBLE_CEFR_LABEL", "turn376748search3", "NOT_ATTEMPTED"),
            ("B2", "WORDLIST_HEADWORD_POS_LEVEL_NOT_SENSE_TAG", "turn376748search21", "HTTP_403_FORBIDDEN"),
        ],
    },
    "CEFR1000-C1-0815": {
        "word": "neutral", "pos": "adjective", "index": 155, "source_blob_sha": "b04dd85db5cfae131c25aa4c73109778991b6fdc",
        "urls": [
            "https://dictionary.cambridge.org/dictionary/english/neutral",
            "https://www.oxfordlearnersdictionaries.com/definition/english/neutral_1",
            "https://www.oxfordlearnersdictionaries.com/wordlists/oxford3000-5000",
        ],
        "records": [
            ("C1", "EXACT_HEADWORD_POS_SENSE_LABEL", "turn608531search4", "HTTP_403_FORBIDDEN"),
            (None, "SENSE_DEFINITION_WITHOUT_VISIBLE_CEFR_LABEL", "turn262853search0", "HTTP_403_FORBIDDEN"),
            ("B2", "WORDLIST_HEADWORD_POS_LEVEL_NOT_SENSE_TAG", "turn262853search2", "HTTP_403_FORBIDDEN"),
        ],
    },
}
PENDING_FIELDS = (
    "english_definition_review", "myanmar_meaning_review",
    "original_example_review", "exact_sense_cefr_review", "pronunciation_review",
)

def git_blob_sha(raw: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()

def valid_https(url: object) -> bool:
    if not isinstance(url, str):
        return False
    parsed = urlparse(url)
    host = (parsed.hostname or "").lower()
    return parsed.scheme == "https" and bool(host) and not parsed.username and not parsed.password

def task_source_fields_match(packet, task_id, task):
    """Check task navigation pointers against the separately retained author-side packet."""
    references = [x for x in packet.get("task_source_references", [])
                  if isinstance(x, dict) and x.get("task_id") == task_id]
    if len(references) > 1:
        return False
    if not references:
        return task.get("source_evidence_urls") == [] and task.get("source_observed_on") is None
    reference = references[0]
    sources = reference.get("sources", [])
    urls = [x.get("url") for x in sources if isinstance(x, dict)]
    task_urls = task.get("source_evidence_urls")
    if (reference.get("observed_on") != OBSERVED
            or reference.get("status") != "AUTHOR_SIDE_REFERENCE_ONLY_NOT_INDEPENDENT"
            or reference.get("independent_review") is not False
            or reference.get("approval") is not False
            or not isinstance(task_urls, list)
            or set(task_urls) != set(urls)
            or task.get("source_observed_on") != OBSERVED
            or len(urls) != 3
            or len(set(urls)) != 3):
        return False
    for source in sources:
        if (not isinstance(source, dict)
                or source.get("observed_on") != OBSERVED
                or source.get("observation_method") != "TASK_FILE_REFERENCE_ONLY"
                or source.get("publisher") not in ("Cambridge University Press", "Oxford University Press")
                or not isinstance(source.get("scope"), str)
                or len(source.get("scope", "").strip()) < 20):
            return False
        try:
            parsed = urlparse(source.get("url", ""))
        except ValueError:
            return False
        if parsed.scheme != "https" or parsed.hostname not in (
                "dictionary.cambridge.org", "www.oxfordlearnersdictionaries.co.uk",
                "www.oxfordlearnersdictionaries.com"):
            return False
    return True


def audit_data(shortlist: dict, tasks_doc: dict, packet: dict,
               actual_shortlist_sha: str, actual_tasks_sha: str) -> list[str]:
    errors: list[str] = []
    if actual_shortlist_sha != SHORTLIST_SHA or packet.get("shortlist_blob_sha") != SHORTLIST_SHA:
        errors.append("frozen shortlist blob SHA mismatch")
    # Review tasks are an append-only queue. Keep the historical packet SHA
    # immutable while validating each referenced task identity and hold state below.
    if actual_tasks_sha != CURRENT_TASKS_SHA or packet.get("review_tasks_blob_sha") != TASKS_SHA:
        errors.append("review-task blob SHA mismatch")
    if packet.get("observed_on") != OBSERVED or packet.get("branch") != "cefr-5000-bilingual-qa-staging":
        errors.append("packet branch/observation date mismatch")
    if packet.get("author_side_only") is not True or packet.get("independent_review") is not False or packet.get("approval") is not False:
        errors.append("packet must remain author-side only, non-independent and unapproved")
    if packet.get("release_effect") != "NO_SHORTLIST_CHANGE_NO_REVIEW_STATUS_CHANGE_NO_APPROVAL_NO_DEPLOYMENT":
        errors.append("packet release boundary mismatch")
    entries = shortlist.get("entries")
    task_rows = tasks_doc.get("tasks")
    packet_rows = packet.get("entries")
    if not isinstance(entries, list) or not isinstance(task_rows, list):
        return errors + ["frozen shortlist entries and review tasks must be arrays"]
    if not isinstance(packet_rows, list) or len(packet_rows) != len(EXPECTED):
        return errors + ["packet must contain exactly the three expected C1 records"]
    if tasks_doc.get("source_shortlist_blob_sha") != SHORTLIST_SHA:
        errors.append("review task document is not bound to the frozen shortlist")
    shortlist_by_key = {
        (row.get("level"), str(row.get("word", "")).casefold(), str(row.get("part_of_speech", "")).casefold()): row
        for row in entries if isinstance(row, dict)
    }
    tasks_by_id = {row.get("task_id"): row for row in task_rows if isinstance(row, dict)}
    packet_by_id = {}
    for row in packet_rows:
        if not isinstance(row, dict) or not isinstance(row.get("task_id"), str) or row["task_id"] in packet_by_id:
            errors.append("packet contains malformed or duplicate task IDs")
            continue
        packet_by_id[row["task_id"]] = row
    if set(packet_by_id) != set(EXPECTED):
        errors.append("packet task-ID coverage mismatch")
    for task_id, expected in EXPECTED.items():
        task = tasks_by_id.get(task_id)
        record = packet_by_id.get(task_id)
        frozen = shortlist_by_key.get(("C1", expected["word"], expected["pos"]))
        if not task or not record or not frozen:
            errors.append(f"{task_id}: task, packet or frozen shortlist row missing")
            continue
        for field, value in (("headword", expected["word"]), ("part_of_speech", expected["pos"]),
                             ("level", "C1"), ("source_index", expected["index"]),
                             ("source_blob_sha", expected["source_blob_sha"]),
                             ("shortlist_blob_sha", SHORTLIST_SHA)):
            if task.get(field) != value:
                errors.append(f"{task_id}: task {field} mismatch")
        if not task_source_fields_match(packet, task_id, task):
            errors.append(f"{task_id}: review-task source pointers must match the dated non-independent packet context")
        if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False:
            errors.append(f"{task_id}: review task must remain pending and unapproved")
        if task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None or task.get("reviewer_assigned") is not None:
            errors.append(f"{task_id}: reviewer identity, assignment and signature must not be fabricated")
        for field in PENDING_FIELDS:
            if task.get(field) != "PENDING":
                errors.append(f"{task_id}: {field} must remain pending")
        if frozen.get("editorial_hold") is not True or frozen.get("release_approved") is not False:
            errors.append(f"{task_id}: shortlist editorial hold/approval boundary changed")
        for field in ("reviewed_english", "reviewed_burmese", "reviewed_example", "reviewed_level", "reviewed_pronunciation"):
            if frozen.get(field) is not False:
                errors.append(f"{task_id}: frozen shortlist {field} must remain false")
        snapshot = record.get("shortlist_snapshot", {})
        for field in ("english_definition", "burmese_meaning", "example_sentence"):
            if snapshot.get(field) != frozen.get(field):
                errors.append(f"{task_id}: packet frozen {field} differs from shortlist")
        if record.get("headword") != expected["word"] or record.get("part_of_speech") != expected["pos"] or record.get("level") != "C1":
            errors.append(f"{task_id}: packet headword/POS/level mismatch")
        if record.get("source_index") != expected["index"] or record.get("source_blob_sha") != expected["source_blob_sha"]:
            errors.append(f"{task_id}: packet source provenance mismatch")
        if record.get("cefr_disposition") != {
            "CEFR1000-C1-0804": "C1_PROVISIONAL_CHALLENGED_BY_CAMBRIDGE_AND_OXFORD_B1_NOUN_EVIDENCE_HOLD",
            "CEFR1000-C1-0809": "C1_PROVISIONAL_CHALLENGED_BY_CAMBRIDGE_AND_OXFORD_B2_ADJECTIVE_EVIDENCE_HOLD",
            "CEFR1000-C1-0815": "C1_CAMBRIDGE_EXACT_SENSE_VS_OXFORD_B2_HEADWORD_POS_LEVEL_CONFLICT_HOLD",
        }[task_id]:
            errors.append(f"{task_id}: CEFR disposition changed")
        sources = record.get("source_evidence")
        if not isinstance(sources, list) or len(sources) != len(expected["records"]):
            errors.append(f"{task_id}: source evidence record count mismatch")
            continue
        observed_urls = []
        for src, expected_src in zip(sources, expected["records"]):
            label, scope, search_ref, open_status = expected_src
            observed_urls.append(src.get("url"))
            if (src.get("exact_headword") != expected["word"] or src.get("surface_form") != expected["word"]
                    or src.get("exact_part_of_speech") != expected["pos"] or src.get("cefr_label") != label
                    or src.get("cefr_scope") != scope or src.get("source_search_result_ref") != search_ref
                    or src.get("direct_open_status") != open_status or src.get("direct_page_opened") is not False
                    or src.get("retrieval_method") != "SEARCH_INDEXED_EXTRACT" or src.get("observed_on") != OBSERVED
                    or src.get("publisher_source") is not True or not valid_https(src.get("url"))):
                errors.append(f"{task_id}: source evidence provenance/sense/POS/level scope mismatch")
            if not isinstance(src.get("publisher"), str) or not src["publisher"].strip():
                errors.append(f"{task_id}: source publisher missing")
        if observed_urls != expected["urls"]:
            errors.append(f"{task_id}: packet source URL order/coverage mismatch")

    if tasks_doc.get("independently_approved_by_level") != dict.fromkeys(("A1","A2","B1","B2","C1"),0):
        errors.append("review task independent approval counts must remain zero")
    if shortlist.get("independently_approved_by_level") != dict.fromkeys(("A1","A2","B1","B2","C1"),0):
        errors.append("shortlist independent approval counts must remain zero")
    return errors

def audit(root: Path = ROOT) -> list[str]:
    try:
        raw_shortlist = (root / SHORTLIST_PATH).read_bytes()
        raw_tasks = (root / TASKS_PATH).read_bytes()
        shortlist = json.loads(raw_shortlist)
        tasks_doc = json.loads(raw_tasks)
        packet = json.loads((root / PACKET_PATH).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return [f"cannot load C1 level-conflict evidence: {exc}"]
    entries = shortlist.get("entries")
    task_rows = tasks_doc.get("tasks")
    if not isinstance(entries, list) or len(entries) != 1000 or not isinstance(task_rows, list) or len(task_rows) != 1000:
        return ["frozen shortlist and review tasks must each contain exactly 1000 rows"]
    return audit_data(shortlist, tasks_doc, packet, git_blob_sha(raw_shortlist), git_blob_sha(raw_tasks))

if __name__ == "__main__":
    problems = audit()
    if problems:
        for problem in problems:
            print("C1 LEVEL-CONFLICT AUDIT FAIL:", problem)
        raise SystemExit(1)
    print("C1 signature/diverse/neutral author-side provenance audit passed; no review or approval implied.")
