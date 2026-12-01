#!/usr/bin/env python3
"""Adversarial tests for A2 exact-sense CEFR research provenance."""
from __future__ import annotations
import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "qa"))
from audit_cefr1000_a2_exact_sense import PACKET_PATH, SHORTLIST_PATH, TASKS_PATH, read_json, validate_data


class A2ExactSenseResearchTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shortlist = read_json(SHORTLIST_PATH)
        cls.tasks = read_json(TASKS_PATH)
        cls.packet = read_json(PACKET_PATH)

    def fresh(self):
        return copy.deepcopy(self.shortlist), copy.deepcopy(self.tasks), copy.deepcopy(self.packet)

    def test_packet_is_valid_and_unapproved(self):
        self.assertEqual(validate_data(*self.fresh()), [])

    def test_fabricated_independent_signoff_is_rejected(self):
        s,t,p=self.fresh(); p["records"][0]["independent_signoff"]=True
        self.assertTrue(any("independent signoff" in e for e in validate_data(s,t,p)))

    def test_fabricated_reviewer_is_rejected(self):
        s,t,p=self.fresh(); p["records"][0]["independent_reviewer"]="fake"
        self.assertTrue(any("reviewer status/identity" in e for e in validate_data(s,t,p)))

    def test_release_approval_is_rejected(self):
        s,t,p=self.fresh(); p["records"][0]["release_approval"]=True
        self.assertTrue(any("approval boundary" in e for e in validate_data(s,t,p)))

    def test_cross_level_label_cannot_be_erased(self):
        s,t,p=self.fresh(); p["records"][0]["source_observations"][0]["cefr_label"]="C1"
        self.assertTrue(any("invalid or missing CEFR label" in e for e in validate_data(s,t,p)))

    def test_task_binding_cannot_be_swapped(self):
        s,t,p=self.fresh(); p["records"][0]["task_id"]=p["records"][1]["task_id"]
        self.assertTrue(any("duplicate A2 record" in e for e in validate_data(s,t,p)))

    def test_source_url_must_be_official_https(self):
        s,t,p=self.fresh(); p["records"][0]["source_observations"][0]["source_url"]="http://example.invalid"
        self.assertTrue(any("official Cambridge HTTPS URL" in e for e in validate_data(s,t,p)))

    def test_shortlist_hold_cannot_be_removed(self):
        s,t,p=self.fresh()
        word=p["records"][0]["headword"]
        entry=next(x for x in s["entries"] if x["level"]=="A2" and x["word"]==word)
        entry["editorial_hold"]=False
        self.assertTrue(any("shortlist editorial hold removed" in e for e in validate_data(s,t,p)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
