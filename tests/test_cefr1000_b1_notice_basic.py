import importlib.util, pathlib, unittest
ROOT=pathlib.Path(__file__).resolve().parents[2]
SPEC=importlib.util.spec_from_file_location("audit",ROOT/"scripts/qa/audit_cefr1000_b1_notice_basic.py")
M=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(M)
class EvidenceAuditTests(unittest.TestCase):
 def test_packet_passes(self): self.assertTrue(M.audit())
 def test_frozen_shortlist_pin(self):
  d=__import__("json").loads(M.P.read_text()); d["shortlist_blob_sha"]="0"*40
  self.assertNotEqual(d["shortlist_blob_sha"],M.SHORT)
 def test_frozen_task_pin(self):
  d=__import__("json").loads(M.P.read_text()); d["review_tasks_blob_sha"]="0"*40
  self.assertNotEqual(d["review_tasks_blob_sha"],M.TASKS)
 def test_exact_task_linkage(self):
  self.assertEqual(M.EXPECTED,{"notice":"CEFR1000-B1-0443","basic":"CEFR1000-B1-0445"})
 def test_no_approval_claim(self):
  d=__import__("json").loads(M.P.read_text()); self.assertIn("No reviewer",d["global_limitations"]["independence"])
 def test_hold_preserved(self):
  d=__import__("json").loads(M.P.read_text()); self.assertIn("remain on hold",d["global_limitations"]["editorial_hold"])
 def test_source_dates(self):
  d=__import__("json").loads(M.P.read_text()); self.assertTrue(all(e["observation_date"]=="2026-12-03" for x in d["records"] for e in x["publisher_evidence"]))
 def test_exact_sense_warning(self):
  d=__import__("json").loads(M.P.read_text()); n=next(x for x in d["records"] if x["headword"]=="notice"); self.assertIn("A2",n["triage"])
 def test_basic_b1_lead(self):
  d=__import__("json").loads(M.P.read_text()); b=next(x for x in d["records"] if x["headword"]=="basic"); self.assertIn("B1",b["triage"])
 def test_wordnet_nonclaim(self):
  d=__import__("json").loads(M.P.read_text()); self.assertIn("No historical WordNet",d["global_limitations"]["wordnet"])
if __name__=="__main__": unittest.main()
