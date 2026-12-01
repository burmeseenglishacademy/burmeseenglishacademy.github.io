#!/usr/bin/env python3
"""Adversarial tests for the A2 contextual noun/quantifier research boundary."""
from pathlib import Path
import copy
import json
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "qa"))
from audit_cefr1000_a2_contextual_nouns_quantifiers import validate_data

SHORTLIST = json.loads((ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json").read_text(encoding="utf-8"))
TASKS = json.loads((ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json").read_text(encoding="utf-8"))
PACKET = json.loads((ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-02-A2-CONTEXTUAL-NOUNS-AND-QUANTIFIERS-TRIAGE.json").read_text(encoding="utf-8"))

class ContextualNounQuantifierTests(unittest.TestCase):
    def errors(self, p=None, s=None, t=None):
        return validate_data(
            copy.deepcopy(SHORTLIST if s is None else s),
            copy.deepcopy(TASKS if t is None else t),
            copy.deepcopy(PACKET if p is None else p),
        )

    def record(self, packet, word):
        return next(x for x in packet["records"] if x["headword"] == word)

    def task(self, tasks, word):
        return next(x for x in tasks["tasks"] if x["level"] == "A2" and x["headword"] == word)

    def observation(self, packet, word, publisher="Cambridge University Press"):
        return next(x for x in self.record(packet, word)["source_observations"] if x["publisher"] == publisher)

    def entry(self, shortlist, word):
        return next(x for x in shortlist["entries"] if x["level"] == "A2" and x["word"] == word)

    def test_frozen_packet_passes(self):
        self.assertEqual(self.errors(), [])

    def test_missing_record_fails(self):
        p = copy.deepcopy(PACKET); p["records"].pop()
        self.assertTrue(self.errors(p=p))

    def test_duplicate_record_fails(self):
        p = copy.deepcopy(PACKET); p["records"][-1] = copy.deepcopy(p["records"][0])
        self.assertTrue(self.errors(p=p))

    def test_unknown_headword_fails(self):
        p = copy.deepcopy(PACKET); p["records"][0]["headword"] = "invented"
        self.assertTrue(self.errors(p=p))

    def test_wrong_task_id_fails(self):
        p = copy.deepcopy(PACKET); self.record(p, "group")["task_id"] = "CEFR1000-A2-0999"
        self.assertTrue(self.errors(p=p))

    def test_wrong_level_fails(self):
        p = copy.deepcopy(PACKET); self.record(p, "group")["level"] = "B1"
        self.assertTrue(self.errors(p=p))

    def test_wrong_pos_fails(self):
        p = copy.deepcopy(PACKET); self.record(p, "enough")["part_of_speech"] = "adverb"
        self.assertTrue(self.errors(p=p))

    def test_candidate_assessment_is_frozen(self):
        p = copy.deepcopy(PACKET); self.record(p, "power")["candidate_level_assessment"] = "APPROVED_A2"
        self.assertTrue(self.errors(p=p))

    def test_frozen_definition_cannot_drift(self):
        p = copy.deepcopy(PACKET); self.record(p, "case")["frozen_shortlist"]["english_definition"] = "A box."
        self.assertTrue(self.errors(p=p))

    def test_myanmar_translation_required(self):
        p = copy.deepcopy(PACKET); self.record(p, "public")["proposed_myanmar_example_translation"] = ""
        self.assertTrue(self.errors(p=p))

    def test_myanmar_editorial_note_required(self):
        p = copy.deepcopy(PACKET); self.record(p, "support")["myanmar_editorial_note"] = ""
        self.assertTrue(self.errors(p=p))

    def test_example_grammar_note_required(self):
        p = copy.deepcopy(PACKET); self.record(p, "enough")["example_grammar_note"] = ""
        self.assertTrue(self.errors(p=p))

    def test_cross_level_risk_notes_required(self):
        p = copy.deepcopy(PACKET); self.record(p, "system")["cross_level_and_sense_risks"] = []
        self.assertTrue(self.errors(p=p))

    def test_cambridge_wrong_host_fails(self):
        p = copy.deepcopy(PACKET); self.observation(p, "case")["source_url"] = "https://example.org/case"
        self.assertTrue(self.errors(p=p))

    def test_cambridge_wrong_headword_path_fails(self):
        p = copy.deepcopy(PACKET); self.observation(p, "person")["source_url"] = "https://dictionary.cambridge.org/dictionary/learner-english/people"
        self.assertTrue(self.errors(p=p))

    def test_non_https_cambridge_url_fails(self):
        p = copy.deepcopy(PACKET); self.observation(p, "group")["source_url"] = "http://dictionary.cambridge.org/dictionary/learner-english/group"
        self.assertTrue(self.errors(p=p))

    def test_cambridge_403_limitation_cannot_be_erased(self):
        p = copy.deepcopy(PACKET); self.observation(p, "public")["direct_page_access"] = "DIRECT_INSPECTION"
        self.assertTrue(self.errors(p=p))

    def test_cambridge_exact_sense_scope_required(self):
        p = copy.deepcopy(PACKET); self.observation(p, "power")["label_scope"] = "HEADWORD_ONLY"
        self.assertTrue(self.errors(p=p))

    def test_cambridge_label_set_is_frozen(self):
        p = copy.deepcopy(PACKET); self.observation(p, "system")["sense_level_observations"][0]["cefr_label"] = "A1"
        self.assertTrue(self.errors(p=p))

    def test_oxford_wordlist_host_required(self):
        p = copy.deepcopy(PACKET); self.observation(p, "person", "Oxford University Press")["source_url"] = "https://example.org/wordlists/oxford3000-5000"
        self.assertTrue(self.errors(p=p))

    def test_oxford_wordlist_path_required(self):
        p = copy.deepcopy(PACKET); self.observation(p, "case", "Oxford University Press")["source_url"] = "https://www.oxfordlearnersdictionaries.com/definition/english/case"
        self.assertTrue(self.errors(p=p))

    def test_oxford_headword_pos_scope_cannot_be_promoted_to_exact_sense(self):
        p = copy.deepcopy(PACKET); self.observation(p, "enough", "Oxford University Press")["label_scope"] = "EXACT_SENSE_CEFR"
        self.assertTrue(self.errors(p=p))

    def test_oxford_direct_access_limit_must_remain_explicit(self):
        p = copy.deepcopy(PACKET); self.observation(p, "group", "Oxford University Press")["direct_page_access"] = "DIRECT_INSPECTION"
        self.assertTrue(self.errors(p=p))

    def test_oxford_label_set_is_frozen(self):
        p = copy.deepcopy(PACKET); self.observation(p, "support", "Oxford University Press")["sense_level_observations"][0]["cefr_label"] = "C1"
        self.assertTrue(self.errors(p=p))

    def test_source_date_is_frozen(self):
        p = copy.deepcopy(PACKET); self.observation(p, "group")["observed_on"] = "2026-12-01"
        self.assertTrue(self.errors(p=p))

    def test_source_extract_required(self):
        p = copy.deepcopy(PACKET); self.observation(p, "case")["search_extract"] = ""
        self.assertTrue(self.errors(p=p))

    def test_source_capture_method_required(self):
        p = copy.deepcopy(PACKET); self.observation(p, "power")["capture_method"] = "MANUAL_PAGE_READ"
        self.assertTrue(self.errors(p=p))

    def test_source_observation_cannot_claim_independent_review(self):
        p = copy.deepcopy(PACKET); self.observation(p, "person")["independent_review"] = True
        self.assertTrue(self.errors(p=p))

    def test_task_approval_cannot_be_fabricated(self):
        t = copy.deepcopy(TASKS); self.task(t, "group")["approval"] = True
        self.assertTrue(self.errors(t=t))

    def test_task_review_status_cannot_be_promoted(self):
        t = copy.deepcopy(TASKS); self.task(t, "case")["review_status"] = "APPROVED"
        self.assertTrue(self.errors(t=t))

    def test_reviewer_assignment_cannot_be_fabricated(self):
        t = copy.deepcopy(TASKS); self.task(t, "person")["reviewer_assigned"] = "reviewer"
        self.assertTrue(self.errors(t=t))

    def test_reviewer_identity_cannot_be_fabricated(self):
        t = copy.deepcopy(TASKS); self.task(t, "support")["reviewer_identity"] = "Reviewer A"
        self.assertTrue(self.errors(t=t))

    def test_reviewer_signature_cannot_be_fabricated(self):
        t = copy.deepcopy(TASKS); self.task(t, "power")["reviewer_signed_at"] = "2026-12-02T00:00:00Z"
        self.assertTrue(self.errors(t=t))

    def test_review_dimension_cannot_be_promoted(self):
        t = copy.deepcopy(TASKS); self.task(t, "enough")["exact_sense_cefr_review"] = "APPROVED"
        self.assertTrue(self.errors(t=t))

    def test_canonical_task_evidence_fields_remain_unchanged(self):
        t = copy.deepcopy(TASKS); self.task(t, "group")["source_evidence_urls"] = ["https://example.org"]
        self.assertTrue(self.errors(t=t))

    def test_shortlist_hold_cannot_be_lifted(self):
        s = copy.deepcopy(SHORTLIST); self.entry(s, "public")["editorial_hold"] = False
        self.assertTrue(self.errors(s=s))

    def test_reviewed_flag_cannot_be_set(self):
        s = copy.deepcopy(SHORTLIST); self.entry(s, "person")["reviewed_english"] = True
        self.assertTrue(self.errors(s=s))

    def test_release_approval_cannot_be_set(self):
        s = copy.deepcopy(SHORTLIST); self.entry(s, "power")["release_approved"] = True
        self.assertTrue(self.errors(s=s))

    def test_task_counts_remain_200_per_level(self):
        t = copy.deepcopy(TASKS); t["tasks"].pop()
        self.assertTrue(self.errors(t=t))

    def test_shortlist_counts_remain_200_per_level(self):
        s = copy.deepcopy(SHORTLIST); s["entries"].pop()
        self.assertTrue(self.errors(s=s))

    def test_wordnet_mapping_cannot_be_claimed(self):
        p = copy.deepcopy(PACKET); p["historical_wordnet"]["synset_mapping_performed"] = True
        self.assertTrue(self.errors(p=p))

    def test_wordnet_status_remains_unresolved(self):
        p = copy.deepcopy(PACKET); p["historical_wordnet"]["status"] = "RESOLVED"
        self.assertTrue(self.errors(p=p))

    def test_named_entity_screen_cannot_be_overstated(self):
        p = copy.deepcopy(PACKET); p["named_entity_screen"]["status"] = "COMPLETE"
        self.assertTrue(self.errors(p=p))

    def test_audio_generation_cannot_be_claimed(self):
        p = copy.deepcopy(PACKET); p["release_boundary"]["audio_generated"] = True
        self.assertTrue(self.errors(p=p))

    def test_audio_listening_cannot_be_claimed(self):
        p = copy.deepcopy(PACKET); p["release_boundary"]["audio_listened"] = True
        self.assertTrue(self.errors(p=p))

    def test_physical_iphone_review_cannot_be_claimed(self):
        p = copy.deepcopy(PACKET); p["release_boundary"]["physical_iphone_safari_review"] = True
        self.assertTrue(self.errors(p=p))

    def test_production_deployment_cannot_be_claimed(self):
        p = copy.deepcopy(PACKET); p["release_boundary"]["production_deployment"] = True
        self.assertTrue(self.errors(p=p))

    def test_superseded_5000_scope_cannot_replace_1000(self):
        p = copy.deepcopy(PACKET); p["project_scope"] = "SUPERSEDED_5000"
        self.assertTrue(self.errors(p=p))

    def test_shortlist_blob_sha_is_frozen(self):
        p = copy.deepcopy(PACKET); p["shortlist_blob_sha"] = "0" * 40
        self.assertTrue(self.errors(p=p))

    def test_review_task_blob_sha_is_frozen(self):
        p = copy.deepcopy(PACKET); p["review_tasks_blob_sha"] = "0" * 40
        self.assertTrue(self.errors(p=p))

    def test_packet_approval_counts_remain_zero(self):
        p = copy.deepcopy(PACKET); p["independently_approved_by_level"]["A2"] = 1
        self.assertTrue(self.errors(p=p))

    def test_cambridge_access_limitation_is_explicit(self):
        p = copy.deepcopy(PACKET); p["source_access_limitations"]["cambridge"] = "Direct inspection completed"
        self.assertTrue(self.errors(p=p))

    def test_oxford_access_limitation_is_explicit(self):
        p = copy.deepcopy(PACKET); p["source_access_limitations"]["oxford"] = "Direct page inspected"
        self.assertTrue(self.errors(p=p))

    def test_review_task_file_must_remain_immutable(self):
        p = copy.deepcopy(PACKET); p["review_task_linkage_note"] = "Tasks updated"
        self.assertTrue(self.errors(p=p))

    def test_release_boundary_is_exact(self):
        p = copy.deepcopy(PACKET); p["release_boundary"]["production_deployment"] = True
        self.assertTrue(self.errors(p=p))

    def test_group_c1_verb_is_not_group_noun_evidence(self):
        p = copy.deepcopy(PACKET); p["records"][0]["related_pos_uses"][0]["part_of_speech"] = "noun"
        self.assertTrue(self.errors(p=p))

    def test_public_b2_adjective_is_not_public_noun_evidence(self):
        p = copy.deepcopy(PACKET); self.record(p, "public")["related_pos_uses"][0]["part_of_speech"] = "noun"
        self.assertTrue(self.errors(p=p))

    def test_person_b2_phrase_is_not_person_noun_evidence(self):
        p = copy.deepcopy(PACKET); self.record(p, "person")["related_pos_uses"][0]["part_of_speech"] = "noun"
        self.assertTrue(self.errors(p=p))

    def test_enough_a2_adverb_is_separate_from_determiner(self):
        p = copy.deepcopy(PACKET); self.record(p, "enough")["related_pos_uses"][0]["part_of_speech"] = "determiner"
        self.assertTrue(self.errors(p=p))

    def test_enough_cambridge_quantifier_pos_label_is_frozen(self):
        p = copy.deepcopy(PACKET)
        obs = self.observation(p, "enough")
        obs["sense_level_observations"][0]["part_of_speech"] = "determiner"
        self.assertTrue(self.errors(p=p))

    def test_same_pos_use_cannot_be_hidden_as_related(self):
        p = copy.deepcopy(PACKET)
        self.record(p, "group")["related_pos_uses"][0]["part_of_speech"] = "noun"
        self.assertTrue(self.errors(p=p))

if __name__ == "__main__":
    unittest.main(verbosity=2)
