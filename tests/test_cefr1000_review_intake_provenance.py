"""Fail-closed provenance and review-intake consistency checks for CEFR-1000.

Structural checks only: never certify linguistic accuracy or independent approval.
"""
import copy
import hashlib
import json
from pathlib import Path
import unittest
from datetime import date
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
LEVELS = ("A1", "A2", "B1", "B2", "C1")
SHORTLIST_PATH = ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH = ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"


def git_blob_sha(payload):
    return hashlib.sha1(b"blob " + str(len(payload)).encode("ascii") + b"\0" + payload).hexdigest()


def source_evidence_problem(task):
    urls = task.get("source_evidence_urls")
    observed = task.get("source_observed_on")
    if not isinstance(urls, list):
        return "source_evidence_urls must be a list"
    if not urls:
        return None if observed is None else "source_observed_on must be null when no source URLs are present"
    if not all(isinstance(value, str) for value in urls):
        return "source_evidence_urls must contain only valid, non-placeholder HTTPS URLs"
    if len(urls) != len(set(urls)):
        return "source_evidence_urls must not contain duplicates"
    for value in urls:
        parsed = urlparse(value)
        host = (parsed.hostname or "").lower()
        placeholder = (host in {"example.com", "example.org", "example.net", "localhost"}
                       or host.endswith((".example.com", ".example.org", ".example.net",
                                         ".invalid", ".test", ".localhost")))
        if parsed.scheme != "https" or not host or placeholder or parsed.username or parsed.password:
            return "source_evidence_urls must contain only valid, non-placeholder HTTPS URLs"
    try:
        date.fromisoformat(observed)
    except (TypeError, ValueError):
        return "source_observed_on must be a valid ISO date when source URLs are present"
    return None


def audit(shortlist, intake, actual_blob_sha):
    errors = []
    entries, tasks = shortlist.get("entries"), intake.get("tasks")
    if not isinstance(entries, list) or not isinstance(tasks, list):
        return ["entries and tasks must be lists"]
    if len(entries) != 1000 or len(tasks) != 1000:
        errors.append("exactly 1000 shortlist entries and 1000 review tasks required")
    if intake.get("source_shortlist_blob_sha") != actual_blob_sha:
        errors.append("intake source shortlist Git blob SHA mismatch")
    if any(x.get("independently_approved_by_level") != dict.fromkeys(LEVELS, 0)
           for x in (shortlist, intake)):
        errors.append("provisional independent approval counts must remain zero")
    notice = str(intake.get("notice", ""))
    if "author-side research leads" not in notice or "do not constitute direct publisher-page verification" not in notice:
        errors.append("intake notice does not distinguish source leads from independent verification")
    if any(x.get("counts_by_level") != dict.fromkeys(LEVELS, 200)
           for x in (shortlist, intake)):
        errors.append("declared 200-per-level counts mismatch")
    seen_ids = set()
    for i, (entry, task) in enumerate(zip(entries, tasks), 1):
        if not isinstance(entry, dict) or not isinstance(task, dict):
            errors.append(f"row {i}: invalid record type")
            continue
        level = entry.get("level")
        expected_id = f"CEFR1000-{level}-{i:04d}"
        if task.get("task_id") != expected_id or expected_id in seen_ids:
            errors.append(f"row {i}: task ID mismatch or duplicate")
        seen_ids.add(expected_id)
        for field, counterpart in (("level", "level"), ("word", "headword"),
                                   ("part_of_speech", "part_of_speech"),
                                   ("source_path", "source_path"),
                                   ("source_index", "source_index"),
                                   ("source_blob_sha", "source_blob_sha")):
            if entry.get(field) != task.get(counterpart):
                errors.append(f"row {i}: {field} provenance mismatch")
        if task.get("shortlist_blob_sha") != actual_blob_sha:
            errors.append(f"row {i}: task shortlist blob SHA mismatch")
        if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW":
            errors.append(f"row {i}: unexpected review status")
        if task.get("approval") is not False or task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None:
            errors.append(f"row {i}: unsupported approval or reviewer signoff")
        for field in ("english_definition_review", "myanmar_meaning_review",
                      "original_example_review", "exact_sense_cefr_review",
                      "pronunciation_review"):
            if task.get(field) != "PENDING":
                errors.append(f"row {i}: {field} must be pending")
        source_problem = source_evidence_problem(task)
        if source_problem:
            errors.append(f"row {i}: {source_problem}")
    return errors


class ReviewIntakeProvenanceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = SHORTLIST_PATH.read_bytes()
        cls.shortlist = json.loads(cls.raw)
        cls.intake = json.loads(TASKS_PATH.read_text(encoding="utf-8"))
        cls.sha = git_blob_sha(cls.raw)

    def test_baseline_consistent_but_not_approved(self):
        self.assertEqual(audit(self.shortlist, self.intake, self.sha), [])

    def test_wrong_shortlist_sha_fails(self):
        self.assertTrue(audit(self.shortlist, self.intake, "0" * 40))

    def test_reordered_tasks_fail(self):
        data = copy.deepcopy(self.intake)
        data["tasks"][0], data["tasks"][1] = data["tasks"][1], data["tasks"][0]
        self.assertTrue(audit(self.shortlist, data, self.sha))

    def test_changed_source_index_fails(self):
        data = copy.deepcopy(self.intake)
        data["tasks"][0]["source_index"] = -1
        self.assertTrue(any("provenance mismatch" in e for e in audit(self.shortlist, data, self.sha)))

    def test_fake_reviewer_signoff_fails(self):
        data = copy.deepcopy(self.intake)
        data["tasks"][0]["reviewer_identity"] = "fabricated"
        self.assertTrue(any("unsupported approval" in e for e in audit(self.shortlist, data, self.sha)))

    def test_placeholder_source_lead_fails(self):
        data = copy.deepcopy(self.intake)
        task = next(t for t in data["tasks"] if t["source_evidence_urls"])
        task["source_evidence_urls"] = ["https://example.org/unverified"]
        task["source_observed_on"] = "2026-11-30"
        self.assertTrue(any("non-placeholder HTTPS URLs" in e for e in audit(self.shortlist, data, self.sha)))

    def test_unpaired_source_observation_date_fails(self):
        data = copy.deepcopy(self.intake)
        task = next(t for t in data["tasks"] if not t["source_evidence_urls"])
        task["source_observed_on"] = "2026-11-30"
        self.assertTrue(any("source_observed_on must be null" in e for e in audit(self.shortlist, data, self.sha)))

    def test_incomplete_task_list_fails(self):
        data = copy.deepcopy(self.intake)
        data["tasks"].pop()
        self.assertTrue(any("exactly 1000" in e for e in audit(self.shortlist, data, self.sha)))


if __name__ == "__main__":
    unittest.main()
