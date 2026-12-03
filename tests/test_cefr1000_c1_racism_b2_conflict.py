import json, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
PACKET=ROOT/"draft/CEFR-1000-EVIDENCE-2026-12-04-C1-RACISM-B2-LEVEL-CONFLICT.json"
class RacismEvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.p=json.loads(PACKET.read_text(encoding="utf-8"))
    def test_task_binding(self): self.assertEqual(self.p["task_id"],"CEFR1000-C1-0803")
    def test_word_and_pos(self): self.assertEqual((self.p["headword"],self.p["part_of_speech"]),("racism","noun [uncountable]"))
    def test_shortlist_is_c1(self): self.assertEqual(self.p["shortlist_snapshot"]["level"],"C1")
    def test_hold_remains(self): self.assertTrue(self.p["shortlist_snapshot"]["editorial_hold"])
    def test_not_approved(self): self.assertFalse(self.p["shortlist_snapshot"]["release_approved"])
    def test_b2_conflict_is_explicit(self): self.assertIn("B2",self.p["editorial_findings"]["cefr"])
    def test_cambridge_learner_b2(self): self.assertTrue(any("Cambridge Learner" in x["publisher"] and x["cefr_label"]=="B2" for x in self.p["evidence"]))
    def test_cambridge_dictionary_b2(self): self.assertTrue(any(x["publisher"]=="Cambridge Dictionary" and x["cefr_label"]=="B2" for x in self.p["evidence"]))
    def test_oxford_5000_b2(self): self.assertTrue(any("Oxford 5000" in x["publisher"] and x["cefr_label"]=="B2" for x in self.p["evidence"]))
    def test_observation_date(self): self.assertEqual(self.p["observed_on"],"2026-12-04")
    def test_belief_component_gap_documented(self): self.assertIn("omits the belief",self.p["editorial_findings"]["english"])
    def test_myanmar_gloss_limitation(self): self.assertIn("ideology",self.p["editorial_findings"]["burmese"])
    def test_example_grammar(self): self.assertIn("present simple",self.p["editorial_findings"]["grammar"])
    def test_no_wordnet_claim(self): self.assertIn("No historical WordNet",self.p["editorial_findings"]["wordnet"])
    def test_no_named_entity_claim(self): self.assertIn("No exhaustive",self.p["editorial_findings"]["named_entities"])
    def test_not_independent(self): self.assertEqual(self.p["status"],"AUTHOR_SIDE_RESEARCH_ONLY_NOT_INDEPENDENT_REVIEW")
    def test_urls_present(self): self.assertGreaterEqual(len(self.p["evidence"]),4)
if __name__=="__main__": unittest.main()
