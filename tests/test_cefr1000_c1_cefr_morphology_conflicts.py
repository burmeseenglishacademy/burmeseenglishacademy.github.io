"""Adversarial tests for C1 exact-sense CEFR/morphology research packet."""
from pathlib import Path
import hashlib
import json
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from audit_cefr1000_c1_cefr_morphology_conflicts import audit, git_blob_sha

PACKET = "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-CEFR-MORPHOLOGY-CONFLICTS.json"
NOTE = "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-CEFR-MORPHOLOGY-CONFLICTS.md"
SHORTLIST = "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS = "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
FILES = (PACKET, NOTE, SHORTLIST, TASKS)


class C1MorphologyConflictTests(unittest.TestCase):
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

    def test_git_blob_sha_uses_nul_terminated_header(self):
        path = self.root / "blob.bin"
        path.write_bytes(b"abc")
        self.assertEqual(git_blob_sha(path), hashlib.sha1(b"blob 3" + bytes([0]) + b"abc").hexdigest())

    def test_packet_passes_as_author_side_only(self):
        self.assertEqual(audit(self.root), [])

    def test_packet_cannot_claim_approval(self):
        data = self.packet()
        data["approval"] = True
        self.save_packet(data)
        self.assertTrue(any("cannot claim independent review or approval" in e for e in audit(self.root)))

    def test_packet_cannot_claim_independent_review(self):
        data = self.packet()
        data["independent_review"] = True
        self.save_packet(data)
        self.assertTrue(any("cannot claim independent review or approval" in e for e in audit(self.root)))

    def test_cefr_label_tampering_fails(self):
        data = self.packet()
        data["entries"][0]["source_evidence"][0]["cefr_label"] = "B2"
        self.save_packet(data)
        self.assertTrue(any("source sense/CEFR/access provenance mismatch" in e for e in audit(self.root)))

    def test_c2_challenge_cannot_be_changed_to_c1(self):
        data = self.packet()
        row = next(x for x in data["entries"] if x["headword"] == "ameliorate")
        row["source_evidence"][1]["cefr_label"] = "C1"
        self.save_packet(data)
        self.assertTrue(any("source sense/CEFR/access provenance mismatch" in e for e in audit(self.root)))

    def test_derived_noun_c1_cannot_be_transferred_to_adjective(self):
        data = self.packet()
        row = next(x for x in data["entries"] if x["headword"] == "stringent")
        source = next(x for x in row["source_evidence"] if x["exact_headword"] == "stringency")
        source["exact_headword"] = "stringent"
        source["exact_part_of_speech"] = "adjective"
        source["cefr_scope"] = "EXACT_HEADWORD_POS_ENTRY_LABEL"
        self.save_packet(data)
        self.assertTrue(any("source sense/CEFR/access provenance mismatch" in e for e in audit(self.root)))

    def test_derived_adverb_c1_cannot_be_transferred_to_adjective(self):
        data = self.packet()
        row = next(x for x in data["entries"] if x["headword"] == "ubiquitous")
        source = next(x for x in row["source_evidence"] if x["exact_headword"] == "ubiquitously")
        source["transferable_to_target"] = True
        self.save_packet(data)
        self.assertTrue(any("derived-form CEFR must explicitly be non-transferable" in e for e in audit(self.root)))

    def test_derived_form_pos_cannot_be_relabelled(self):
        data = self.packet()
        row = next(x for x in data["entries"] if x["headword"] == "ubiquitous")
        source = next(x for x in row["source_evidence"] if x["exact_headword"] == "ubiquitously")
        source["exact_part_of_speech"] = "adjective"
        self.save_packet(data)
        self.assertTrue(any("source sense/CEFR/access provenance mismatch" in e for e in audit(self.root)))

    def test_direct_access_cannot_be_fabricated(self):
        data = self.packet()
        data["entries"][0]["source_evidence"][0]["direct_page_opened"] = True
        self.save_packet(data)
        self.assertTrue(any("source sense/CEFR/access provenance mismatch" in e for e in audit(self.root)))

    def test_wordnet_cannot_supply_cefr(self):
        data = self.packet()
        data["entries"][0]["wordnet_and_named_entity_provenance"]["wordnet_derived_cefr"] = True
        self.save_packet(data)
        self.assertTrue(any("WordNet must not supply CEFR" in e for e in audit(self.root)))

    def test_shortlist_blob_drift_fails(self):
        path = self.root / SHORTLIST
        path.write_text(path.read_text(encoding="utf-8") + " ", encoding="utf-8")
        self.assertTrue(any("shortlist_blob_sha" in e for e in audit(self.root)))

    def test_task_blob_drift_fails(self):
        path = self.root / TASKS
        path.write_text(path.read_text(encoding="utf-8") + " ", encoding="utf-8")
        self.assertTrue(any("review_tasks_blob_sha" in e for e in audit(self.root)))

    def test_task_approval_cannot_be_forged(self):
        data = self.tasks()
        row = next(x for x in data["tasks"] if x["task_id"] == "CEFR1000-C1-0977")
        row["approval"] = True
        self.save_tasks(data)
        self.assertTrue(any("review task is no longer pending" in e for e in audit(self.root)) or any("review_tasks_blob_sha" in e for e in audit(self.root)))

    def test_reviewer_identity_must_remain_unset(self):
        data = self.tasks()
        row = next(x for x in data["tasks"] if x["task_id"] == "CEFR1000-C1-0969")
        row["reviewer_identity"] = "invented reviewer"
        self.save_tasks(data)
        errors = audit(self.root)
        self.assertTrue(any("reviewer assignment, identity or signature must remain unset" in e for e in errors) or any("review_tasks_blob_sha" in e for e in errors))

    def test_editorial_hold_cannot_be_cleared(self):
        data = self.shortlist()
        row = next(x for x in data["entries"] if x["word"] == "stringent")
        row["editorial_hold"] = False
        self.save_shortlist(data)
        self.assertTrue(any("shortlist_blob_sha" in e for e in audit(self.root)))

    def test_review_dimension_cannot_be_marked_reviewed(self):
        data = self.tasks()
        row = next(x for x in data["tasks"] if x["task_id"] == "CEFR1000-C1-0977")
        row["english_definition_review"] = "APPROVED"
        self.save_tasks(data)
        errors = audit(self.root)
        self.assertTrue(any("review dimension is no longer pending" in e for e in errors) or any("review_tasks_blob_sha" in e for e in errors))

    def test_task_source_urls_and_date_are_pinned(self):
        data = self.tasks()
        row = next(x for x in data["tasks"] if x["task_id"] == "CEFR1000-C1-0962")
        row["source_observed_on"] = "2026-12-02"
        self.save_tasks(data)
        errors = audit(self.root)
        self.assertTrue(any("dated author-side task source leads mismatch" in e for e in errors) or any("review_tasks_blob_sha" in e for e in errors))

    def test_note_must_disclose_author_side_status(self):
        path = self.root / NOTE
        path.write_text(path.read_text(encoding="utf-8").replace("not independent signoff", "approved"), encoding="utf-8")
        self.assertTrue(any("not independent signoff" in e for e in audit(self.root)))

    def test_source_line_range_cannot_be_changed(self):
        data = self.packet()
        row = next(x for x in data["entries"] if x["headword"] == "ameliorate")
        row["source_evidence"][1]["line_range_start"] = 199
        self.save_packet(data)
        self.assertTrue(any("source sense/CEFR/access provenance mismatch" in e for e in audit(self.root)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
