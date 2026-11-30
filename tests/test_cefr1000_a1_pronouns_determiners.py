"""Adversarial integrity tests for the A1 pronoun/determiner research packet.

These tests validate source binding and continued hold only. They do not review
English/Myanmar independently or create audio/device/release approvals.
"""
from __future__ import annotations

import copy
import unittest

from tools import audit_cefr1000_a1_pronouns_determiners as audit


class A1PronounDeterminerPacketTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.packet, cls.shortlist, cls.tasks, cls.starter, cls.oxford = audit.load()

    def fresh(self):
        return tuple(copy.deepcopy(x) for x in (
            self.packet, self.shortlist, self.tasks, self.starter, self.oxford
        ))

    def test_frozen_packet_passes_integrity_only(self):
        self.assertEqual(
            audit.validate(self.packet, self.shortlist, self.tasks, self.starter, self.oxford),
            [],
        )

    def test_wrong_cambridge_cefr_label_fails(self):
        packet, shortlist, tasks, starter, oxford = self.fresh()
        packet["records"][0]["cambridge_exact_sense_source"]["cefr_label"] = "B1"
        errors = audit.validate(packet, shortlist, tasks, starter, oxford)
        self.assertTrue(any("Cambridge exact-sense CEFR binding" in e for e in errors))

    def test_wrong_cambridge_source_url_fails(self):
        packet, shortlist, tasks, starter, oxford = self.fresh()
        packet["records"][0]["cambridge_exact_sense_source"]["url"] = "https://example.invalid/the"
        errors = audit.validate(packet, shortlist, tasks, starter, oxford)
        self.assertTrue(any("Cambridge exact URL" in e for e in errors))

    def test_search_index_cannot_be_claimed_as_direct_page_verification(self):
        packet, shortlist, tasks, starter, oxford = self.fresh()
        packet["records"][0]["cambridge_exact_sense_source"]["access"] = "DIRECT_PAGE_VERIFIED"
        errors = audit.validate(packet, shortlist, tasks, starter, oxford)
        self.assertTrue(any("Cambridge access honesty" in e for e in errors))

    def test_false_independent_approval_fails(self):
        packet, shortlist, tasks, starter, oxford = self.fresh()
        packet["records"][0]["independently_reviewed"] = True
        errors = audit.validate(packet, shortlist, tasks, starter, oxford)
        self.assertTrue(any("author-side hold flags" in e for e in errors))

    def test_false_release_approval_fails(self):
        packet, shortlist, tasks, starter, oxford = self.fresh()
        packet["records"][0]["release_approved"] = True
        errors = audit.validate(packet, shortlist, tasks, starter, oxford)
        self.assertTrue(any("author-side hold flags" in e for e in errors))

    def test_frozen_bilingual_or_example_snapshot_change_fails(self):
        packet, shortlist, tasks, starter, oxford = self.fresh()
        packet["records"][0]["shortlist_snapshot"]["example_sentence"] = "A different sentence."
        errors = audit.validate(packet, shortlist, tasks, starter, oxford)
        self.assertTrue(any("frozen bilingual/example snapshot" in e for e in errors))

    def test_fluent_myanmar_review_cannot_be_claimed(self):
        packet, shortlist, tasks, starter, oxford = self.fresh()
        packet["records"][0]["burmese_editorial_triage"]["fluent_myanmar_independent_review_required"] = False
        errors = audit.validate(packet, shortlist, tasks, starter, oxford)
        self.assertTrue(any("Myanmar triage" in e for e in errors))

    def test_wordnet_cannot_supply_cefr(self):
        packet, shortlist, tasks, starter, oxford = self.fresh()
        packet["records"][0]["wordnet_and_named_entity_provenance"]["wordnet_derived_cefr"] = True
        errors = audit.validate(packet, shortlist, tasks, starter, oxford)
        self.assertTrue(any("WordNet cannot establish CEFR" in e for e in errors))

    def test_task_id_swap_fails(self):
        packet, shortlist, tasks, starter, oxford = self.fresh()
        packet["records"][0]["task_id"] = "CEFR1000-A1-0199"
        errors = audit.validate(packet, shortlist, tasks, starter, oxford)
        self.assertTrue(any("task ID binding" in e or "task level/headword binding" in e or "missing frozen shortlist entry" in e for e in errors))

    def test_missing_example_grammar_assessment_fails(self):
        packet, shortlist, tasks, starter, oxford = self.fresh()
        del packet["records"][0]["english_editorial_triage"]["original_example_assessment"]
        errors = audit.validate(packet, shortlist, tasks, starter, oxford)
        self.assertTrue(any("English/example triage" in e for e in errors))

    def test_source_starter_mismatch_fails(self):
        packet, shortlist, tasks, starter, oxford = self.fresh()
        starter["entries"][6]["example_sentence"] = "Changed source example."
        errors = audit.validate(packet, shortlist, tasks, starter, oxford)
        self.assertTrue(any("starter row no longer matches" in e for e in errors))

    def test_shortlist_approval_mutation_fails(self):
        packet, shortlist, tasks, starter, oxford = self.fresh()
        shortlist["entries"][6]["reviewed_burmese"] = True
        errors = audit.validate(packet, shortlist, tasks, starter, oxford)
        self.assertTrue(any("frozen review flags must remain false" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
