#!/usr/bin/env python3
"""Adversarial tests for B1 cross-publisher exact-sense provenance and hold boundaries."""
from __future__ import annotations
import copy, sys, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"/"qa"))
from audit_cefr1000_b1_cross_publisher_conflicts import (
    PACKET_PATH, SHORTLIST_PATH, TASKS_PATH, read_json, validate_data
)

class B1CrossPublisherConflictTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shortlist=read_json(SHORTLIST_PATH)
        cls.tasks=read_json(TASKS_PATH)
        cls.packet=read_json(PACKET_PATH)

    def fresh(self):
        return copy.deepcopy(self.shortlist),copy.deepcopy(self.tasks),copy.deepcopy(self.packet)

    def test_packet_is_valid_and_unapproved(self):
        self.assertEqual(validate_data(*self.fresh()),[])

    def test_exactly_ten_expected_b1_records(self):
        s,t,p=self.fresh()
        self.assertEqual(len(p["records"]),10)
        self.assertEqual({r["headword"] for r in p["records"]},{"direction","independent","weekend","wonder","cash","clearly","effort","imagine","impact","cancer"})

    def test_all_research_tasks_remain_pending(self):
        s,t,p=self.fresh()
        for r in p["records"]:
            task=next(x for x in t["tasks"] if x["task_id"]==r["task_id"])
            self.assertEqual(task["review_status"],"PENDING_INDEPENDENT_REVIEW")
            self.assertFalse(task["approval"])

    def test_no_reviewer_identity_or_signature_is_fabricated(self):
        s,t,p=self.fresh()
        p["records"][0]["independent_reviewer"]="invented"
        self.assertTrue(any("fabricated independent review" in e for e in validate_data(s,t,p)))

    def test_no_independent_signoff_is_claimed(self):
        s,t,p=self.fresh()
        p["records"][0]["independent_signoff"]=True
        self.assertTrue(any("fabricated independent review" in e for e in validate_data(s,t,p)))

    def test_no_release_approval_is_claimed(self):
        s,t,p=self.fresh()
        p["records"][0]["release_approval"]=True
        self.assertTrue(any("approval boundary" in e for e in validate_data(s,t,p)))

    def test_editorial_hold_cannot_be_removed(self):
        s,t,p=self.fresh()
        p["records"][0]["editorial_hold"]=False
        self.assertTrue(any("editorial hold/approval boundary" in e for e in validate_data(s,t,p)))

    def test_shortlist_review_flags_cannot_be_promoted(self):
        s,t,p=self.fresh()
        rec=p["records"][0]
        entry=next(e for e in s["entries"] if e["level"]=="B1" and e["word"]==rec["headword"])
        entry["reviewed_burmese"]=True
        self.assertTrue(any("shortlist approval/hold flags changed" in e for e in validate_data(s,t,p)))

    def test_english_snapshot_is_pinned(self):
        s,t,p=self.fresh()
        p["records"][0]["shortlist_sense"]="different"
        self.assertTrue(any("English definition snapshot mismatch" in e for e in validate_data(s,t,p)))

    def test_myanmar_snapshot_is_pinned(self):
        s,t,p=self.fresh()
        p["records"][0]["shortlist_myanmar_meaning"]="မတူညီသော"
        self.assertTrue(any("Myanmar meaning snapshot mismatch" in e for e in validate_data(s,t,p)))

    def test_example_snapshot_is_pinned(self):
        s,t,p=self.fresh()
        p["records"][0]["shortlist_example"]="A different example."
        self.assertTrue(any("example snapshot mismatch" in e for e in validate_data(s,t,p)))

    def test_task_id_cannot_be_swapped(self):
        s,t,p=self.fresh()
        p["records"][0]["task_id"]=p["records"][1]["task_id"]
        self.assertTrue(any("task/POS binding mismatch" in e or "duplicate record/task" in e for e in validate_data(s,t,p)))

    def test_cambridge_cefr_label_cannot_be_changed(self):
        s,t,p=self.fresh()
        cam=next(o for o in p["records"][0]["source_observations"] if o["publisher"]=="Cambridge University Press")
        cam["cefr_label"]="C1"
        self.assertTrue(any("Cambridge exact-sense source/label mismatch" in e for e in validate_data(s,t,p)))

    def test_cambridge_403_limitation_cannot_be_hidden(self):
        s,t,p=self.fresh()
        cam=next(o for o in p["records"][0]["source_observations"] if o["publisher"]=="Cambridge University Press")
        cam["direct_page_access"]="CONFIRMED"
        self.assertTrue(any("Cambridge direct-access limitation" in e for e in validate_data(s,t,p)))

    def test_oxford_pdf_line_locator_is_pinned(self):
        s,t,p=self.fresh()
        pdf=next(o for o in p["records"][0]["source_observations"] if o["resource"]=="The Oxford 3000 by CEFR level static PDF")
        pdf["pdf_line"]=999
        self.assertTrue(any("Oxford PDF line/page/scope provenance" in e for e in validate_data(s,t,p)))

    def test_oxford_pdf_is_not_misrepresented_as_exact_sense_tag(self):
        s,t,p=self.fresh()
        pdf=next(o for o in p["records"][0]["source_observations"] if o["resource"]=="The Oxford 3000 by CEFR level static PDF")
        pdf["sense_alignment"]="MATCHES_SHORTLIST_SENSE"
        self.assertTrue(any("Oxford PDF line/page/scope provenance" in e for e in validate_data(s,t,p)))

    def test_oxford_online_current_list_observation_is_pinned(self):
        s,t,p=self.fresh()
        dynamic=next(o for o in p["records"][0]["source_observations"] if o["resource"]=="Oxford 3000 and 5000 current online wordlist search-index extract")
        dynamic["cefr_label"]="C1"
        self.assertTrue(any("current Oxford online-list observation missing or altered" in e for e in validate_data(s,t,p)))

    def test_wonder_static_and_current_oxford_version_conflict_is_preserved(self):
        s,t,p=self.fresh()
        rec=next(r for r in p["records"] if r["headword"]=="wonder")
        labels={o["cefr_label"] for o in rec["source_observations"] if o["publisher"]=="Oxford University Press"}
        self.assertEqual(labels,{"B1","B2"})

    def test_packet_retains_source_urls_without_mutating_canonical_task(self):
        s,t,p=self.fresh()
        rec=p["records"][0]
        task=next(x for x in t["tasks"] if x["task_id"]==rec["task_id"])
        self.assertTrue(rec["source_urls"])
        self.assertEqual(task["review_status"],"PENDING_INDEPENDENT_REVIEW")
        self.assertFalse(task["approval"])
        self.assertEqual(validate_data(s,t,p),[])

    def test_packet_source_url_list_is_required(self):
        s,t,p=self.fresh()
        p["records"][0]["source_urls"]=[]
        self.assertTrue(any("source URL list does not exactly match observations" in e for e in validate_data(s,t,p)))

    def test_task_review_dimensions_remain_pending(self):
        s,t,p=self.fresh()
        task=next(x for x in t["tasks"] if x["task_id"]==p["records"][0]["task_id"])
        task["exact_sense_cefr_review"]="APPROVED"
        self.assertTrue(any("task review field exact_sense_cefr_review" in e for e in validate_data(s,t,p)))

    def test_wordnet_mapping_is_not_invented(self):
        s,t,p=self.fresh()
        p["legacy_wordnet_context"]["headword_synset_mapping_performed"]=True
        self.assertTrue(any("historical WordNet surface finding" in e for e in validate_data(s,t,p)))

    def test_wordnet_lineage_remains_unresolved(self):
        s,t,p=self.fresh()
        p["legacy_wordnet_context"]["status"]="NO_WORDNET_HISTORY"
        self.assertTrue(any("historical WordNet surface finding" in e for e in validate_data(s,t,p)))

    def test_named_entity_screen_is_not_claimed_complete(self):
        s,t,p=self.fresh()
        p["named_entity_screen"]["completed"]=True
        self.assertTrue(any("named-entity" in e for e in validate_data(s,t,p)))

    def test_observation_date_is_pinned(self):
        s,t,p=self.fresh()
        p["records"][0]["source_observed_on"]="2026-12-01"
        self.assertTrue(any("candidate level or observation date" in e for e in validate_data(s,t,p)))

    def test_packet_cannot_add_an_unexpected_headword(self):
        s,t,p=self.fresh()
        p["records"][0]["headword"]="invented"
        self.assertTrue(any("unexpected B1 headword" in e or "B1 headword set" in e for e in validate_data(s,t,p)))

    def test_duplicate_records_are_rejected(self):
        s,t,p=self.fresh()
        p["records"][1]=copy.deepcopy(p["records"][0])
        self.assertTrue(any("duplicate record/task" in e for e in validate_data(s,t,p)))

    def test_current_online_wordlist_access_limitation_is_preserved(self):
        s,t,p=self.fresh()
        dynamic=next(o for o in p["records"][0]["source_observations"] if o["resource"]=="Oxford 3000 and 5000 current online wordlist search-index extract")
        dynamic["direct_page_access"]="CONFIRMED"
        self.assertTrue(any("Oxford online-list access limitation" in e for e in validate_data(s,t,p)))


    def test_prior_global_audit_blob_is_pinned(self):
        s,t,p=self.fresh()
        p["prior_global_source_audit"]["blob_sha"]="0"*40
        self.assertTrue(any("prior global source-provenance audit" in e for e in validate_data(s,t,p)))

    def test_original_source_metadata_has_zero_exact_sense_cefr_labels(self):
        s,t,p=self.fresh()
        p["source_metadata_risk"]["exact_sense_cefr_labels_in_original_source_metadata"]=1
        self.assertTrue(any("historical original-source CEFR gap" in e for e in validate_data(s,t,p)))

    def test_original_source_status_distribution_must_sum_to_one_thousand(self):
        s,t,p=self.fresh()
        p["source_metadata_risk"]["original_source_status_distribution"]["AI_ASSISTED_DRAFT_PENDING_INDEPENDENT_REVIEW"]=703
        self.assertTrue(any("historical original-source CEFR gap" in e for e in validate_data(s,t,p)))

    def test_wordnet_surface_search_does_not_claim_historical_lineage_is_clear(self):
        s,t,p=self.fresh()
        p["legacy_wordnet_context"]["prior_surface_audit"]["full_historical_lineage_verified"]=True
        self.assertTrue(any("historical WordNet surface finding" in e for e in validate_data(s,t,p)))

    def test_named_entity_surface_heuristic_does_not_claim_full_screen(self):
        s,t,p=self.fresh()
        p["named_entity_screen"]["prior_surface_audit"]["full_named_entity_screen_completed"]=True
        self.assertTrue(any("named-entity surface heuristic" in e for e in validate_data(s,t,p)))

if __name__=="__main__":
    unittest.main(verbosity=2)
