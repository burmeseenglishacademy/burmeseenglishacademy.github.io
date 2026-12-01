"""Adversarial tests for C1 spy/sacred/legendary exact-sense research."""
from pathlib import Path
import hashlib
import json
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from audit_cefr1000_c1_spy_sacred_legendary import audit, git_blob_sha

PACKET = "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-SPY-SACRED-LEGENDARY-POS-SENSE-TRIAGE.json"
NOTE = "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-SPY-SACRED-LEGENDARY-POS-SENSE-TRIAGE.md"
SHORTLIST = "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS = "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
FILES = (PACKET, NOTE, SHORTLIST, TASKS)


class C1SpySacredLegendaryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for rel in FILES:
            target = self.root / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / rel, target)

    def packet(self):
        return json.loads((self.root / PACKET).read_text(encoding="utf-8"))

    def save_packet(self, data):
        (self.root / PACKET).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def shortlist(self):
        return json.loads((self.root / SHORTLIST).read_text(encoding="utf-8"))

    def save_shortlist(self, data):
        (self.root / SHORTLIST).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def tasks(self):
        return json.loads((self.root / TASKS).read_text(encoding="utf-8"))

    def save_tasks(self, data):
        (self.root / TASKS).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def errors(self):
        return audit(self.root)

    def test_packet_passes_as_author_side_only(self):
        self.assertEqual(self.errors(), [])

    def test_git_blob_sha_uses_nul_terminated_header(self):
        path = self.root / "blob.bin"
        path.write_bytes(b"abc")
        self.assertEqual(git_blob_sha(path), hashlib.sha1(b"blob 3" + bytes([0]) + b"abc").hexdigest())

    def test_packet_cannot_claim_approval(self):
        data = self.packet()
        data["approval"] = True
        self.save_packet(data)
        self.assertTrue(any("top-level provenance/status mismatch" in e for e in self.errors()))

    def test_packet_cannot_claim_independent_review(self):
        data = self.packet()
        data["independent_review"] = True
        self.save_packet(data)
        self.assertTrue(any("top-level provenance/status mismatch" in e for e in self.errors()))

    def test_shortlist_blob_pin_is_immutable(self):
        data = self.packet()
        data["shortlist_blob_sha"] = "f" * 40
        self.save_packet(data)
        self.assertTrue(any("top-level provenance/status mismatch" in e for e in self.errors()))

    def test_task_blob_pin_is_immutable(self):
        data = self.packet()
        data["review_tasks_blob_sha"] = "f" * 40
        self.save_packet(data)
        self.assertTrue(any("top-level provenance/status mismatch" in e for e in self.errors()))

    def test_wrong_task_id_fails(self):
        data = self.packet()
        data["entries"][0]["task_id"] = "CEFR1000-C1-9999"
        self.save_packet(data)
        self.assertTrue(self.errors())

    def test_headword_mismatch_fails(self):
        data = self.packet()
        data["entries"][0]["headword"] = "spies"
        self.save_packet(data)
        self.assertTrue(any("frozen headword/level/POS mismatch" in e for e in self.errors()))

    def test_level_mismatch_fails(self):
        data = self.packet()
        data["entries"][0]["level"] = "B1"
        self.save_packet(data)
        self.assertTrue(any("frozen headword/level/POS mismatch" in e for e in self.errors()))

    def test_part_of_speech_mismatch_fails(self):
        data = self.packet()
        data["entries"][0]["part_of_speech"] = "verb"
        self.save_packet(data)
        self.assertTrue(any("frozen headword/level/POS mismatch" in e for e in self.errors()))

    def test_cambridge_spy_noun_b1_cannot_be_upgraded_in_packet(self):
        data = self.packet()
        data["entries"][0]["source_evidence"][0]["cefr_label"] = "C1"
        self.save_packet(data)
        self.assertTrue(any("source sense/CEFR/access provenance mismatch" in e for e in self.errors()))

    def test_oxford_spy_noun_c1_cannot_be_downgraded_in_packet(self):
        data = self.packet()
        data["entries"][0]["source_evidence"][2]["cefr_label"] = "B1"
        self.save_packet(data)
        self.assertTrue(any("source sense/CEFR/access provenance mismatch" in e for e in self.errors()))

    def test_verb_cefr_cannot_be_relabelled_as_noun(self):
        data = self.packet()
        data["entries"][0]["source_evidence"][4]["exact_part_of_speech"] = "noun"
        self.save_packet(data)
        self.assertTrue(any("source sense/CEFR/access provenance mismatch" in e for e in self.errors()))

    def test_sacred_c2_figurative_sense_cannot_be_changed_to_c1(self):
        data = self.packet()
        row = next(x for x in data["entries"] if x["headword"] == "sacred")
        row["source_evidence"][2]["cefr_label"] = "C1"
        self.save_packet(data)
        self.assertTrue(any("source sense/CEFR/access provenance mismatch" in e for e in self.errors()))

    def test_legendary_story_sense_must_remain_distinct(self):
        data = self.packet()
        row = next(x for x in data["entries"] if x["headword"] == "legendary")
        row["source_evidence"][1]["cefr_scope"] = "EXACT_ADJECTIVE_FAMOUS_AND_ADMIRED_SENSE"
        self.save_packet(data)
        self.assertTrue(any("source sense/CEFR/access provenance mismatch" in e for e in self.errors()))

    def test_direct_open_cannot_be_fabricated(self):
        data = self.packet()
        data["entries"][0]["source_evidence"][0]["direct_page_opened"] = True
        self.save_packet(data)
        self.assertTrue(any("source sense/CEFR/access provenance mismatch" in e for e in self.errors()))

    def test_source_url_tampering_fails(self):
        data = self.packet()
        data["entries"][1]["source_evidence"][0]["url"] = "https://example.com/sacred"
        self.save_packet(data)
        self.assertTrue(any("source sense/CEFR/access provenance mismatch" in e for e in self.errors()))

    def test_task_source_urls_must_match_packet(self):
        data = self.tasks()
        row = next(x for x in data["tasks"] if x["headword"] == "spy" and x["level"] == "C1")
        row["source_evidence_urls"].append("https://example.com/fake")
        self.save_tasks(data)
        self.assertTrue(any("task source URL/date fields mismatch" in e for e in self.errors()))

    def test_task_observation_date_must_be_exact(self):
        data = self.tasks()
        row = next(x for x in data["tasks"] if x["headword"] == "legendary" and x["level"] == "C1")
        row["source_observed_on"] = "2026-11-30"
        self.save_tasks(data)
        self.assertTrue(any("task source URL/date fields mismatch" in e for e in self.errors()))

    def test_task_context_sources_cannot_claim_independent_review(self):
        data = self.packet()
        data["task_source_references"][0]["independent_review"] = True
        self.save_packet(data)
        self.assertTrue(any("task source URL/date fields mismatch" in e for e in self.errors()))

    def test_review_status_cannot_be_advanced(self):
        data = self.tasks()
        row = next(x for x in data["tasks"] if x["headword"] == "sacred" and x["level"] == "C1")
        row["review_status"] = "APPROVED"
        self.save_tasks(data)
        self.assertTrue(any("review status must remain pending" in e for e in self.errors()))

    def test_reviewer_identity_cannot_be_fabricated(self):
        data = self.tasks()
        row = next(x for x in data["tasks"] if x["headword"] == "spy" and x["level"] == "C1")
        row["reviewer_identity"] = "assistant-self-review"
        self.save_tasks(data)
        self.assertTrue(any("reviewer identity/signature/approval must remain unset/false" in e for e in self.errors()))

    def test_review_approval_cannot_be_forged(self):
        data = self.tasks()
        row = next(x for x in data["tasks"] if x["headword"] == "spy" and x["level"] == "C1")
        row["approval"] = True
        self.save_tasks(data)
        self.assertTrue(any("reviewer identity/signature/approval must remain unset/false" in e for e in self.errors()))

    def test_shortlist_hold_cannot_be_removed(self):
        data = self.shortlist()
        row = next(x for x in data["entries"] if x["word"] == "spy")
        row["editorial_hold"] = False
        self.save_shortlist(data)
        self.assertTrue(any("frozen shortlist blob SHA mismatch" in e for e in self.errors()))

    def test_wordnet_cannot_supply_cefr(self):
        data = self.packet()
        data["entries"][0]["wordnet_and_named_entity_provenance"]["wordnet_derived_cefr"] = True
        self.save_packet(data)
        self.assertTrue(any("WordNet provenance" in e for e in self.errors()))

    def test_historical_wordnet_audit_cannot_be_claimed(self):
        data = self.packet()
        data["entries"][0]["wordnet_and_named_entity_provenance"]["historical_wordnet_audit"] = "PASSED"
        self.save_packet(data)
        self.assertTrue(any("WordNet provenance" in e for e in self.errors()))

    def test_publisher_record_count_is_exact(self):
        data = self.packet()
        data["summary"]["publisher_source_records"] = 12
        self.save_packet(data)
        self.assertTrue(any("packet top-level provenance/status mismatch" in e for e in self.errors()))

    def test_source_page_line_range_is_pinned(self):
        data = self.packet()
        data["entries"][0]["source_evidence"][3]["source_page_lines"]["start"] = 3901
        self.save_packet(data)
        self.assertTrue(any("source sense/CEFR/access provenance mismatch" in e for e in self.errors()))

    def test_packet_must_not_change_frozen_snapshot(self):
        data = self.packet()
        data["entries"][2]["shortlist_snapshot"]["burmese_meaning"] = "ဒဏ္ဍာရီထဲက"
        self.save_packet(data)
        self.assertTrue(any("packet snapshot differs from frozen shortlist" in e for e in self.errors()))

    def test_note_must_disclose_non_independent_scope(self):
        (self.root / NOTE).write_text("# C1 packet\nApproved and independently verified.", encoding="utf-8")
        self.assertTrue(any("research note must disclose non-independent scope" in e for e in self.errors()))


if __name__ == "__main__":
    unittest.main()
