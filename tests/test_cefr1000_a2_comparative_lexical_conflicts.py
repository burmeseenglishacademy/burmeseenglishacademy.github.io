from __future__ import annotations

import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "qa"))
from audit_cefr1000_a2_comparative_lexical_conflicts import (  # noqa: E402
    EXPECTED_PACKET_BLOB, EXPECTED_SHORTLIST_BLOB, EXPECTED_TASKS_BLOB,
    REVIEW_FIELDS, audit_documents, git_blob_sha,
)

SHORTLIST_PATH = ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH = ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-02-A2-COMPARATIVE-LEXICAL-CONFLICTS-TRIAGE.json"


def read(path):
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def find_record(packet, word):
    return next(r for r in packet["records"] if r["headword"] == word)


def find_entry(shortlist, word):
    return next(e for e in shortlist["entries"] if e["level"] == "A2" and e["word"] == word)


def find_task(tasks, task_id):
    return next(t for t in tasks["tasks"] if t["task_id"] == task_id)


class A2ComparativeLexicalConflictTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shortlist = read(SHORTLIST_PATH)
        cls.tasks = read(TASKS_PATH)
        cls.packet = read(PACKET_PATH)
        cls.shortlist_blob = git_blob_sha(SHORTLIST_PATH)
        cls.tasks_blob = git_blob_sha(TASKS_PATH)
        cls.packet_blob = git_blob_sha(PACKET_PATH)

    def documents(self):
        return (copy.deepcopy(self.shortlist), copy.deepcopy(self.tasks),
                copy.deepcopy(self.packet))

    def assert_rejected(self, mutate, expected_text):
        shortlist, tasks, packet = self.documents()
        mutate(shortlist, tasks, packet)
        errors = audit_documents(shortlist, tasks, packet,
                                 self.shortlist_blob, self.tasks_blob, self.packet_blob)
        self.assertTrue(any(expected_text in error for error in errors), errors)

    def test_frozen_packet_passes(self):
        self.assertEqual(self.shortlist_blob, EXPECTED_SHORTLIST_BLOB)
        self.assertEqual(self.tasks_blob, EXPECTED_TASKS_BLOB)
        self.assertEqual(self.packet_blob, EXPECTED_PACKET_BLOB)
        self.assertEqual(audit_documents(self.shortlist, self.tasks, self.packet,
                                         self.shortlist_blob, self.tasks_blob,
                                         self.packet_blob), [])

    def test_superseded_scope_is_rejected(self):
        self.assert_rejected(lambda s, t, p: p.update(project_scope="SUPERSEDED_5000"),
                             "project scope")

    def test_review_status_cannot_be_promoted(self):
        self.assert_rejected(lambda s, t, p: p.update(status="INDEPENDENTLY_VERIFIED"),
                             "author-side research only")

    def test_shortlist_blob_pin_is_fail_closed(self):
        self.assert_rejected(lambda s, t, p: p.update(shortlist_blob_sha="0" * 40),
                             "shortlist blob SHA")

    def test_task_blob_pin_is_fail_closed(self):
        self.assert_rejected(lambda s, t, p: p.update(review_tasks_blob_sha="0" * 40),
                             "review-task blob SHA")

    def test_packet_blob_pin_is_fail_closed(self):
        errors = audit_documents(self.shortlist, self.tasks, self.packet,
                                  self.shortlist_blob, self.tasks_blob, "0" * 40)
        self.assertTrue(any("research packet blob SHA" in e for e in errors), errors)

    def test_review_tasks_must_retain_shortlist_pointer(self):
        self.assert_rejected(lambda s, t, p: t.update(source_shortlist_blob_sha="0" * 40),
                             "review tasks no longer point")

    def test_200_per_level_target_is_preserved(self):
        self.assert_rejected(lambda s, t, p: p["counts_by_level"].update(A2=199),
                             "200-per-level")

    def test_zero_approvals_are_preserved(self):
        self.assert_rejected(lambda s, t, p: p["independently_approved_by_level"].update(A2=1),
                             "zero independent approvals")

    def test_exact_ten_records_are_required(self):
        self.assert_rejected(lambda s, t, p: p["records"].pop(),
                             "exactly ten research records")

    def test_duplicate_headword_is_rejected(self):
        self.assert_rejected(lambda s, t, p: p["records"].append(copy.deepcopy(p["records"][0])),
                             "duplicate headword")

    def test_missing_word_is_rejected(self):
        self.assert_rejected(lambda s, t, p: p["records"].pop(),
                             "exactly ten research records")

    def test_duplicate_task_id_is_rejected(self):
        self.assert_rejected(lambda s, t, p: p["records"][1].update(task_id=p["records"][0]["task_id"]),
                             "duplicate canonical task ID")

    def test_unknown_task_id_is_rejected(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "better").update(task_id="CEFR1000-A2-9999"),
                             "canonical task ID mismatch")

    def test_word_level_linkage_is_checked(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "better").update(level="B1"),
                             "frozen provisional A2 level")

    def test_part_of_speech_linkage_is_checked(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "better").update(part_of_speech="noun"),
                             "packet POS mismatch")

    def test_english_snapshot_is_frozen(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "better")["frozen_shortlist"].update(
            english_definition="An altered definition."), "frozen english_definition snapshot")

    def test_myanmar_snapshot_is_frozen(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "better")["frozen_shortlist"].update(
            burmese_meaning="ပြောင်းထားသောအဓိပ္ပာယ်"), "frozen burmese_meaning snapshot")

    def test_example_snapshot_is_frozen(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "better")["frozen_shortlist"].update(
            example_sentence="A changed example."), "frozen example snapshot")

    def test_editorial_hold_cannot_be_removed(self):
        self.assert_rejected(lambda s, t, p: find_entry(s, "better").update(editorial_hold=False),
                             "editorial hold was removed")

    def test_each_shortlist_review_flag_stays_false(self):
        for field in ("reviewed_english", "reviewed_burmese", "reviewed_example",
                      "reviewed_level", "reviewed_pronunciation", "release_approved"):
            with self.subTest(field=field):
                self.assert_rejected(lambda s, t, p, f=field: find_entry(s, "better").update({f: True}),
                                     f"{field} must remain false")

    def test_task_must_remain_pending(self):
        self.assert_rejected(lambda s, t, p: find_task(t, "CEFR1000-A2-0206").update(
            review_status="REVIEWED"), "not pending independent review")

    def test_task_approval_cannot_be_true(self):
        self.assert_rejected(lambda s, t, p: find_task(t, "CEFR1000-A2-0206").update(
            approval=True), "task approval must remain false")

    def test_reviewer_identity_must_be_empty(self):
        self.assert_rejected(lambda s, t, p: find_task(t, "CEFR1000-A2-0206").update(
            reviewer_identity="invented-reviewer"), "reviewer identity/signature")

    def test_reviewer_signature_must_be_empty(self):
        self.assert_rejected(lambda s, t, p: find_task(t, "CEFR1000-A2-0206").update(
            reviewer_signed_at="2026-12-02T00:00:00Z"), "reviewer identity/signature")

    def test_every_task_review_dimension_stays_pending(self):
        for field in REVIEW_FIELDS:
            with self.subTest(field=field):
                self.assert_rejected(lambda s, t, p, f=field: find_task(t, "CEFR1000-A2-0206").update({f: "PASS"}),
                                     f"{field} must remain PENDING")

    def test_exactly_two_source_observations_are_required(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "better")["source_observations"].pop(),
                             "exactly two publisher observations")

    def test_cambridge_must_be_official(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "better")["source_observations"][0].update(
            source_url="https://example.org/fake"), "official Cambridge Dictionary URL")

    def test_cambridge_observation_date_is_required(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "better")["source_observations"][0].update(
            observed_on=None), "Cambridge observation date")

    def test_cambridge_capture_method_is_not_direct_inspection(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "better")["source_observations"][0].update(
            capture_method="DIRECT_PAGE_INSPECTION"), "capture method")

    def test_cambridge_access_is_not_overstated(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "better")["source_observations"][0].update(
            direct_page_access="DIRECTLY_OPENED"), "direct-page access")

    def test_cambridge_exact_sense_labels_are_required(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "better")["source_observations"][0].update(
            sense_level_observations=[]), "exact-sense label observations missing")

    def test_oxford_must_use_official_pdf(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "better")["source_observations"][1].update(
            source_url="https://example.org/oxford"), "official CEFR PDF")

    def test_oxford_direct_pdf_provenance_is_required(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "better")["source_observations"][1].update(
            direct_page_access="NOT_OPENED"), "Oxford observation date/direct PDF provenance")

    def test_oxford_must_remain_headword_pos_only(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "better")["source_observations"][1].update(
            evidence_scope="EXACT_SENSE_CEFR_CERTIFICATION"), "headword/POS-only")

    def test_oxford_line_reference_is_required(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "better")["source_observations"][1].update(
            line_reference=None), "Oxford CEFR label or PDF line reference")

    def test_historical_wordnet_mapping_is_not_claimed(self):
        self.assert_rejected(lambda s, t, p: p["historical_wordnet"].update(
            synset_mapping_performed=True), "WordNet mapping")

    def test_named_entity_screen_is_not_claimed_complete(self):
        self.assert_rejected(lambda s, t, p: p["named_entity_screen"].update(
            status="COMPREHENSIVE_COMPLETE"), "named-entity screening")

    def test_independent_signoff_is_not_claimed(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "better").update(
            independent_signoff=True), "independent reviewer/signoff")

    def test_record_approval_is_not_claimed(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "better").update(
            release_approval=True), "release approval must remain false")

    def test_audio_and_device_gates_remain_false(self):
        for field in ("audio_generated", "audio_listened",
                      "physical_iphone_safari_review", "production_deployment"):
            with self.subTest(field=field):
                self.assert_rejected(lambda s, t, p, f=field: p["release_boundary"].update({f: True}),
                                     f"release boundary {field}")

    def test_research_packet_does_not_claim_shortlist_or_task_mutation(self):
        for field in ("shortlist_modified", "review_tasks_modified"):
            with self.subTest(field=field):
                self.assert_rejected(lambda s, t, p, f=field: p["release_boundary"].update({f: True}),
                                     f"release boundary {field}")

    def test_all_records_remain_unreviewed(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "side").update(
            independent_review_status="REVIEWED"), "independent review must remain NOT_REVIEWED")


if __name__ == "__main__":
    unittest.main(verbosity=2)
