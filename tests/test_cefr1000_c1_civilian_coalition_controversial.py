"""Adversarial tests for the three C1 exact-sense/CEFR research leads."""
from __future__ import annotations

import copy
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools import audit_cefr1000_c1_civilian_coalition_controversial as audit

FILES = (
    audit.PACKET, audit.NOTE, audit.SHORTLIST, audit.TASKS,
)


class C1CivilianCoalitionControversialTests(unittest.TestCase):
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

    def save(self, rel, data):
        (self.root / rel).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def packet(self):
        return self.load(audit.PACKET)

    def save_packet(self, data):
        self.save(audit.PACKET, data)

    def errors(self):
        return audit.audit(self.root)

    def row(self, task_id):
        return next(x for x in self.packet()["entries"] if x["task_id"] == task_id)

    def test_packet_passes_as_author_side_only(self):
        self.assertEqual(self.errors(), [])

    def test_packet_cannot_claim_independent_approval(self):
        data = self.packet()
        data["approval"] = True
        self.save_packet(data)
        self.assertTrue(any("packet provenance/status mismatch: approval" in x for x in self.errors()))

    def test_contoversial_b2_cannot_be_changed_to_c1(self):
        data = self.packet()
        row = next(x for x in data["entries"] if x["task_id"] == "CEFR1000-C1-0831")
        row["source_evidence"][0]["cefr_label"] = "C1"
        self.save_packet(data)
        self.assertTrue(any("exact POS/CEFR/sense-scope mismatch" in x for x in self.errors()))

    def test_civilian_adjective_c1_cannot_transfer_to_noun(self):
        data = self.packet()
        row = next(x for x in data["entries"] if x["task_id"] == "CEFR1000-C1-0829")
        adjective = next(x for x in row["source_evidence"] if x["exact_part_of_speech"] == "adjective")
        adjective["cefr_scope"] = "EXACT_NOUN_HEADWORD_LABEL"
        self.save_packet(data)
        self.assertTrue(any("exact POS/CEFR/sense-scope mismatch" in x for x in self.errors()))

    def test_civilian_example_pos_mismatch_must_remain_disclosed(self):
        data = self.packet()
        row = next(x for x in data["entries"] if x["task_id"] == "CEFR1000-C1-0829")
        row["english_example_triage"] = "The example is fine."
        self.save_packet(data)
        self.assertTrue(any("civilian noun/adjective example-POS mismatch" in x for x in self.errors()))

    def test_coalition_c1_tag_cannot_be_transferred_to_broader_sense(self):
        data = self.packet()
        row = next(x for x in data["entries"] if x["task_id"] == "CEFR1000-C1-0830")
        oxford = next(x for x in row["source_evidence"] if "oxfordlearnersdictionaries.com" in x["url"])
        oxford["cefr_scope"] = "ALL_SENSES_C1"
        self.save_packet(data)
        self.assertTrue(any("exact POS/CEFR/sense-scope mismatch" in x for x in self.errors()))

    def test_coalition_definition_example_mismatch_must_remain_disclosed(self):
        data = self.packet()
        row = next(x for x in data["entries"] if x["task_id"] == "CEFR1000-C1-0830")
        row["english_example_triage"] = "Both are broad and aligned."
        self.save_packet(data)
        self.assertTrue(any("coalition broad-definition/specific-example" in x for x in self.errors()))

    def test_search_extract_cannot_claim_direct_page_inspection(self):
        data = self.packet()
        data["entries"][0]["source_evidence"][0]["direct_page_opened"] = True
        self.save_packet(data)
        self.assertTrue(any("search extract cannot claim direct page inspection" in x for x in self.errors()))

    def test_missing_task_source_url_fails(self):
        data = self.load(audit.TASKS)
        row = next(x for x in data["tasks"] if x["task_id"] == "CEFR1000-C1-0830")
        row["source_evidence_urls"].pop()
        self.save(audit.TASKS, data)
        self.assertTrue(any("task source URL list differs" in x for x in self.errors()))

    def test_task_approval_cannot_be_forged(self):
        data = self.load(audit.TASKS)
        row = next(x for x in data["tasks"] if x["task_id"] == "CEFR1000-C1-0829")
        row["approval"] = True
        self.save(audit.TASKS, data)
        self.assertTrue(any("review-task blob SHA mismatch" in x for x in self.errors()))

    def test_wordnet_cannot_supply_cefr(self):
        data = self.packet()
        data["entries"][0]["wordnet_and_named_entity_provenance"]["wordnet_derived_cefr"] = True
        self.save_packet(data)
        self.assertTrue(any("WordNet must not supply CEFR" in x for x in self.errors()))

    def test_source_observation_date_cannot_be_fabricated(self):
        data = self.packet()
        data["entries"][0]["source_evidence"][0]["observed_on"] = "2026-11-30"
        self.save_packet(data)
        self.assertTrue(any("source date/retrieval provenance mismatch" in x for x in self.errors()))

    def test_note_must_retain_each_source_url(self):
        path = self.root / audit.NOTE
        text = path.read_text(encoding="utf-8")
        path.write_text(text.replace("https://dictionary.cambridge.org/dictionary/learner-english/coalition", "https://example.invalid/coalition"), encoding="utf-8")
        self.assertTrue(any("source URL missing from human-readable note" in x for x in self.errors()))

    def test_task_blob_drift_fails_closed(self):
        path = self.root / audit.TASKS
        path.write_text(path.read_text(encoding="utf-8") + " ", encoding="utf-8")
        self.assertTrue(any("review-task blob SHA mismatch" in x for x in self.errors()))

    def test_methodology_direct_open_claim_is_rejected(self):
        data = self.packet()
        data["methodology_sources"][0]["direct_page_opened"] = True
        self.save_packet(data)
        self.assertTrue(any("direct_page_opened=false" in x for x in self.errors()))

    def test_methodology_must_not_call_wordlist_a_word_level_label(self):
        data = self.packet()
        data["methodology_sources"][0]["note"] = "Oxford lists are aligned to CEFR."
        self.save_packet(data)
        self.assertTrue(any("word-level CEFR labels" in x for x in self.errors()))


if __name__ == "__main__":
    unittest.main(verbosity=2)
