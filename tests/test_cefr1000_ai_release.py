#!/usr/bin/env python3
"""Adversarial tests for the AI-reviewed CEFR-1000 release profile."""
from __future__ import annotations
import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "qa"))
from validate_cefr1000_ai_release import (
    SHORTLIST_PATH, REGISTER_PATH, EVIDENCE_PATH, read, validate_ai_release
)

class AIReleaseGateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shortlist = read(SHORTLIST_PATH)
        cls.register = read(REGISTER_PATH)
        cls.evidence = read(EVIDENCE_PATH)

    def fresh(self):
        return tuple(copy.deepcopy(x) for x in (self.shortlist, self.register, self.evidence))

    def test_current_staging_is_valid_and_blocked(self):
        s, r, e = self.fresh()
        self.assertEqual(validate_ai_release(s, r, e, release=False), [])

    def test_current_staging_cannot_release(self):
        s, r, e = self.fresh()
        self.assertTrue(validate_ai_release(s, r, e, release=True))

    def test_frozen_input_blob_sha_mismatch_blocks(self):
        s, r, e = self.fresh()
        actual = {"shortlist_blob_sha":"0"*40,"review_tasks_blob_sha":e["frozen_inputs"]["review_tasks_blob_sha"],"ai_review_register_blob_sha":e["frozen_inputs"]["ai_review_register_blob_sha"]}
        self.assertTrue(validate_ai_release(s, r, e, actual_blob_shas=actual))

    def ready(self):
        s, r, e = self.fresh()
        for row in r["entries"]:
            row["ai_review_status"] = "AI_REVIEWED_PASS"
            row["ai_review"] = {
                "overall_verdict":"PASS", "independent_review":False, "human_signoff":False,
                "approval":False, "release_eligible":False,
                "dimensions":{key:{"status":"PASS","finding":"Synthetic passing test fixture"} for key in (
                    "english_definition","myanmar_meaning","example_sentence","exact_sense_cefr",
                    "cross_level_conflict","legacy_wordnet_provenance","named_entity_risk","unsubstantiated_cefr_risk"
                )}
            }
        r["summary"]={"total":1000,"ai_reviewed":1000,"pending_ai_review":0,"ai_reviewed_hold":0,"ai_reviewed_pass":1000,"release_eligible":0}
        for level in ("A1","A2","B1","B2","C1"):
            r["counts_by_level"][level]={"total":200,"ai_reviewed":200,"pending":0,"hold":0,"pass":200}
        e["release_status"]="AI_REVIEWED_RELEASE_READY"
        e["candidate_commit_sha"]="a"*40
        e["final_ai_manifest_sha256"]="b"*64
        e["current_blockers"]=[]
        e["frozen_inputs"]["ai_review_register_blob_sha"]="c"*40
        e["gates"]["ai_editorial_review"]["status"]="VERIFIED"
        e["gates"]["ai_editorial_review"]["current_counts"]={"total":1000,"ai_reviewed":1000,"pending":0,"hold":0,"pass":1000}
        audio=e["gates"]["machine_audio_qa"]
        audio["status"]="VERIFIED"
        for voice in ("George","Emma"):
            item=audio["voices"][voice]
            item.update({
                "generated":True,"manifest_url":"https://example.test/"+voice+"/manifest.json","manifest_sha256":"1"*64,
                "integrity_report_url":"https://example.test/"+voice+"/integrity.json","integrity_report_sha256":"2"*64,
                "asr_report_url":"https://example.test/"+voice+"/asr.json","asr_report_sha256":"3"*64,
                "asr_passed_unique_files":1996,"asr_failed_unique_files":0,
                "unresolved_pronunciation_risks":0,"source_text_manifest_sha256":"4"*64
            })
        browser=e["gates"]["browser_mobile_regression"]
        browser["status"]="VERIFIED"
        browser["physical_iphone_safari_required"]=True
        browser["test_runs"]=[
            {"suite":suite,"run_id":100+i,"job_id":200+i,"conclusion":"success","test_count":5,"passed":5,
             "tested_commit_sha":"a"*40,"manifest_sha256":"b"*64}
            for i,suite in enumerate(("desktop_chromium","desktop_webkit","mobile_chromium","mobile_webkit"))
        ]
        e["gates"]["human_audio_listening"]={
            "status":"VERIFIED","expected_unique_mp3_files_total":3992,"verified_unique_mp3_files":3992,
            "expected_voice_use_slots_total":4000,"verified_voice_use_slots_total":4000,
            "signoffs":[{"result":"PASS","reviewer_identity":"Synthetic test fixture only",
                "signed_at":"2026-12-02T00:00:00Z","evidence_url":"https://example.test/listening.json",
                "evidence_sha256":"7"*64,"verified_unique_mp3_files":3992,"verified_voice_use_slots_total":4000}]
        }
        e["gates"]["physical_iphone_safari"]={
            "status":"VERIFIED","device_type":"PHYSICAL_IPHONE","physical_device_confirmed":True,
            "device_model":"Synthetic iPhone test fixture","ios_version":"Synthetic iOS",
            "safari_version":"Synthetic Safari","tester_identity":"Synthetic test fixture only",
            "tested_at":"2026-12-02T00:00:00Z","tested_routes":["vocabulary","audio"],
            "results":[{"route":"vocabulary","result":"PASS"},{"route":"audio","result":"PASS"}],
            "evidence_url":"https://example.test/iphone.json","evidence_sha256":"8"*64
        }
        hosting=e["gates"]["github_pages_hosting"]
        hosting["status"]="VERIFIED"
        hosting["measurements"]={
            "source_repository_bytes":1000000,"published_site_bytes":2000000,"deployment_duration_seconds":120,
            "forecast_monthly_bandwidth_bytes":1000000000,"builds_last_hour":4,"custom_actions_workflow":True,
            "observed_on":"2026-12-02","evidence_url":"https://example.test/hosting.json"
        }
        preservation=e["gates"]["production_asset_preservation"]
        preservation["status"]="VERIFIED"
        preservation["receipt_url"]="https://example.test/preservation.json"
        for key,item in preservation["assets"].items():
            item["before_sha256"]="5"*64
            item["after_sha256"]="5"*64
        deployment=e["gates"]["production_deployment"]
        deployment.update({
            "status":"VERIFIED","run_id":300,"deployed_commit_sha":"a"*40,
            "production_url":"https://example.test","http_status":200,"deployed_at":"2026-12-02T00:00:00Z",
            "served_manifest_sha256":"b"*64
        })
        return s,r,e

    def test_complete_ai_profile_uses_ai_vocab_review_but_requires_listening_and_iphone(self):
        s,r,e=self.ready()
        self.assertEqual(validate_ai_release(s,r,e,release=True), [])
        self.assertIs(e["profile_disclosures"]["independent_human_review_required"], False)
        self.assertIs(e["profile_disclosures"]["human_listening_required"], True)
        self.assertIs(e["profile_disclosures"]["physical_iphone_safari_required"], True)

    def test_missing_real_listening_signoff_blocks_release(self):
        s,r,e=self.ready()
        e["gates"]["human_audio_listening"]["signoffs"]=[]
        self.assertTrue(validate_ai_release(s,r,e,release=True))

    def test_partial_human_listening_coverage_blocks_release(self):
        s,r,e=self.ready()
        e["gates"]["human_audio_listening"]["signoffs"][0]["verified_unique_mp3_files"]=3991
        self.assertTrue(validate_ai_release(s,r,e,release=True))

    def test_physical_iphone_results_must_cover_each_route(self):
        s,r,e=self.ready()
        e["gates"]["physical_iphone_safari"]["results"].pop()
        self.assertTrue(validate_ai_release(s,r,e,release=True))

    def test_missing_physical_iphone_safari_evidence_blocks_release(self):
        s,r,e=self.ready()
        e["gates"]["physical_iphone_safari"]["physical_device_confirmed"]=False
        self.assertTrue(validate_ai_release(s,r,e,release=True))

    def test_one_pending_ai_row_blocks_release(self):
        s,r,e=self.ready()
        r["entries"][0]["ai_review_status"]="PENDING_AI_REVIEW"
        r["entries"][0]["ai_review"]=None
        r["summary"].update({"ai_reviewed":999,"pending_ai_review":1,"ai_reviewed_pass":999})
        level=r["entries"][0]["level"]
        r["counts_by_level"][level].update({"ai_reviewed":199,"pending":1,"pass":199})
        e["gates"]["ai_editorial_review"]["current_counts"].update({"ai_reviewed":999,"pending":1,"pass":999})
        self.assertTrue(validate_ai_release(s,r,e,release=True))

    def test_one_ai_hold_blocks_release(self):
        s,r,e=self.ready()
        row=r["entries"][0]
        row["ai_review_status"]="AI_REVIEWED_HOLD"
        row["ai_review"]["overall_verdict"]="HOLD"
        r["summary"].update({"ai_reviewed_hold":1,"ai_reviewed_pass":999})
        level=row["level"]
        r["counts_by_level"][level].update({"hold":1,"pass":199})
        e["gates"]["ai_editorial_review"]["current_counts"].update({"hold":1,"pass":999})
        self.assertTrue(validate_ai_release(s,r,e,release=True))

    def test_audio_missing_or_wrong_locale_blocks(self):
        s,r,e=self.ready()
        e["gates"]["machine_audio_qa"]["voices"]["George"]["manifest_sha256"]=None
        e["gates"]["machine_audio_qa"]["voices"]["Emma"]["locale"]="en-US"
        self.assertTrue(validate_ai_release(s,r,e,release=True))

    def test_asr_must_cover_every_unique_file(self):
        s,r,e=self.ready()
        e["gates"]["machine_audio_qa"]["voices"]["George"]["asr_passed_unique_files"]=1995
        e["gates"]["machine_audio_qa"]["voices"]["George"]["asr_failed_unique_files"]=1
        self.assertTrue(validate_ai_release(s,r,e,release=True))

    def test_browser_suite_must_match_candidate_and_manifest(self):
        s,r,e=self.ready()
        e["gates"]["browser_mobile_regression"]["test_runs"][0]["tested_commit_sha"]="0"*40
        e["gates"]["browser_mobile_regression"]["test_runs"].pop()
        self.assertTrue(validate_ai_release(s,r,e,release=True))

    def test_hosting_limit_overrun_blocks(self):
        s,r,e=self.ready()
        e["gates"]["github_pages_hosting"]["measurements"]["published_site_bytes"]=1073741824
        self.assertTrue(validate_ai_release(s,r,e,release=True))

    def test_custom_actions_workflow_build_rate_exception_is_explicit(self):
        s,r,e=self.ready()
        e["gates"]["github_pages_hosting"]["measurements"]["builds_last_hour"]=20
        self.assertEqual(validate_ai_release(s,r,e,release=True), [])
        e["gates"]["github_pages_hosting"]["measurements"]["custom_actions_workflow"]=False
        self.assertTrue(validate_ai_release(s,r,e,release=True))

    def test_production_preservation_hash_mismatch_blocks(self):
        s,r,e=self.ready()
        e["gates"]["production_asset_preservation"]["assets"]["george_production_audio"]["after_sha256"]="6"*64
        self.assertTrue(validate_ai_release(s,r,e,release=True))

    def test_deployment_must_match_candidate_and_return_http_200(self):
        s,r,e=self.ready()
        e["gates"]["production_deployment"]["deployed_commit_sha"]="0"*40
        e["gates"]["production_deployment"]["http_status"]=503
        self.assertTrue(validate_ai_release(s,r,e,release=True))

if __name__ == "__main__":
    unittest.main(verbosity=2)
