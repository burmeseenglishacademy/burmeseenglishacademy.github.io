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
 def test_publisher_urls_present(self): self.assertTrue(all(r["oxford"]["url"].startswith("https://") and r["cambridge"]["url"].startswith("https://") for r in self.p["records"]))
 def test_observation_date(self): self.assertEqual(self.p["observed_on"],"2026-12-03")
 def test_author_side_only(self): self.assertIn("author-side",self.p["scope_note"].casefold())
 def test_enough_conflict_preserved(self): self.assertIn("conflict",next(r for r in self.p["records"] if r["word"]=="enough")["finding"])
 def test_quite_sense_split_preserved(self): self.assertIn("B1",next(r for r in self.p["records"] if r["word"]=="quite")["finding"])
 def test_almost_oxford_level(self): self.assertEqual(next(r for r in self.p["records"] if r["word"]=="almost")["oxford"]["level"],"A2")
 def test_rather_oxford_level(self): self.assertEqual(next(r for r in self.p["records"] if r["word"]=="rather")["oxford"]["level"],"A2")
if __name__=="__main__": unittest.main()
