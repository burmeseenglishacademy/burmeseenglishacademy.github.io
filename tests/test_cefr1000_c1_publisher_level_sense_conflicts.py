#!/usr/bin/env python3
"""Adversarial source-provenance and no-approval tests for the C1 publisher-conflict tranche."""
from __future__ import annotations
import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "qa"))
from audit_cefr1000_c1_publisher_level_sense_conflicts import (
    BROAD_ALIGNMENT, CAMBRIDGE_LABELS, EXPECTED, OXFORD_LABELS, OXFORD_LINES,
    PACKET_PATH, SHORTLIST_PATH, SOURCE_PATH, TASKS_PATH, REVIEW_FIELDS,
    REVIEW_FLAGS, read_json, validate_data,
)

class C1PublisherLevelSenseConflictTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shortlist = read_json(SHORTLIST_PATH)
        cls.tasks = read_json(TASKS_PATH)
        cls.packet = read_json(PACKET_PATH)
        cls.source = read_json(SOURCE_PATH)

    def fresh(self):
        return tuple(copy.deepcopy(x) for x in (self.shortlist, self.tasks, self.packet, self.source))

    def errors(self, values):
        return validate_data(*values)

    def record(self, packet, word):
        return next(r for r in packet["records"] if r["headword"] == word)

    def task(self, tasks, word):
        return next(t for t in tasks["tasks"] if t["task_id"] == EXPECTED[word])

    def test_current_packet_passes(self):
        self.assertEqual(self.errors(self.fresh()), [])

    def test_exact_seventeen_headwords_and_task_ids(self):
        _, _, p, _ = self.fresh()
        self.assertEqual({r["headword"] for r in p["records"]}, set(EXPECTED))
        self.assertEqual({r["task_id"] for r in p["records"]}, set(EXPECTED.values()))

    def test_all_five_levels_remain_exactly_two_hundred(self):
        s, _, _, _ = self.fresh()
        self.assertEqual({l:sum(r["level"]==l for r in s["entries"]) for l in ("A1","A2","B1","B2","C1")},
                         {l:200 for l in ("A1","A2","B1","B2","C1")})

    def test_shortlist_remains_one_thousand_and_deduplicated(self):
        s, _, _, _ = self.fresh()
        self.assertEqual(len(s["entries"]),1000)
        keys=[(r["level"],r["word"].casefold(),r["part_of_speech"]) for r in s["entries"]]
        self.assertEqual(len(keys),len(set(keys)))

    def test_all_shortlist_rows_remain_on_hold(self):
        s, _, _, _ = self.fresh()
        self.assertTrue(all(r["editorial_hold"] is True and r["release_approved"] is False for r in s["entries"]))

    def test_all_shortlist_review_flags_remain_false(self):
        s, _, _, _ = self.fresh()
        self.assertTrue(all(r[f] is False for r in s["entries"] for f in REVIEW_FLAGS))

    def test_zero_independent_approvals_remain(self):
        s, _, _, _ = self.fresh()
        self.assertEqual(s["independently_approved_by_level"],{l:0 for l in ("A1","A2","B1","B2","C1")})

    def test_seventeen_tasks_remain_pending(self):
        _, t, _, _ = self.fresh()
        for word in EXPECTED:
            row=self.task(t,word)
            self.assertEqual(row["review_status"],"PENDING_INDEPENDENT_REVIEW")
            self.assertIs(row["approval"],False)

    def test_all_review_dimensions_remain_pending(self):
        _, t, _, _ = self.fresh()
        self.assertTrue(all(self.task(t,w)[f]=="PENDING" for w in EXPECTED for f in REVIEW_FIELDS))

    def test_reviewer_identity_and_signatures_remain_empty(self):
        _, t, _, _ = self.fresh()
        self.assertTrue(all(self.task(t,w)[f] is None for w in EXPECTED for f in ("reviewer_assigned","reviewer_identity","reviewer_signed_at")))

    def test_task_source_urls_and_dates_are_author_side_leads(self):
        _, t, _, _ = self.fresh()
        for w in EXPECTED:
            row=self.task(t,w)
            self.assertIn(f"https://dictionary.cambridge.org/dictionary/english/{w}",row["source_evidence_urls"])
            self.assertIn("https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/The_Oxford_5000.pdf",row["source_evidence_urls"])
            self.assertEqual(row["source_observed_on"],"2026-12-03")

    def test_one_author_side_pointer_links_all_seventeen_tasks(self):
        _, t, _, _ = self.fresh()
        updates=[x for x in t["author_side_evidence_updates"] if x["packet_path"].endswith("2026-12-03-C1-PUBLISHER-LEVEL-AND-SENSE-CONFLICTS-TRIAGE.json")]
        self.assertEqual(len(updates),1)
        self.assertEqual(set(updates[0]["task_ids"]),set(EXPECTED.values()))

    def test_shortlist_snapshot_is_frozen(self):
        _, _, p, _ = self.fresh()
        srows={r["word"]:r for r in self.shortlist["entries"] if r["level"]=="C1"}
        for word in EXPECTED:
            self.assertEqual(self.record(p,word)["shortlist_snapshot"],{
                "english_definition":srows[word]["english_definition"],
                "burmese_meaning":srows[word]["burmese_meaning"],
                "example_sentence":srows[word]["example_sentence"],
            })

    def test_cambridge_labels_are_exactly_pinned(self):
        _, _, p, _ = self.fresh()
        actual={r["headword"]:r["source_observations"][0]["cefr_label"] for r in p["records"]}
        self.assertEqual(actual,CAMBRIDGE_LABELS)

    def test_oxford_markers_are_exactly_pinned(self):
        _, _, p, _ = self.fresh()
        actual={r["headword"]:r["source_observations"][1]["cefr_label"] for r in p["records"]}
        self.assertEqual(actual,OXFORD_LABELS)

    def test_oxford_pdf_line_ranges_are_pinned(self):
        _, _, p, _ = self.fresh()
        actual={r["headword"]:r["source_observations"][1]["pdf_line_range"] for r in p["records"]}
        expected={w:(list(v) if v else None) for w,v in OXFORD_LINES.items()}
        self.assertEqual(actual,expected)

    def test_oxford_headword_pos_is_never_called_exact_sense(self):
        _, _, p, _ = self.fresh()
        self.assertTrue(all(r["source_observations"][1]["label_scope"] in ("HEADWORD_POS_ONLY","NO_MATCH_IN_SEARCHED_PDF_TEXT") for r in p["records"]))

    def test_cambridge_direct_access_is_not_overclaimed(self):
        _, _, p, _ = self.fresh()
        self.assertTrue(all(r["source_observations"][0]["direct_page_access"]=="NOT_CONFIRMED_DIRECT_PAGE_OPEN" for r in p["records"]))

    def test_oxford_pdf_direct_open_is_grounded(self):
        _, _, p, _ = self.fresh()
        self.assertTrue(all(r["source_observations"][1]["direct_page_access"]=="CONFIRMED_DIRECT_PDF_OPEN" for r in p["records"]))

    def test_all_source_observations_are_dated_and_have_retrieval_refs(self):
        _, _, p, _ = self.fresh()
        self.assertTrue(all(o["observed_on"]=="2026-12-03" and o["retrieval_ref"] for r in p["records"] for o in r["source_observations"]))

    def test_no_independent_signoff_is_claimed(self):
        _, _, p, _ = self.fresh()
        self.assertTrue(all(r["independent_signoff"] is False for r in p["records"]))
        self.assertIsNone(p["provenance"]["independent_reviewer"])
        self.assertIs(p["provenance"]["independent_signoff"],False)

    def test_broad_alignments_are_not_approvals(self):
        _, _, p, _ = self.fresh()
        aligned={r["headword"] for r in p["records"] if r["candidate_level_assessment"].startswith("BROAD_PUBLISHER_ALIGNMENT_ONLY")}
        self.assertEqual(aligned,BROAD_ALIGNMENT)
        self.assertTrue(all(r["independent_signoff"] is False for r in p["records"]))

    def test_unresolved_conflict_set_is_exact(self):
        _, _, p, _ = self.fresh()
        actual={w for x in p["source_conflicts"] for w in x["headwords"]}
        self.assertEqual(actual,{"consistently","conversion","naval","neutral","popularity","invasion","continuous","evaluation","vulnerable","precisely"})

    def test_precisely_keeps_b2_exactness_and_c1_response_senses_separate(self):
        _, _, p, _ = self.fresh()
        cam=self.record(p,"precisely")["source_observations"][0]
        self.assertEqual(cam["cefr_label"],"B2")
        self.assertEqual(cam["additional_sense_observations"][0]["cefr_label"],"C1")
        self.assertEqual(cam["additional_sense_observations"][0]["sense_role"],"ALTERNATE_SENSE_NOT_SELECTED")

    def test_invasion_keeps_b2_military_and_c2_figurative_senses_separate(self):
        _, _, p, _ = self.fresh()
        cam=self.record(p,"invasion")["source_observations"][0]
        self.assertEqual(cam["cefr_label"],"B2")
        self.assertEqual(cam["additional_sense_observations"][0]["cefr_label"],"C2")

    def test_no_match_is_not_promoted_to_a_cefr_level(self):
        _, _, p, _ = self.fresh()
        for w in ("popularity","continuous","imperial"):
            ox=self.record(p,w)["source_observations"][1]
            self.assertIsNone(ox["cefr_label"])
            self.assertEqual(ox["label_scope"],"NO_MATCH_IN_SEARCHED_PDF_TEXT")

    def test_unlabelled_cambridge_capture_is_not_promoted_to_cefr(self):
        _, _, p, _ = self.fresh()
        for w in ("suspension","charter","syndrome","imperial","diagnosis"):
            cam=self.record(p,w)["source_observations"][0]
            self.assertIsNone(cam["cefr_label"])
            self.assertEqual(cam["label_scope"],"NO_EXPLICIT_CEFR_LABEL_IN_CAPTURE")

    def test_myanmar_and_example_triage_is_present_without_signoff(self):
        _, _, p, _ = self.fresh()
        self.assertTrue(all(r["editorial_triage"]["myanmar_meaning"] for r in p["records"]))
        self.assertTrue(all(r["editorial_triage"]["example_grammar"] for r in p["records"]))
        self.assertTrue(all(r["editorial_triage"]["independent_review_required"] is True for r in p["records"]))

    def test_wordnet_lineage_remains_unrecovered(self):
        _, _, p, _ = self.fresh()
        self.assertEqual(p["historical_wordnet_context"]["status"],"NOT_RECOVERED")
        self.assertIs(p["historical_wordnet_context"]["mapping_claimed"],False)

    def test_named_entity_clearance_is_not_fabricated(self):
        _, _, p, _ = self.fresh()
        self.assertEqual(p["named_entity_screening"]["status"],"SURFACE_ONLY_NOT_EXHAUSTIVE")
        self.assertIs(p["named_entity_screening"]["exhaustive_clearance"],False)

    def test_packet_counts_are_recomputed_not_handwaved(self):
        _, _, p, _ = self.fresh()
        self.assertEqual(p["counts"]["records"],17)
        self.assertEqual(p["counts"]["cambridge_below_c1_selected_sense_evidence"],4)
        self.assertEqual(p["counts"]["cambridge_above_c1_selected_sense_evidence"],4)
        self.assertEqual(p["counts"]["oxford_pdf_text_nonmatches"],3)
        self.assertEqual(p["counts"]["independent_approvals"],0)

    def test_cambridge_label_tampering_fails(self):
        v=list(self.fresh())
        v[2]=copy.deepcopy(v[2])
        self.record(v[2],"naval")["source_observations"][0]["cefr_label"]="C1"
        self.assertTrue(self.errors(v))

    def test_oxford_topic_or_headword_marker_cannot_be_promoted(self):
        v=list(self.fresh())
        v[2]=copy.deepcopy(v[2])
        self.record(v[2],"neutral")["source_observations"][1]["label_scope"]="EXACT_SENSE_CEFR"
        self.assertTrue(self.errors(v))

    def test_fabricated_approval_fails(self):
        v=list(self.fresh())
        v[1]=copy.deepcopy(v[1])
        self.task(v[1],"conversion")["approval"]=True
        self.assertTrue(self.errors(v))

    def test_promoted_review_dimension_fails(self):
        v=list(self.fresh())
        v[1]=copy.deepcopy(v[1])
        self.task(v[1],"charter")["myanmar_meaning_review"]="APPROVED"
        self.assertTrue(self.errors(v))

    def test_fabricated_reviewer_identity_fails(self):
        v=list(self.fresh())
        v[1]=copy.deepcopy(v[1])
        self.task(v[1],"diagnosis")["reviewer_identity"]="invented"
        self.assertTrue(self.errors(v))

    def test_missing_task_source_url_fails(self):
        v=list(self.fresh())
        v[1]=copy.deepcopy(v[1])
        self.task(v[1],"vulnerable")["source_evidence_urls"]=[]
        self.assertTrue(self.errors(v))

    def test_wrong_observation_date_fails(self):
        v=list(self.fresh())
        v[2]=copy.deepcopy(v[2])
        self.record(v[2],"naval")["source_observations"][0]["observed_on"]="2026-12-02"
        self.assertTrue(self.errors(v))

    def test_wordnet_limitation_cannot_be_removed(self):
        v=list(self.fresh())
        v[2]=copy.deepcopy(v[2])
        v[2]["limitations"]=[x for x in v[2]["limitations"] if "WordNet" not in x]
        self.assertTrue(self.errors(v))

    def test_named_entity_limitation_cannot_be_removed(self):
        v=list(self.fresh())
        v[2]=copy.deepcopy(v[2])
        v[2]["limitations"]=[x for x in v[2]["limitations"] if "Named-entity" not in x]
        self.assertTrue(self.errors(v))

    def test_shortlist_snapshot_tampering_fails(self):
        v=list(self.fresh())
        v[2]=copy.deepcopy(v[2])
        self.record(v[2],"evaluation")["shortlist_snapshot"]["burmese_meaning"]="wrong"
        self.assertTrue(self.errors(v))

    def test_duplicate_record_fails(self):
        v=list(self.fresh())
        v[2]=copy.deepcopy(v[2])
        v[2]["records"][1]["task_id"]=v[2]["records"][0]["task_id"]
        self.assertTrue(self.errors(v))

if __name__ == "__main__":
    unittest.main(verbosity=2)
