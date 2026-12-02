#!/usr/bin/env python3
"""Adversarial tests for the B2 publisher-level/sense-conflict evidence tranche."""
from __future__ import annotations
import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "qa"))
from audit_cefr1000_b2_publisher_level_sense_conflicts import (
    ALIGNED, CAMBRIDGE_SELECTED, EXPECTED, OXFORD_LABELS, UNRESOLVED,
    PACKET_PATH, SHORTLIST_PATH, TASKS_PATH, read_json, validate_data,
)

class B2PublisherLevelSenseConflictTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shortlist = read_json(SHORTLIST_PATH)
        cls.tasks = read_json(TASKS_PATH)
        cls.packet = read_json(PACKET_PATH)

    def fresh(self):
        return tuple(copy.deepcopy(x) for x in (self.shortlist, self.tasks, self.packet))

    def record(self, packet, word):
        return next(r for r in packet["records"] if r["headword"] == word)

    def task(self, tasks, word):
        task_id = EXPECTED[word]
        return next(t for t in tasks["tasks"] if t["task_id"] == task_id)

    def test_valid_packet_passes(self):
        self.assertEqual(validate_data(*self.fresh()), [])

    def test_exact_ten_b2_headwords_and_task_ids(self):
        _, _, packet = self.fresh()
        self.assertEqual({r["headword"] for r in packet["records"]}, set(EXPECTED))
        self.assertEqual({r["task_id"] for r in packet["records"]}, set(EXPECTED.values()))

    def test_eight_conflicts_remain_unresolved(self):
        _, _, packet = self.fresh()
        unresolved = {w for row in packet["source_conflicts"] if row["status"] == "UNRESOLVED_HOLD" for w in row["headwords"]}
        self.assertEqual(unresolved, UNRESOLVED)
        self.assertEqual(len(unresolved), 8)

    def test_two_broad_alignments_are_not_promoted(self):
        _, _, packet = self.fresh()
        self.assertEqual({r["headword"] for r in packet["records"] if r["candidate_level_assessment"].startswith("PUBLISHER_HEADWORD")}, ALIGNED)
        self.assertTrue(all(r["independent_signoff"] is False for r in packet["records"]))

    def test_cambridge_selected_sense_labels_are_pinned(self):
        _, _, packet = self.fresh()
        actual = {}
        for r in packet["records"]:
            selected = [o for o in r["source_observations"] if o["publisher"] == "Cambridge University Press" and o["sense_role"] == "SELECTED_SENSE" and o["label_scope"] == "EXACT_SENSE_CEFR"]
            self.assertEqual(len(selected), 1)
            actual[r["headword"]] = selected[0]["cefr_label"]
        self.assertEqual(actual, CAMBRIDGE_SELECTED)

    def test_oxford_labels_are_headword_or_topic_scope_only(self):
        _, _, packet = self.fresh()
        for r in packet["records"]:
            rows = [o for o in r["source_observations"] if o["publisher"] == "Oxford University Press" and o["label_scope"] in {"HEADWORD_POS_ONLY", "TOPIC_TAG_NOT_WORD_SENSE_CEFR"}]
            self.assertTrue(any(o["cefr_label"] == OXFORD_LABELS[r["headword"]] for o in rows))
            self.assertTrue(all(o["sense_role"] != "SELECTED_SENSE" for o in rows))

    def test_all_shortlist_levels_remain_two_hundred(self):
        shortlist, _, _ = self.fresh()
        counts = {level: sum(e["level"] == level for e in shortlist["entries"]) for level in ("A1","A2","B1","B2","C1")}
        self.assertEqual(counts, {k: 200 for k in counts})

    def test_all_shortlist_entries_remain_on_hold(self):
        shortlist, _, _ = self.fresh()
        self.assertTrue(all(e["editorial_hold"] is True and e["release_approved"] is False for e in shortlist["entries"]))

    def test_all_shortlist_review_flags_remain_false(self):
        shortlist, _, _ = self.fresh()
        flags = ("reviewed_english","reviewed_burmese","reviewed_example","reviewed_level","reviewed_pronunciation")
        self.assertTrue(all(e[f] is False for e in shortlist["entries"] for f in flags))

    def test_all_ten_tasks_remain_pending_and_unsigned(self):
        _, tasks, _ = self.fresh()
        for word in EXPECTED:
            t = self.task(tasks, word)
            self.assertEqual(t["review_status"], "PENDING_INDEPENDENT_REVIEW")
            self.assertIs(t["approval"], False)
            self.assertIsNone(t["reviewer_assigned"])
            self.assertIsNone(t["reviewer_identity"])
            self.assertIsNone(t["reviewer_signed_at"])

    def test_all_review_dimensions_remain_pending(self):
        _, tasks, _ = self.fresh()
        fields = ("english_definition_review","myanmar_meaning_review","original_example_review","exact_sense_cefr_review","pronunciation_review","named_entity_review","legacy_wordnet_provenance_review","cross_level_conflict_review","unsubstantiated_cefr_risk_review")
        self.assertTrue(all(self.task(tasks,w)[f] == "PENDING" for w in EXPECTED for f in fields))

    def test_preexisting_task_sources_and_dates_are_snapshotted(self):
        _, tasks, packet = self.fresh()
        for r in packet["records"]:
            t = self.task(tasks, r["headword"])
            old = r["task_snapshot_before_research"]
            self.assertEqual(old["source_evidence_urls"], t["source_evidence_urls"])
            self.assertEqual(old["source_observed_on"], t["source_observed_on"])

    def test_packet_update_is_linked_without_review_changes(self):
        _, tasks, _ = self.fresh()
        updates = [u for u in tasks["author_side_evidence_updates"] if u["packet_path"].endswith("2026-12-03-B2-PUBLISHER-LEVEL-AND-SENSE-CONFLICTS-TRIAGE.json")]
        self.assertEqual(len(updates), 1)
        self.assertEqual(set(updates[0]["task_ids"]), set(EXPECTED.values()))
        self.assertEqual(updates[0]["observed_on"], "2026-12-03")

    def test_constant_keeps_b2_and_c2_senses_distinct(self):
        _, _, packet = self.fresh()
        rows = [o for o in self.record(packet,"constant")["source_observations"] if o["publisher"] == "Cambridge University Press"]
        self.assertEqual({o["cefr_label"] for o in rows}, {"B2","C2"})
        self.assertIn("separate sense", " ".join(o["exact_sense_summary"] for o in rows))

    def test_shame_keeps_a2_disappointment_and_c1_feeling_distinct(self):
        _, _, packet = self.fresh()
        rows = [o for o in self.record(packet,"shame")["source_observations"] if o["publisher"] == "Cambridge University Press"]
        self.assertEqual({o["cefr_label"] for o in rows}, {"A2","C1"})
        self.assertEqual(sum(o["sense_role"] == "SELECTED_SENSE" for o in rows), 1)

    def test_personality_famous_person_sense_is_not_selected(self):
        _, _, packet = self.fresh()
        rows = [o for o in self.record(packet,"personality")["source_observations"] if o["publisher"] == "Cambridge University Press"]
        self.assertTrue(any(o["sense_role"] == "CONTRAST_ONLY" and "famous person" in o["exact_sense_summary"] for o in rows))

    def test_resistance_historical_entity_risk_is_explicit(self):
        _, _, packet = self.fresh()
        r = self.record(packet,"resistance")
        self.assertTrue(any("Resistance" in x for x in r["named_entity_and_historical_risks"]))
        self.assertEqual(packet["named_entity_screening"]["status"], "NOT_PERFORMED_EXHAUSTIVELY")

    def test_no_historical_wordnet_mapping_is_claimed(self):
        _, _, packet = self.fresh()
        self.assertIs(packet["legacy_wordnet_context"]["headword_synset_mapping_performed"], False)
        self.assertIs(packet["legacy_wordnet_context"]["historical_source_lineage_verified"], False)

    def test_example_originality_is_not_claimed(self):
        _, _, packet = self.fresh()
        self.assertTrue(all(r["example_grammar_qa"]["originality_check"] == "NOT_PERFORMED" for r in packet["records"]))

    def test_myanmar_and_english_reviews_are_not_claimed(self):
        _, _, packet = self.fresh()
        self.assertTrue(all(r["myanmar_accuracy_qa"]["independent_fluent_myanmar_review"] == "NOT_PERFORMED" for r in packet["records"]))
        self.assertTrue(all(r["example_grammar_qa"]["independent_english_review"] == "NOT_PERFORMED" for r in packet["records"]))

    def test_search_extracts_do_not_claim_direct_page_access(self):
        _, _, packet = self.fresh()
        for r in packet["records"]:
            for o in r["source_observations"]:
                if o["capture_method"] != "OFFICIAL_PDF_OPENED_TEXT":
                    self.assertEqual(o["direct_page_access"], "NOT_CONFIRMED_SEARCH_INDEX_ONLY")

    def test_oxford_pdf_is_the_only_directly_opened_source_type(self):
        _, _, packet = self.fresh()
        direct = [o for r in packet["records"] for o in r["source_observations"] if o["direct_page_access"] == "DIRECT_PDF_OPENED"]
        self.assertTrue(direct)
        self.assertTrue(all(o["publisher"] == "Oxford University Press" and o["capture_method"] == "OFFICIAL_PDF_OPENED_TEXT" for o in direct))

    def test_packet_date_and_scope_are_pinned(self):
        _, _, packet = self.fresh()
        self.assertEqual(packet["created_on"], "2026-12-03")
        self.assertEqual(packet["scope"], "CEFR-1000 ONLY")

    def test_independent_approval_counts_remain_zero(self):
        shortlist, _, packet = self.fresh()
        self.assertEqual(shortlist["independently_approved_by_level"], {k:0 for k in ("A1","A2","B1","B2","C1")})
        self.assertEqual(packet["release_boundary"]["independent_approvals"], 0)

    def test_no_audio_iphone_or_deployment_claims(self):
        _, _, packet = self.fresh()
        boundary = packet["release_boundary"]
        self.assertIs(boundary["audio_generated_or_listened"], False)
        self.assertIs(boundary["physical_iphone_safari_review"], False)
        self.assertIs(boundary["production_deployment"], False)

    def test_tamper_rejects_approval(self):
        s,t,p=self.fresh(); self.record(p,"absolute")["release_approval"]=True
        self.assertTrue(validate_data(s,t,p))

    def test_tamper_rejects_independent_signoff(self):
        s,t,p=self.fresh(); self.record(p,"absolute")["independent_signoff"]=True
        self.assertTrue(validate_data(s,t,p))

    def test_tamper_rejects_reviewer_identity(self):
        s,t,p=self.fresh(); self.task(t,"absolute")["reviewer_identity"]="invented reviewer"
        self.assertTrue(validate_data(s,t,p))

    def test_tamper_rejects_review_dimension_promotion(self):
        s,t,p=self.fresh(); self.task(t,"absolute")["exact_sense_cefr_review"]="PASS"
        self.assertTrue(validate_data(s,t,p))

    def test_tamper_rejects_shortlist_review_flag(self):
        s,t,p=self.fresh(); next(e for e in s["entries"] if e["word"]=="absolute" and e["level"]=="B2")["reviewed_level"]=True
        self.assertTrue(validate_data(s,t,p))

    def test_tamper_rejects_source_date_change(self):
        s,t,p=self.fresh(); self.record(p,"absolute")["source_observations"][0]["observed_on"]="2026-12-02"
        self.assertTrue(validate_data(s,t,p))

    def test_tamper_rejects_unapproved_url_host(self):
        s,t,p=self.fresh(); self.record(p,"absolute")["source_observations"][0]["source_url"]="https://example.com/fake"
        self.assertTrue(validate_data(s,t,p))

    def test_tamper_rejects_cambridge_label_change(self):
        s,t,p=self.fresh(); self.record(p,"absolute")["source_observations"][0]["cefr_label"]="C1"
        self.assertTrue(validate_data(s,t,p))

    def test_tamper_rejects_oxford_scope_promotion(self):
        s,t,p=self.fresh()
        o=next(o for o in self.record(p,"absolute")["source_observations"] if o["publisher"]=="Oxford University Press")
        o["label_scope"]="EXACT_SENSE_CEFR"; o["sense_role"]="SELECTED_SENSE"
        self.assertTrue(validate_data(s,t,p))

    def test_tamper_rejects_false_direct_access(self):
        s,t,p=self.fresh(); self.record(p,"absolute")["source_observations"][0]["direct_page_access"]="DIRECT_PAGE_OPENED"
        self.assertTrue(validate_data(s,t,p))

    def test_tamper_rejects_wordnet_mapping_claim(self):
        s,t,p=self.fresh(); p["legacy_wordnet_context"]["headword_synset_mapping_performed"]=True
        self.assertTrue(validate_data(s,t,p))

    def test_tamper_rejects_named_entity_clearance_claim(self):
        s,t,p=self.fresh(); p["named_entity_screening"]["status"]="CLEARED"
        self.assertTrue(validate_data(s,t,p))

    def test_tamper_rejects_production_deployment_claim(self):
        s,t,p=self.fresh(); p["release_boundary"]["production_deployment"]=True
        self.assertTrue(validate_data(s,t,p))

    def test_tamper_rejects_originality_claim(self):
        s,t,p=self.fresh(); self.record(p,"absolute")["example_grammar_qa"]["originality_check"]="PASSED"
        self.assertTrue(validate_data(s,t,p))

    def test_tamper_rejects_missing_conflict(self):
        s,t,p=self.fresh(); p["source_conflicts"]=[x for x in p["source_conflicts"] if "retail" not in x["headwords"]]
        self.assertTrue(validate_data(s,t,p))

    def test_tamper_rejects_duplicate_record(self):
        s,t,p=self.fresh(); p["records"].append(copy.deepcopy(p["records"][0]))
        self.assertTrue(validate_data(s,t,p))

    def test_tamper_rejects_missing_task_update(self):
        s,t,p=self.fresh(); t["author_side_evidence_updates"]=[u for u in t["author_side_evidence_updates"] if "2026-12-03-B2-PUBLISHER" not in u["packet_path"]]
        self.assertTrue(validate_data(s,t,p))

    def test_tamper_rejects_task_snapshot_change(self):
        s,t,p=self.fresh(); self.record(p,"absolute")["task_snapshot_before_research"]["source_observed_on"]="2026-12-03"
        self.assertTrue(validate_data(s,t,p))

if __name__ == "__main__":
    unittest.main(verbosity=2)
