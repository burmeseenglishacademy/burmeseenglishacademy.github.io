"""Adversarial tests for the C1 naval/treasury exact-sense research packet."""
from pathlib import Path
import copy
import hashlib
import json
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from audit_cefr1000_c1_naval_treasury import audit

FILES = (
    "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-NAVAL-TREASURY-EXACT-SENSE-NAMED-ENTITY-TRIAGE.json",
    "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-NAVAL-TREASURY-EXACT-SENSE-NAMED-ENTITY-TRIAGE.md",
    "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json",
    "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json",
)

class NavalTreasuryPacketTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for rel in FILES:
            target = self.root / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / rel, target)

    def packet(self):
        return json.loads((self.root / FILES[0]).read_text(encoding="utf-8"))

    def save(self, data):
        (self.root / FILES[0]).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def test_git_blob_sha_uses_nul_terminated_header(self):
        path = self.root / "blob-test.bin"
        path.write_bytes(b"abc")
        expected = hashlib.sha1(b"blob 3" + bytes([0]) + b"abc").hexdigest()
        from audit_cefr1000_c1_naval_treasury import git_blob_sha
        self.assertEqual(git_blob_sha(path), expected)

    def test_current_packet_passes_as_author_side_research_only(self):
        self.assertEqual(audit(self.root), [])

    def test_note_must_explicitly_deny_independent_signoff(self):
        path = self.root / FILES[1]
        path.write_text(path.read_text(encoding="utf-8").replace("This is not independent signoff.", ""), encoding="utf-8")
        self.assertTrue(any("explicitly deny independent signoff" in e for e in audit(self.root)))

    def test_search_and_http_403_provenance_is_required(self):
        data = self.packet()
        for row in data["entries"]:
            for source in row["source_evidence"]:
                self.assertTrue(source.get("source_search_result_ref"))
                self.assertTrue(source.get("direct_open_attempt_ref"))
                self.assertEqual(source.get("direct_open_status"), "HTTP_403_FORBIDDEN")
        treasury_cambridge = data["entries"][1]["source_evidence"][0]
        self.assertIn("treasury (American Dictionary)", treasury_cambridge["additional_surface_forms"])

    def test_naval_cefr_conflict_cannot_be_erased(self):
        data = self.packet()
        source = next(s for s in data["entries"][0]["source_evidence"] if "cambridge.org" in s["url"])
        source["cefr_label"] = "C1"
        self.save(data)
        self.assertTrue(any("CEFR label/scope mismatch" in e for e in audit(self.root)))

    def test_treasury_named_entity_risk_is_mandatory(self):
        data = self.packet()
        data["entries"][1]["wordnet_and_named_entity_provenance"]["named_entity_sense_review"] = "NOT_REQUIRED"
        self.save(data)
        self.assertTrue(any("named-entity/lexical-unit review" in e for e in audit(self.root)))

    def test_source_cannot_claim_direct_page_opened(self):
        data = self.packet()
        data["entries"][0]["source_evidence"][0]["direct_page_opened"] = True
        self.save(data)
        self.assertTrue(any("direct-page access" in e for e in audit(self.root)))

    def test_research_cannot_claim_independent_approval(self):
        data = self.packet()
        data["approval"] = True
        self.save(data)
        self.assertTrue(any("cannot claim independent review or approval" in e for e in audit(self.root)))

    def test_wrong_headword_binding_fails(self):
        data = self.packet()
        data["entries"][0]["headword"] = "navy"
        self.save(data)
        self.assertTrue(any("headword/POS/level/disposition mismatch" in e for e in audit(self.root)))

    def test_lowercase_treasury_cannot_hide_source_surface_form(self):
        data = self.packet()
        data["entries"][1]["source_evidence"][0]["surface_form"] = "treasury"
        self.save(data)
        self.assertTrue(any("source surface form mismatch" in e for e in audit(self.root)))

    def test_review_task_blob_drift_fails(self):
        path = self.root / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
        path.write_text(path.read_text(encoding="utf-8") + " ", encoding="utf-8")
        self.assertTrue(any("review_tasks_blob_sha" in e for e in audit(self.root)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
