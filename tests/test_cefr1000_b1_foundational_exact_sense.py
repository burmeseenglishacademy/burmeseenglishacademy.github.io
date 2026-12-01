#!/usr/bin/env python3
"""Adversarial tests for B1 exact-sense CEFR research provenance."""
from __future__ import annotations

import copy
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "qa"))
from audit_cefr1000_b1_foundational_exact_sense import (
    PACKET_PATH, SHORTLIST_PATH, TASKS_PATH, git_blob_sha, read_json, validate_data,
)


class B1FoundationalExactSenseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shortlist = read_json(SHORTLIST_PATH)
        cls.tasks = read_json(TASKS_PATH)
        cls.packet = read_json(PACKET_PATH)

    def fresh(self):
        return copy.deepcopy(self.shortlist), copy.deepcopy(self.tasks), copy.deepcopy(self.packet)

    def test_packet_is_valid_and_unapproved(self):
        self.assertEqual(validate_data(*self.fresh()), [])

    def test_wordnet_context_is_reference_only(self):
        s, t, p = self.fresh()
        context = p["legacy_wordnet_context"]
        self.assertEqual(context["status"], "OFFICIAL_REFERENCE_CONTEXT_ONLY_NO_HEADWORD_SYNSET_MAPPING_CLAIMED")
        self.assertIs(context["headword_synset_mapping_performed"], False)
        self.assertEqual(context["independent_review_status"], "NOT_REVIEWED")

    def test_fabricated_wordnet_headword_mapping_is_rejected(self):
        s, t, p = self.fresh()
        p["legacy_wordnet_context"]["headword_synset_mapping_performed"] = True
        self.assertTrue(any("no headword mapping claim" in e or "no-mapping boundary" in e
                            for e in validate_data(s, t, p)))

    def test_wordnet_source_must_be_official_and_pinned(self):
        s, t, p = self.fresh()
        p["legacy_wordnet_context"]["source_observations"][0]["source_url"] = "https://example.invalid/wordnet"
        self.assertTrue(any("pinned official Princeton references" in e or
                            "WordNet reference URL set" in e
                            for e in validate_data(s, t, p)))

    def test_git_blob_sha_uses_nul_delimited_git_header(self):
        with tempfile.NamedTemporaryFile() as handle:
            handle.write(b"abc")
            handle.flush()
            self.assertEqual(git_blob_sha(Path(handle.name)), "f2ba8f84ab5c1bce84a7b441cb1959cfc7093b7f")

    def test_fabricated_independent_signoff_is_rejected(self):
        s, t, p = self.fresh()
        p["records"][0]["independent_signoff"] = True
        self.assertTrue(any("independent signoff" in e for e in validate_data(s, t, p)))

    def test_fabricated_reviewer_identity_is_rejected(self):
        s, t, p = self.fresh()
        p["records"][0]["independent_reviewer"] = "invented reviewer"
        self.assertTrue(any("reviewer status/identity" in e for e in validate_data(s, t, p)))

    def test_release_approval_is_rejected(self):
        s, t, p = self.fresh()
        p["records"][0]["release_approval"] = True
        self.assertTrue(any("approval boundary" in e for e in validate_data(s, t, p)))

    def test_cefr_label_tampering_is_rejected(self):
        s, t, p = self.fresh()
        p["records"][0]["source_observations"][0]["cefr_label"] = "C1"
        self.assertTrue(any("challenged/ambiguous count metadata mismatch" in e or
                            "sense alignment" in e or "CEFR" in e
                            for e in validate_data(s, t, p)))

    def test_task_binding_cannot_be_swapped(self):
        s, t, p = self.fresh()
        p["records"][0]["task_id"] = p["records"][1]["task_id"]
        self.assertTrue(any("duplicate B1 record" in e or "unexpected headword/task/POS" in e
                            for e in validate_data(s, t, p)))

    def test_non_official_source_domain_is_rejected(self):
        s, t, p = self.fresh()
        p["records"][0]["source_observations"][0]["source_url"] = "https://example.invalid/weekend"
        self.assertTrue(any("official Cambridge domain" in e for e in validate_data(s, t, p)))

    def test_wrong_official_url_is_rejected(self):
        s, t, p = self.fresh()
        p["records"][0]["source_observations"][0]["source_url"] = "https://dictionary.cambridge.org/dictionary/english/weekday"
        self.assertTrue(any("publisher URL differs from the captured research record" in e
                            for e in validate_data(s, t, p)))

    def test_unconfirmed_direct_access_cannot_be_promoted(self):
        s, t, p = self.fresh()
        p["records"][0]["source_observations"][0]["direct_page_access"] = "CONFIRMED"
        self.assertTrue(any("direct page access" in e for e in validate_data(s, t, p)))

    def test_shortlist_hold_cannot_be_removed(self):
        s, t, p = self.fresh()
        rec = p["records"][0]
        entry = next(x for x in s["entries"] if x["level"] == "B1" and x["word"] == rec["headword"])
        entry["editorial_hold"] = False
        self.assertTrue(any("editorial hold removed" in e for e in validate_data(s, t, p)))

    def test_task_source_urls_must_match_packet(self):
        s, t, p = self.fresh()
        task = next(x for x in t["tasks"] if x["task_id"] == p["records"][0]["task_id"])
        task["source_evidence_urls"] = ["https://example.invalid/forged"]
        self.assertTrue(any("task source URLs do not match" in e for e in validate_data(s, t, p)))

    def test_task_review_dimensions_must_remain_pending(self):
        s, t, p = self.fresh()
        task = next(x for x in t["tasks"] if x["task_id"] == p["records"][0]["task_id"])
        task["exact_sense_cefr_review"] = "APPROVED"
        self.assertTrue(any("review field exact_sense_cefr_review is not pending" in e
                            for e in validate_data(s, t, p)))

    def test_frozen_example_cannot_be_changed_without_new_packet(self):
        s, t, p = self.fresh()
        p["records"][0]["shortlist_example"] = "We went away."
        self.assertTrue(any("frozen example does not match shortlist" in e
                            for e in validate_data(s, t, p)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
