"""Adversarial tests for the dated C1 signature/diverse/racism/upgrade/copyright/noble packet."""
from __future__ import annotations

import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from audit_cefr1000_c1_signature_diverse_racism_upgrade_copyright_noble import audit_data


class C1PacketAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.packet = json.loads((ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-SIGNATURE-DIVERSE-RACISM-UPGRADE-COPYRIGHT-NOBLE.json").read_text(encoding="utf-8"))
        cls.shortlist = json.loads((ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json").read_text(encoding="utf-8"))
        cls.tasks = json.loads((ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json").read_text(encoding="utf-8"))

    def mutated(self):
        return copy.deepcopy(self.packet), copy.deepcopy(self.shortlist), copy.deepcopy(self.tasks)

    def errors(self, packet=None, shortlist=None, tasks=None):
        return audit_data(packet or self.packet, shortlist or self.shortlist, tasks or self.tasks)

    def test_01_current_packet_passes_integrity_only(self):
        self.assertEqual(self.errors(), [])

    def test_02_wrong_shortlist_pin_fails(self):
        p,s,t=self.mutated(); p["frozen_shortlist_blob_sha"]="0"*40
        self.assertTrue(any("shortlist blob SHA" in x for x in self.errors(p,s,t)))

    def test_03_wrong_task_pin_fails(self):
        p,s,t=self.mutated(); p["frozen_review_tasks_blob_sha"]="0"*40
        self.assertTrue(any("review-task blob SHA" in x for x in self.errors(p,s,t)))

    def test_04_wrong_project_scope_fails(self):
        p,s,t=self.mutated(); p["project"]="superseded 5000"
        self.assertTrue(any("scope/project" in x for x in self.errors(p,s,t)))

    def test_05_wrong_observation_date_fails(self):
        p,s,t=self.mutated(); p["observed_on"]="2099-01-01"
        self.assertTrue(any("packet observation date" in x for x in self.errors(p,s,t)))

    def test_06_missing_record_fails(self):
        p,s,t=self.mutated(); p["records"].pop()
        self.assertTrue(any("exactly 6 records" in x for x in self.errors(p,s,t)))

    def test_07_duplicate_record_fails(self):
        p,s,t=self.mutated(); p["records"][-1]=copy.deepcopy(p["records"][0])
        self.assertTrue(any("duplicate task id" in x for x in self.errors(p,s,t)))

    def test_08_unknown_task_fails(self):
        p,s,t=self.mutated(); p["records"][0]["task_id"]="CEFR1000-C1-9999"
        self.assertTrue(any("unexpected task id" in x for x in self.errors(p,s,t)))

    def test_09_wrong_shortlist_index_fails(self):
        p,s,t=self.mutated(); p["records"][0]["shortlist_index"]=4
        self.assertTrue(any("shortlist index mismatch" in x for x in self.errors(p,s,t)))

    def test_10_wrong_headword_fails(self):
        p,s,t=self.mutated(); p["records"][0]["headword"]="signatures"
        self.assertTrue(any("headword mismatch" in x for x in self.errors(p,s,t)))

    def test_11_wrong_pos_fails(self):
        p,s,t=self.mutated(); p["records"][0]["part_of_speech"]="verb"
        self.assertTrue(any("part of speech mismatch" in x for x in self.errors(p,s,t)))

    def test_12_wrong_level_fails(self):
        p,s,t=self.mutated(); p["records"][0]["provisional_level"]="B1"
        self.assertTrue(any("provisional level mismatch" in x for x in self.errors(p,s,t)))

    def test_13_missing_source_fails(self):
        p,s,t=self.mutated(); p["records"][0]["sources"]=[]
        self.assertTrue(any("at least two source records" in x for x in self.errors(p,s,t)))

    def test_14_insecure_source_url_fails(self):
        p,s,t=self.mutated(); p["records"][0]["sources"][0]["url"]="http://dictionary.cambridge.org/a"
        self.assertTrue(any("untrusted or invalid publisher URL" in x for x in self.errors(p,s,t)))

    def test_15_wrong_publisher_host_fails(self):
        p,s,t=self.mutated(); p["records"][0]["sources"][0]["url"]="https://example.com/dictionary"
        self.assertTrue(any("untrusted or invalid publisher URL" in x for x in self.errors(p,s,t)))

    def test_16_missing_observation_date_fails(self):
        p,s,t=self.mutated(); p["records"][0]["sources"][0]["observed_on"]=None
        self.assertTrue(any("source observation date" in x for x in self.errors(p,s,t)))

    def test_17_invalid_cefr_label_fails(self):
        p,s,t=self.mutated(); p["records"][0]["sources"][0]["cefr_label"]="C3"
        self.assertTrue(any("invalid CEFR label" in x for x in self.errors(p,s,t)))

    def test_18_direct_page_without_lines_fails(self):
        p,s,t=self.mutated(); src=p["records"][0]["sources"][0]
        src["direct_open_status"]="HTTP_200"; src.pop("line_range",None)
        self.assertTrue(any("valid inspected line range" in x for x in self.errors(p,s,t)))

    def test_19_search_extract_cannot_claim_inspected_lines(self):
        p,s,t=self.mutated(); src=p["records"][0]["sources"][0]
        src["line_range"]=[10,20]
        self.assertTrue(any("line range cannot be claimed" in x for x in self.errors(p,s,t)))

    def test_20_editorial_hold_cannot_be_removed(self):
        p,s,t=self.mutated(); s["entries"][803]["editorial_hold"]=False
        self.assertTrue(any("editorial hold removed" in x for x in self.errors(p,s,t)))

    def test_21_shortlist_review_flag_cannot_be_forged(self):
        p,s,t=self.mutated(); s["entries"][803]["reviewed_english"]=True
        self.assertTrue(any("must remain false" in x for x in self.errors(p,s,t)))

    def test_22_task_approval_cannot_be_forged(self):
        p,s,t=self.mutated(); next(x for x in t["tasks"] if x["task_id"]=="CEFR1000-C1-0804")["approval"]=True
        self.assertTrue(any("must remain pending and unapproved" in x for x in self.errors(p,s,t)))

    def test_23_reviewer_identity_cannot_be_fabricated(self):
        p,s,t=self.mutated(); next(x for x in t["tasks"] if x["task_id"]=="CEFR1000-C1-0804")["reviewer_identity"]="self"
        self.assertTrue(any("identity/signature must remain unset" in x for x in self.errors(p,s,t)))

    def test_24_pending_review_dimensions_cannot_be_changed(self):
        p,s,t=self.mutated(); next(x for x in t["tasks"] if x["task_id"]=="CEFR1000-C1-0804")["myanmar_meaning_review"]="APPROVED"
        self.assertTrue(any("must remain PENDING" in x for x in self.errors(p,s,t)))

    def test_25_frozen_example_must_match_shortlist(self):
        p,s,t=self.mutated(); p["records"][0]["editorial_triage"]["frozen_example"]="A forged sentence."
        self.assertTrue(any("not the frozen example" in x for x in self.errors(p,s,t)))

    def test_26_related_pos_cannot_support_copyright_noun(self):
        p,s,t=self.mutated()
        copyright=next(x for x in p["records"] if x["headword"]=="copyright")
        related=next(x for x in copyright["sources"] if x["cefr_label"]=="C1")
        related["sense_relation"]="exact"
        self.assertTrue(any("copyright: Oxford C1 adjective tag" in x for x in self.errors(p,s,t)))

    def test_27_wordnet_or_untrusted_source_is_rejected(self):
        p,s,t=self.mutated()
        p["records"][0]["sources"][0]["publisher"]="WordNet"
        p["records"][0]["sources"][0]["url"]="https://wordnet.princeton.edu/"
        self.assertTrue(any("untrusted or invalid publisher URL" in x for x in self.errors(p,s,t)))

    def test_28_http_200_must_have_ordered_line_range(self):
        p,s,t=self.mutated()
        src=next(x for x in p["records"][2]["sources"] if x["direct_open_status"]=="HTTP_200")
        src["line_range"]=[144,88]
        self.assertTrue(any("valid inspected line range" in x for x in self.errors(p,s,t)))

    def test_29_packet_cannot_claim_approval(self):
        p,s,t=self.mutated(); p["approval_state"]="INDEPENDENTLY_APPROVED"
        self.assertTrue(any("no review/approval" in x for x in self.errors(p,s,t)))

    def test_30_methodology_caveat_is_required(self):
        p,s,t=self.mutated(); p["methodology_caveat"]={}
        self.assertTrue(any("methodology caveat" in x for x in self.errors(p,s,t)))


if __name__ == "__main__":
    unittest.main()
