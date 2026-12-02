from __future__ import annotations

import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "qa"))
from audit_cefr1000_a2_noun_function_word_exact_sense import (  # noqa: E402
    EXPECTED_PACKET_BLOB, EXPECTED_SHORTLIST_BLOB, EXPECTED_TASKS_BLOB,
    REVIEW_FIELDS, audit_documents, git_blob_sha,
)

SHORTLIST_PATH = ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH = ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-02-A2-NOUN-FUNCTION-WORD-EXACT-SENSE-TRIAGE.json"


def read(path):
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def find_record(packet, word):
    return next(r for r in packet["records"] if r["headword"] == word)


def find_entry(shortlist, word):
    return next(e for e in shortlist["entries"] if e["level"] == "A2" and e["word"] == word)


def find_task(tasks, task_id):
    return next(t for t in tasks["tasks"] if t["task_id"] == task_id)


class A2NounFunctionWordExactSenseTests(unittest.TestCase):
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

    def test_author_side_status_cannot_be_promoted(self):
        self.assert_rejected(lambda s, t, p: p.update(status="INDEPENDENTLY_VERIFIED"),
                             "author-side research only")

    def test_observation_date_is_frozen(self):
        self.assert_rejected(lambda s, t, p: p.update(observed_on="2026-12-03"),
                             "observation date")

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

    def test_duplicate_task_id_is_rejected(self):
        self.assert_rejected(lambda s, t, p: p["records"][1].update(task_id=p["records"][0]["task_id"]),
                             "duplicate canonical task ID")

    def test_missing_word_is_rejected(self):
        self.assert_rejected(lambda s, t, p: p["records"].pop(),
                             "exactly ten research records")

    def test_unknown_task_id_is_rejected(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "season").update(task_id="CEFR1000-A2-9999"),
                             "canonical task ID mismatch")

    def test_word_level_linkage_is_checked(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "season").update(level="B1"),
                             "frozen provisional A2 level")

    def test_part_of_speech_linkage_is_checked(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "season").update(part_of_speech="verb"),
                             "packet POS mismatch")

    def test_english_snapshot_is_frozen(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "season")["frozen_shortlist"].update(
            english_definition="An altered definition."), "frozen english_definition snapshot")

    def test_myanmar_snapshot_is_frozen(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "season")["frozen_shortlist"].update(
            burmese_meaning="ပြောင်းထားသောအဓိပ္ပာယ်"), "frozen burmese_meaning snapshot")

    def test_example_snapshot_is_frozen(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "season")["frozen_shortlist"].update(
            example_sentence="A changed example."), "frozen example snapshot")

    def test_editorial_hold_cannot_be_removed(self):
        self.assert_rejected(lambda s, t, p: find_entry(s, "season").update(editorial_hold=False),
                             "editorial hold was removed")

    def test_each_shortlist_review_flag_stays_false(self):
        self.assert_rejected(lambda s, t, p: find_entry(s, "season").update(reviewed_burmese=True),
                             "shortlist reviewed_burmese must remain false")

    def test_task_must_remain_pending(self):
        self.assert_rejected(lambda s, t, p: find_task(t, "CEFR1000-A2-0228").update(
            review_status="APPROVED"), "task is not pending")

    def test_task_approval_must_remain_false(self):
        self.assert_rejected(lambda s, t, p: find_task(t, "CEFR1000-A2-0228").update(approval=True),
                             "task approval must remain false")

    def test_reviewer_identity_and_signature_must_remain_empty(self):
        self.assert_rejected(lambda s, t, p: find_task(t, "CEFR1000-A2-0228").update(
            reviewer_identity="author"), "reviewer identity/signature")

    def test_all_review_dimensions_remain_pending(self):
        for field in REVIEW_FIELDS:
            with self.subTest(field=field):
                self.assert_rejected(lambda s, t, p, f=field: find_task(t, "CEFR1000-A2-0228").update({f: "APPROVED"}),
                                     f"task {field} must remain PENDING")

    def test_canonical_task_source_fields_remain_unchanged(self):
        self.assert_rejected(lambda s, t, p: find_task(t, "CEFR1000-A2-0228").update(
            source_evidence_urls=["https://example.invalid"]), "canonical task source fields changed")

    def test_cambridge_publisher_is_required(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "season")["source_observations"][0].update(
            publisher="Unrelated publisher"), "Cambridge observation")

    def test_cambridge_url_must_be_official(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "season")["source_observations"][0].update(
            source_url="https://example.invalid/season"), "Cambridge observation")

    def test_cambridge_date_is_required(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "season")["source_observations"][0].update(
            observed_on="2026-11-30"), "Cambridge observation date")

    def test_cambridge_capture_method_is_explicit(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "season")["source_observations"][0].update(
            capture_method="DIRECT_PAGE_INSPECTION"), "Cambridge capture method")

    def test_cambridge_direct_access_is_not_overstated(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "season")["source_observations"][0].update(
            direct_page_access="SUCCESS"), "Cambridge direct-page access")

    def test_cambridge_exact_sense_label_is_checked(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "season")["source_observations"][0][
            "sense_level_observations"][0].update(cefr_label="A2"), "Cambridge exact-sense")

    def test_oxford_publisher_is_required(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "season")["source_observations"][1].update(
            publisher="Unrelated publisher"), "Oxford observation")

    def test_oxford_pdf_url_is_pinned(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "season")["source_observations"][1].update(
            source_url="https://example.invalid/oxford.pdf"), "Oxford observation")

    def test_oxford_date_is_required(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "season")["source_observations"][1].update(
            observed_on="2026-11-30"), "Oxford observation")

    def test_oxford_direct_pdf_access_is_required(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "season")["source_observations"][1].update(
            direct_page_access="NOT_OPENED"), "Oxford observation date/direct PDF")

    def test_oxford_evidence_scope_must_not_claim_exact_sense(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "season")["source_observations"][1].update(
            evidence_scope="EXACT_SENSE_CERTIFICATION"), "Oxford evidence must remain")

    def test_oxford_cefr_label_is_checked(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "season")["source_observations"][1].update(
            cefr_label="B1"), "Oxford CEFR label")

    def test_oxford_line_reference_is_checked(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "season")["source_observations"][1].update(
            line_reference=1), "Oxford CEFR label")

    def test_cross_publisher_conflict_flag_is_checked(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "season").update(
            cross_publisher_level_disagreement=False), "cross-publisher disagreement flag")

    def test_example_alignment_prompt_is_required(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "offer").update(
            example_sense_alignment=""), "bilingual/example editorial prompts")

    def test_myanmar_prompt_is_required(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "offer").update(
            myanmar_editorial_prompt=""), "bilingual/example editorial prompts")

    def test_wordnet_mapping_is_not_claimed(self):
        self.assert_rejected(lambda s, t, p: p["historical_wordnet"].update(
            synset_mapping_performed=True), "historical WordNet")

    def test_named_entity_screen_is_not_claimed_comprehensive(self):
        self.assert_rejected(lambda s, t, p: p["named_entity_screen"].update(
            status="COMPREHENSIVE_COMPLETE"), "named-entity screening")

    def test_independent_signoff_is_not_claimed(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "season").update(
            independent_signoff=True), "independent reviewer/signoff")

    def test_record_approval_is_not_claimed(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "season").update(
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
        self.assert_rejected(lambda s, t, p: find_record(p, "season").update(
            independent_review_status="REVIEWED"), "independent review must remain NOT_REVIEWED")

    def test_each_record_has_two_source_observations(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "season").update(
            source_observations=[]), "exactly two publisher observations")

    def test_oxford_section_label_is_checked(self):
        self.assert_rejected(lambda s, t, p: find_record(p, "season")["source_observations"][1].update(
            section_label="C1"), "Oxford section label")

    def test_source_access_limitation_is_explicit(self):
        self.assert_rejected(lambda s, t, p: p["source_access_limitations"].update(
            cambridge="Direct pages all succeeded"), "Cambridge direct-page access limitation")

    def test_independent_approval_count_is_not_changed(self):
        self.assert_rejected(lambda s, t, p: p["release_boundary"].update(independent_approvals=10),
                             "editorial hold and zero approvals")


if __name__ == "__main__":
    unittest.main(verbosity=2)
