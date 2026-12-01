"""Adversarial tests for C1 consistently/naval/popularity research provenance."""
from pathlib import Path
import hashlib
import json
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from audit_cefr1000_c1_consistently_naval_popularity import audit, git_blob_sha

PACKET = "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-CONSISTENTLY-NAVAL-POPULARITY-CONFLICTS.json"
SHORTLIST = "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS = "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
FILES = (PACKET, SHORTLIST, TASKS)

class C1ConsistentlyNavalPopularityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for rel in FILES:
            target = self.root / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / rel, target)

    def load(self, rel):
        return json.loads((self.root / rel).read_text(encoding="utf-8"))

    def save(self, rel, value):
        (self.root / rel).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def packet(self):
        return self.load(PACKET)

    def save_packet(self, value):
        self.save(PACKET, value)

    def shortlist(self):
        return self.load(SHORTLIST)

    def save_shortlist(self, value):
        self.save(SHORTLIST, value)

    def tasks(self):
        return self.load(TASKS)

    def save_tasks(self, value):
        self.save(TASKS, value)

    def errors(self):
        return audit(self.root)

    def row(self, word):
        return next(x for x in self.packet()["entries"] if x["headword"] == word)

    def test_packet_passes_as_author_side_only(self):
        self.assertEqual(self.errors(), [])

    def test_git_blob_sha_uses_nul_terminated_header(self):
        path = self.root / "blob.bin"
        path.write_bytes(b"abc")
        self.assertEqual(git_blob_sha(path), hashlib.sha1(b"blob 3" + bytes([0]) + b"abc").hexdigest())

    def test_packet_cannot_claim_independent_review(self):
        data = self.packet()
        data["independent_review"] = True
        self.save_packet(data)
        self.assertTrue(any("provenance/status mismatch" in e for e in self.errors()))

    def test_packet_cannot_claim_approval(self):
        data = self.packet()
        data["approval"] = True
        self.save_packet(data)
        self.assertTrue(any("provenance/status mismatch" in e for e in self.errors()))

    def test_shortlist_blob_pin_is_immutable(self):
        data = self.packet()
        data["shortlist_blob_sha"] = "f" * 40
        self.save_packet(data)
        self.assertTrue(any("provenance/status mismatch" in e for e in self.errors()))

    def test_task_blob_pin_is_immutable(self):
        data = self.packet()
        data["review_tasks_blob_sha"] = "f" * 40
        self.save_packet(data)
        self.assertTrue(any("provenance/status mismatch" in e for e in self.errors()))

    def test_wrong_task_id_fails(self):
        data = self.packet()
        data["entries"][0]["task_id"] = "CEFR1000-C1-9999"
        self.save_packet(data)
        self.assertTrue(self.errors())

    def test_frozen_headword_mismatch_fails(self):
        data = self.packet()
        data["entries"][0]["headword"] = "consistent"
        self.save_packet(data)
        self.assertTrue(any("packet headword" in e for e in self.errors()))

    def test_part_of_speech_mismatch_fails(self):
        data = self.packet()
        data["entries"][1]["part_of_speech"] = "noun"
        self.save_packet(data)
        self.assertTrue(any("packet headword" in e for e in self.errors()))

    def test_cambridge_consistently_c2_cannot_be_downgraded(self):
        data = self.packet()
        data["entries"][0]["source_evidence"][0]["cefr_label"] = "B2"
        self.save_packet(data)
        self.assertTrue(any("source 0 URL/CEFR/scope/access provenance mismatch" in e for e in self.errors()))

    def test_oxford_consistently_topic_tag_cannot_be_called_exact_sense(self):
        data = self.packet()
        data["entries"][0]["source_evidence"][1]["cefr_scope"] = "EXACT_ADVERB_SENSE_LABEL"
        self.save_packet(data)
        self.assertTrue(any("source 1 URL/CEFR/scope/access provenance mismatch" in e for e in self.errors()))

    def test_cambridge_naval_c2_cannot_be_changed_to_c1(self):
        data = self.packet()
        data["entries"][1]["source_evidence"][0]["cefr_label"] = "C1"
        self.save_packet(data)
        self.assertTrue(any("source 0 URL/CEFR/scope/access provenance mismatch" in e for e in self.errors()))

    def test_oxford_naval_c1_direct_inspection_cannot_be_erased(self):
        data = self.packet()
        data["entries"][1]["source_evidence"][1]["direct_page_opened"] = False
        self.save_packet(data)
        self.assertTrue(any("source 1 URL/CEFR/scope/access provenance mismatch" in e for e in self.errors()))

    def test_direct_inspection_line_range_is_required(self):
        data = self.packet()
        data["entries"][1]["source_evidence"][1]["direct_page_line_start"] = None
        self.save_packet(data)
        self.assertTrue(any("source 1 URL/CEFR/scope/access provenance mismatch" in e for e in self.errors()))

    def test_popularity_cambridge_b2_cannot_be_invented_as_c1(self):
        data = self.packet()
        data["entries"][2]["source_evidence"][0]["cefr_label"] = "C1"
        self.save_packet(data)
        self.assertTrue(any("source 0 URL/CEFR/scope/access provenance mismatch" in e for e in self.errors()))

    def test_unlabelled_oxford_popularity_must_not_receive_a_band(self):
        data = self.packet()
        data["entries"][2]["source_evidence"][1]["cefr_label"] = "C1"
        self.save_packet(data)
        self.assertTrue(any("source 1 URL/CEFR/scope/access provenance mismatch" in e for e in self.errors()))

    def test_task_approval_cannot_be_forged(self):
        data = self.tasks()
        row = next(x for x in data["tasks"] if x["task_id"] == "CEFR1000-C1-0814")
        row["approval"] = True
        self.save_tasks(data)
        self.assertTrue(any("review-task blob SHA mismatch" in e for e in self.errors()))

    def test_shortlist_editorial_hold_cannot_be_removed(self):
        data = self.shortlist()
        data["entries"][813]["editorial_hold"] = False
        self.save_shortlist(data)
        self.assertTrue(any("frozen shortlist blob SHA mismatch" in e for e in self.errors()))

    def test_wordnet_and_named_entity_non_inference_disclosure_is_required(self):
        data = self.packet()
        data["entries"][0]["wordnet_and_named_entity_risks"] = "No WordNet evidence was used."
        self.save_packet(data)
        self.assertTrue(any("WordNet/named-entity non-inference disclosure missing" in e for e in self.errors()))

    def test_wordnet_cannot_be_used_as_cefr_evidence(self):
        data = self.packet()
        data["entries"][1]["wordnet_and_named_entity_risks"] = "WordNet synset assigns C1."
        self.save_packet(data)
        self.assertTrue(any("WordNet/named-entity non-inference" in e for e in self.errors()))

    def test_non_publisher_url_is_rejected(self):
        data = self.packet()
        data["entries"][2]["source_evidence"][0]["url"] = "https://example.com/popularity"
        self.save_packet(data)
        self.assertTrue(any("source 0 URL/CEFR/scope/access provenance mismatch" in e for e in self.errors()))

if __name__ == "__main__":
    unittest.main()
