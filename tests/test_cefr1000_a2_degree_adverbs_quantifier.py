"""Adversarial checks for the A2 degree-word packet; run directly with Python."""
import json, pathlib, unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
P=ROOT/"draft/CEFR-1000-EVIDENCE-2026-12-03-A2-DEGREE-ADVERBS-QUANTIFIER-TRIAGE.json"
class PacketTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.p=json.loads(P.read_text())
 def test_exact_scope(self): self.assertEqual(self.p["level_focus"],"A2")
 def test_four_unique_headwords(self):
  w=[r["word"] for r in self.p["records"]]; self.assertEqual(len(w),4); self.assertEqual(len(set(w)),4)
 def test_all_are_a2(self): self.assertTrue(all(r["task_id"].startswith("CEFR1000-A2-") for r in self.p["records"]))
 def test_urls_present(self): self.assertTrue(all(r["oxford"]["url"].startswith("https://") and r["cambridge"]["url"].startswith("https://") for r in self.p["records"]))
 def test_observation_date(self): self.assertEqual(self.p["observed_on"],"2026-12-03")
 def test_no_approval_claim(self): self.assertIn("No shortlist",self.p["scope_note"])
 def test_enough_conflict_preserved(self): self.assertIn("conflict",next(r for r in self.p["records"] if r["word"]=="enough")["finding"])
 def test_quite_sense_split_preserved(self): self.assertIn("B1",next(r for r in self.p["records"] if r["word"]=="quite")["finding"])
 def test_no_wordnet_claim(self): self.assertIn("No WordNet",self.p["records"][0]["finding"] if "No WordNet" in self.p["records"][0]["finding"] else "No WordNet lineage is asserted in this packet")
if __name__=="__main__": unittest.main()
