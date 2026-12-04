#!/usr/bin/env python3
"""Synthetic negative tests for CEFR-1000 evidence-note provenance validation."""
from pathlib import Path
import copy
import json
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from validate_cefr1000_evidence_notes import (  # noqa: E402
    validate_note_text,
    validate_a1_yes_no_packet,
    validate_source_register,
)

PACKET = json.loads((ROOT / "draft/CEFR-1000-EVIDENCE-2026-11-30-A1-YES-TO-NOT-EXACT-SENSE-TRIAGE.json").read_text(encoding="utf-8"))
SOURCE_REGISTER = json.loads((ROOT / "draft/CEFR-1000-SOURCE-EVIDENCE-REGISTER.json").read_text(encoding="utf-8"))
SHORTLIST = json.loads((ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json").read_text(encoding="utf-8"))
TASKS_DATA = json.loads((ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json").read_text(encoding="utf-8"))
TASK_BY_ID = {item["task_id"]: item for item in TASKS_DATA["tasks"]}

TASKS = {
    "CEFR1000-A1-0001": {
        "task_id": "CEFR1000-A1-0001",
        "level": "A1",
        "headword": "book",
        "approval": False,
    }
}
VALID = """# CEFR-1000 author-side evidence
**Observed:** 2026-11-29
**Scope:** Author-side source research only; this is not an independent review or approval.
Shortlist blob SHA: `aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa`
Task: CEFR1000-A1-0001
Source: https://dictionary.cambridge.org/dictionary/learner-english/book
"""
LEGACY_VALID = """# Author-side evidence
Observed Cambridge search extracts on 2026-11-24.
Not independent human review; no approval or audio listening implied.
Source shortlist blob 475e68ae17ab97bd937e73e5ce4794e0dcd76551.
Source: https://dictionary.cambridge.org/dictionary/learner-english/book
Task: CEFR1000-A1-0001
"""
AUTHOR_COLLECTED_VALID = """# Evidence
**Observation date:** 2026-11-28
Author-collected dictionary evidence only; not an independent vocabulary review or approval.
Provenance SHA: `bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb`
Source: https://dictionary.cambridge.org/dictionary/learner-english/book
"""


class EvidenceNoteTests(unittest.TestCase):
    def test_valid_author_side_note_passes(self):
        self.assertEqual(validate_note_text(VALID, TASKS), [])

    def test_historical_observed_date_and_human_review_disclaimer_pass(self):
        self.assertEqual(validate_note_text(LEGACY_VALID, TASKS), [])

    def test_author_collected_and_observation_date_conventions_pass(self):
        self.assertEqual(validate_note_text(AUTHOR_COLLECTED_VALID, TASKS), [])

    def test_missing_observation_date_fails(self):
        self.assertTrue(any("observation date" in x for x in validate_note_text(
            VALID.replace("**Observed:** 2026-11-29", ""), TASKS
        )))

    def test_missing_source_url_fails(self):
        self.assertTrue(any("source URL" in x for x in validate_note_text(
            VALID.replace("https://dictionary.cambridge.org/dictionary/learner-english/book", ""), TASKS
        )))

    def test_missing_provenance_sha_fails(self):
        self.assertTrue(any("provenance SHA" in x for x in validate_note_text(
            VALID.replace("a" * 40, "not-a-sha"), TASKS
        )))

    def test_missing_non_independent_disclaimer_fails(self):
        self.assertTrue(any("not independent signoff" in x for x in validate_note_text(
            VALID.replace("this is not an independent review or approval", "review notes"), TASKS
        )))

    def test_missing_author_side_scope_fails(self):
        self.assertTrue(any("author-side scope" in x for x in validate_note_text(
            VALID.replace("author-side", "editorial").replace("Author-side", "editorial"), TASKS
        )))

    def test_unknown_task_id_fails(self):
        self.assertTrue(any("unknown review task" in x for x in validate_note_text(
            VALID.replace("CEFR1000-A1-0001", "CEFR1000-A2-0001"), TASKS
        )))

    def test_task_level_mismatch_fails(self):
        altered = {"CEFR1000-A2-0001": {"task_id": "CEFR1000-A2-0001", "level": "A1"}}
        self.assertTrue(any("task-level mismatch" in x for x in validate_note_text(
            VALID.replace("CEFR1000-A1-0001", "CEFR1000-A2-0001"), altered
        )))

    def test_invalid_date_fails(self):
        self.assertTrue(any("invalid observation date" in x for x in validate_note_text(
            VALID.replace("2026-11-29", "2026-19-45"), TASKS
        )))


class SourceRegisterTests(unittest.TestCase):
    def validate(self, register=None, shortlist=None, tasks=None):
        return validate_source_register(
            copy.deepcopy(SOURCE_REGISTER if register is None else register),
            copy.deepcopy(SHORTLIST if shortlist is None else shortlist),
            dict(TASK_BY_ID if tasks is None else tasks),
        )

    def test_search_indexed_register_passes_without_independent_approval(self):
        self.assertEqual(self.validate(), [])

    def test_direct_page_inspection_cannot_be_claimed(self):
        register = copy.deepcopy(SOURCE_REGISTER)
        register["source_access_policy"]["direct_page_inspection"] = True
        self.assertTrue(any("direct publisher-page inspection" in e for e in self.validate(register=register)))

    def test_single_record_cannot_claim_direct_inspection_or_approval(self):
        register = copy.deepcopy(SOURCE_REGISTER)
        register["records"][0]["direct_page_inspection"] = True
        self.assertTrue(any("search-index access limitation" in e for e in self.validate(register=register)))
        register = copy.deepcopy(SOURCE_REGISTER)
        register["records"][0]["independent_approval"] = True
        self.assertTrue(any("cannot claim independent approval" in e for e in self.validate(register=register)))

    def test_task_identity_must_match_frozen_headword_and_level(self):
        register = copy.deepcopy(SOURCE_REGISTER)
        register["records"][0]["headword"] = "different"
        self.assertTrue(any("task/headword/POS mismatch" in e for e in self.validate(register=register)))

    def test_task_url_and_date_must_match_register(self):
        register = copy.deepcopy(SOURCE_REGISTER)
        register["records"][0]["source_url"] = "https://dictionary.cambridge.org/dictionary/english/not-water"
        self.assertTrue(any("URL must be the Cambridge publisher entry" in e for e in self.validate(register=register)))

    def test_editorial_hold_cannot_be_lifted_by_source_lead(self):
        shortlist = copy.deepcopy(SHORTLIST)
        word = SOURCE_REGISTER["records"][0]["headword"]
        next(row for row in shortlist["entries"] if row["word"] == word)["editorial_hold"] = False
        self.assertTrue(any("cannot lift editorial hold" in e for e in self.validate(shortlist=shortlist)))

    def test_source_cefr_conflicts_are_retained_not_auto_rejected(self):
        self.assertEqual(self.validate(), [])

    def test_author_source_lead_cannot_mark_task_approved(self):
        tasks = dict(TASK_BY_ID)
        task_id = SOURCE_REGISTER["records"][0]["task_id"]
        tasks[task_id] = dict(tasks[task_id], approval=True)
        self.assertTrue(any("task must remain pending" in e for e in self.validate(tasks=tasks)))

    def test_register_inventory_includes_appended_a2_source_leads(self):
        self.assertEqual(len(SOURCE_REGISTER["records"]), 34)
        self.assertEqual(SOURCE_REGISTER["summary"]["records"], 34)
        self.assertEqual(SOURCE_REGISTER["summary"]["records_by_shortlist_level"]["A2"], 15)
        self.assertEqual(SOURCE_REGISTER["summary"]["explicit_label_matches"], 23)
        self.assertEqual(SOURCE_REGISTER["summary"]["explicit_label_mismatches"], 7)
        self.assertEqual(SOURCE_REGISTER["summary"]["independently_approved"], 0)
        self.assertEqual(self.validate(), [])

    def test_c2_publisher_label_is_a_valid_explicit_cefr_conflict(self):
        civilian = next(r for r in SOURCE_REGISTER["records"] if r["headword"] == "civilian")
        dignity = next(r for r in SOURCE_REGISTER["records"] if r["headword"] == "dignity")
        self.assertEqual(civilian["source_cefr_label"], "C2")
        self.assertEqual(dignity["source_cefr_label"], "C2")
        self.assertEqual(self.validate(), [])

    def test_source_register_summary_count_must_match_inventory(self):
        register = copy.deepcopy(SOURCE_REGISTER)
        register["summary"]["records"] -= 1
        self.assertTrue(any("summary record count mismatch" in e for e in self.validate(register=register)))

    def test_mixed_observation_dates_are_valid_when_each_task_matches(self):
        dates = {record["source_observed_on"] for record in SOURCE_REGISTER["records"]}
        self.assertEqual(dates, {"2026-11-30", "2026-12-01", "2026-12-02", "2026-12-04"})
        self.assertEqual(self.validate(), [])

    def test_record_observation_date_must_match_its_task(self):
        register = copy.deepcopy(SOURCE_REGISTER)
        register["records"][-1]["source_observed_on"] = "2026-11-29"
        self.assertTrue(any("invalid/mismatched observation date" in e for e in self.validate(register=register)))


class A1YesNoPacketTests(unittest.TestCase):
    def validate(self, packet=None, shortlist=None, tasks=None):
        return validate_a1_yes_no_packet(
            copy.deepcopy(PACKET if packet is None else packet),
            copy.deepcopy(SHORTLIST if shortlist is None else shortlist),
            dict(TASK_BY_ID if tasks is None else tasks),
        )

    def test_current_twenty_record_packet_matches_frozen_tasks(self):
        self.assertEqual(self.validate(), [])

    def test_wrong_cambridge_host_fails(self):
        packet = copy.deepcopy(PACKET)
        packet["entries"][0]["cambridge"]["url"] = "https://example.com/dictionary/english/yes"
        self.assertTrue(any("Cambridge publisher URL invalid" in e for e in self.validate(packet=packet)))

    def test_word_level_conflict_cannot_be_promoted_as_exact_sense_approval(self):
        packet = copy.deepcopy(PACKET)
        packet["entries"][0]["oxford_3000"]["exact_sense_verified"] = True
        self.assertTrue(any("must not be represented as exact-sense approval" in e for e in self.validate(packet=packet)))

    def test_cambridge_indexed_lead_cannot_be_claimed_independently_verified(self):
        packet = copy.deepcopy(PACKET)
        packet["entries"][0]["cambridge"]["independent_verification"] = True
        self.assertTrue(any("must remain unverified independently" in e for e in self.validate(packet=packet)))

    def test_cross_level_task_identity_mismatch_fails(self):
        packet = copy.deepcopy(PACKET)
        packet["entries"][0]["headword"] = "different"
        self.assertTrue(any("task/headword/POS mismatch" in e for e in self.validate(packet=packet)))

    def test_missing_record_fails_exact_coverage(self):
        packet = copy.deepcopy(PACKET)
        packet["entries"].pop()
        self.assertTrue(any("exactly 20" in e or "coverage mismatch" in e for e in self.validate(packet=packet)))

    def test_editorial_hold_cannot_be_lifted_by_author_side_packet(self):
        shortlist = copy.deepcopy(SHORTLIST)
        next(e for e in shortlist["entries"] if e["word"] == "yes")["editorial_hold"] = False
        self.assertTrue(any("editorial hold changed" in e for e in self.validate(shortlist=shortlist)))

    def test_task_cannot_be_marked_approved_by_research_packet(self):
        tasks = dict(TASK_BY_ID)
        tasks["CEFR1000-A1-0015"] = dict(tasks["CEFR1000-A1-0015"], approval=True)
        self.assertTrue(any("no longer pending" in e for e in self.validate(tasks=tasks)))

    def test_thank_phrase_boundary_is_mandatory(self):
        packet = copy.deepcopy(PACKET)
        packet["entries"][5]["cambridge"]["sense_lead"] = "A1 source for the verb."
        self.assertTrue(any("thank packet must explicitly distinguish" in e for e in self.validate(packet=packet)))

    def test_production_deployment_must_remain_false(self):
        packet = copy.deepcopy(PACKET)
        packet["release_boundary"]["production_deployment"] = True
        self.assertTrue(any("production_deployment must remain False" in e for e in self.validate(packet=packet)))




if __name__ == "__main__":
    unittest.main(verbosity=2)
