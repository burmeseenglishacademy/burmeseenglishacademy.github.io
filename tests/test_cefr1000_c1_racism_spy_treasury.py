"""Adversarial tests for the C1 racism/abortion/spy/noble/treasury packet."""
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
from tools import audit_cefr1000_c1_racism_spy_treasury as audit

FILES = (audit.PACKET, audit.NOTE, audit.SHORTLIST, audit.TASKS)


class C1RacismSpyTreasuryTests(unittest.TestCase):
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
        (self.root / rel).write_text(
            json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )

    def packet(self):
        return self.load(audit.PACKET)

    def save_packet(self, value):
        self.save(audit.PACKET, value)

    def errors(self):
        return audit.audit(self.root)

    def row(self, task_id):
        return next(x for x in self.packet()["entries"] if x["task_id"] == task_id)

    def test_packet_passes_author_side_audit(self):
        self.assertEqual(self.errors(), [])

    def test_independent_approval_cannot_be_forged(self):
        value = self.packet()
        value["approval"] = True
        self.save_packet(value)
        self.assertTrue(any("packet metadata mismatch: approval" in x for x in self.errors()))

    def test_racism_b2_cannot_be_relabelled_c1(self):
        value = self.packet()
        row = next(x for x in value["entries"] if x["task_id"] == "CEFR1000-C1-0803")
        row["source_evidence"][0]["cefr_label"] = "C1"
        self.save_packet(value)
        self.assertTrue(any("source POS/CEFR/scope/ref mismatch" in x for x in self.errors()))

    def test_spy_b1_cannot_be_overridden_by_topic_tag(self):
        value = self.packet()
        row = next(x for x in value["entries"] if x["task_id"] == "CEFR1000-C1-0818")
        oxford = next(x for x in row["source_evidence"] if "oxfordlearnersdictionaries.com" in x["url"])
        oxford["cefr_label"] = "C1"
        self.save_packet(value)
        self.assertTrue(any("source POS/CEFR/scope/ref mismatch" in x for x in self.errors()))

    def test_treasury_c2_topic_tag_is_not_a_word_level_label(self):
        value = self.packet()
        row = next(x for x in value["entries"] if x["task_id"] == "CEFR1000-C1-0822")
        oxford = next(x for x in row["source_evidence"] if "oxfordlearnersdictionaries.com" in x["url"])
        oxford["cefr_scope"] = "EXACT_NOUN_HEADWORD_LABEL"
        self.save_packet(value)
        self.assertTrue(any("source POS/CEFR/scope/ref mismatch" in x for x in self.errors()))

    def test_treasury_institution_form_must_not_be_silently_normalized(self):
        value = self.packet()
        row = next(x for x in value["entries"] if x["task_id"] == "CEFR1000-C1-0822")
        cambridge = next(x for x in row["source_evidence"] if x["url"].endswith("/dictionary/english/treasury"))
        cambridge["surface_form"] = "treasury"
        self.save_packet(value)
        self.assertTrue(any("Cambridge Treasury article/capitalization relation mismatch" in x for x in self.errors()))

    def test_noble_exact_moral_sense_label_is_retained(self):
        value = self.packet()
        row = next(x for x in value["entries"] if x["task_id"] == "CEFR1000-C1-0819")
        row["source_evidence"][0]["cefr_label"] = "B2"
        self.save_packet(value)
        self.assertTrue(any("source POS/CEFR/scope/ref mismatch" in x for x in self.errors()))

    def test_abortion_c1_exact_noun_sense_is_retained(self):
        value = self.packet()
        row = next(x for x in value["entries"] if x["task_id"] == "CEFR1000-C1-0805")
        row["source_evidence"][0]["cefr_scope"] = "TOPIC_TAG_NOT_EXACT"
        self.save_packet(value)
        self.assertTrue(any("source POS/CEFR/scope/ref mismatch" in x for x in self.errors()))

    def test_direct_page_inspection_cannot_be_claimed(self):
        value = self.packet()
        value["entries"][0]["source_evidence"][0]["direct_page_opened"] = True
        self.save_packet(value)
        self.assertTrue(any("direct-open HTTP 403" in x for x in self.errors()))

    def test_wordnet_cannot_supply_cefr(self):
        value = self.packet()
        value["entries"][0]["wordnet_and_named_entity_provenance"]["wordnet_derived_cefr"] = True
        self.save_packet(value)
        self.assertTrue(any("WordNet must not supply CEFR" in x for x in self.errors()))

    def test_review_task_identity_cannot_be_forged(self):
        value = self.packet()
        value["entries"][0]["reviewer_task"] = "Approved by reviewer"
        value["entries"][0]["independent_approval"] = True
        self.save_packet(value)
        self.assertTrue(any("hold/independent approval boundary changed" in x for x in self.errors()))

    def test_append_only_task_metadata_does_not_break_frozen_packet(self):
        tasks = self.load(audit.TASKS)
        tasks["tasks"][0]["author_side_research_note"] = "Later author-side note; not a review."
        self.save(audit.TASKS, tasks)
        self.assertEqual(self.errors(), [])

    def test_historical_task_snapshot_pin_cannot_be_forged(self):
        packet = self.packet()
        packet["review_tasks_blob_sha"] = "0" * 40
        self.save_packet(packet)
        self.assertTrue(any("packet metadata mismatch: review_tasks_blob_sha" in x for x in self.errors()))

    def test_missing_source_url_from_note_fails(self):
        path = self.root / audit.NOTE
        content = path.read_text(encoding="utf-8")
        content = content.replace(
            "https://dictionary.cambridge.org/dictionary/learner-english/racism",
            "https://example.invalid/racism",
        )
        path.write_text(content, encoding="utf-8")
        self.assertTrue(any("source URL missing from Markdown note" in x for x in self.errors()))


if __name__ == "__main__":
    unittest.main(verbosity=2)
