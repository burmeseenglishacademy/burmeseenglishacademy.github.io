import json, unittest
from pathlib import Path
R=Path(__file__).resolve().parents[1]
P=R/"draft/CEFR-1000-EVIDENCE-2026-12-04-C1-AFFABLE-CEFR-RISK.json"
class AffableRiskTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.p=json.loads(P.read_text(encoding="utf-8"))
 def test_task_binding(self): self.assertEqual(self.p["task_id"],"CEFR1000-C1-0999")
 def test_headword(self): self.assertEqual(self.p["headword"],"affable")
 def test_c1_is_provisional(self): self.assertIn("unsubstantiated",self.p["editorial_findings"]["cefr"].lower())
 def test_cambridge_has_no_cefr_label(self): self.assertTrue(any(x["cefr_label"]=="NOT_STATED" for x in self.p["evidence"]))
 def test_oxford_c2_is_topic_only(self): self.assertTrue(any(x["cefr_label"]=="C2_TOPIC_MARKER_NOT_WORD_LEVEL" for x in self.p["evidence"]))
 def test_myanmar_proposal(self): self.assertIn("ဖော်ရွေ",self.p["editorial_findings"]["burmese"])
 def test_original_example_grammar(self): self.assertIn("bare infinitive feel",self.p["editorial_findings"]["grammar"])
 def test_wordnet_not_claimed(self): self.assertIn("No historical WordNet",self.p["editorial_findings"]["wordnet"])
 def test_named_entities_not_claimed(self): self.assertIn("No exhaustive",self.p["editorial_findings"]["named_entities"])
 def test_not_independent(self): self.assertEqual(self.p["status"],"AUTHOR_SIDE_RESEARCH_ONLY_NOT_INDEPENDENT_REVIEW")
 def test_observation_date(self): self.assertEqual(self.p["observed_on"],"2026-12-04")
 def test_provenance_audit_accepts_packet_cefr_wording(self):
  import subprocess, sys
  result=subprocess.run([sys.executable,str(R/"scripts/qa/audit_cefr1000_c1_affable_cefr_risk.py")],capture_output=True,text=True)
  self.assertEqual(result.returncode,0,result.stdout+result.stderr)
if __name__=="__main__": unittest.main()
