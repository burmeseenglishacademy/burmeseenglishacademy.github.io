"""Adversarial tests for the C1 dignity and harassment author-side packet."""
from __future__ import annotations
import json, shutil, sys, tempfile, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from tools import audit_cefr1000_c1_dignity_harassment as audit
FILES=(audit.PACKET,audit.NOTE,audit.SHORTLIST,audit.TASKS)
class C1DignityHarassmentTests(unittest.TestCase):
 def setUp(self):
  self.temp=tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup); self.root=Path(self.temp.name)
  for rel in FILES:
   dst=self.root/rel; dst.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(ROOT/rel,dst)
 def packet(self): return json.loads((self.root/audit.PACKET).read_text(encoding="utf-8"))
 def save(self,data): (self.root/audit.PACKET).write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 def errors(self): return audit.audit(self.root)
 def test_baseline_author_side_packet_passes(self): self.assertEqual(self.errors(),[])
 def test_cambridge_c2_dignity_cannot_be_downgraded(self):
  d=self.packet(); d["entries"][0]["source_evidence"][0]["cefr_label"]="C1"; self.save(d)
  self.assertTrue(any("exact POS/CEFR/sense-scope mismatch" in e for e in self.errors()))
 def test_oxford_harassment_b2_cannot_be_relabelled_c1(self):
  d=self.packet(); r=next(x for x in d["entries"] if x["task_id"]=="CEFR1000-C1-0896")
  s=next(x for x in r["source_evidence"] if "oxfordlearnersdictionaries.com" in x["url"]); s["cefr_label"]="C1"; self.save(d)
  self.assertTrue(any("exact POS/CEFR/sense-scope mismatch" in e for e in self.errors()))
 def test_entry_label_cannot_be_claimed_sense_local(self):
  d=self.packet(); d["entries"][0]["source_evidence"][0]["cefr_scope"]="EXACT_SENSE_C2"; self.save(d)
  self.assertTrue(any("exact POS/CEFR/sense-scope mismatch" in e for e in self.errors()))
 def test_search_extract_cannot_claim_direct_open(self):
  d=self.packet(); d["entries"][1]["source_evidence"][0]["direct_page_opened"]=True; self.save(d)
  self.assertTrue(any("search extract must not claim direct-page inspection" in e for e in self.errors()))
 def test_wordnet_cannot_supply_cefr(self):
  d=self.packet(); d["entries"][1]["wordnet_and_named_entity_provenance"]["wordnet_derived_cefr"]=True; self.save(d)
  self.assertTrue(any("WordNet/named-entity risk boundary" in e for e in self.errors()))
 def test_approval_cannot_be_forged(self):
  d=self.packet(); d["approval"]=True; self.save(d)
  self.assertTrue(any("packet metadata/provenance mismatch: approval" in e for e in self.errors()))
 def test_task_json_linkage_cannot_be_implied(self):
  p=self.root/audit.TASKS; d=json.loads(p.read_text(encoding="utf-8"))
  r=next(x for x in d["tasks"] if x["task_id"]=="CEFR1000-C1-0889")
  r["source_evidence_urls"]=["https://dictionary.cambridge.org/us/dictionary/english/dignity"]
  p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
  self.assertTrue(any("review-task blob SHA mismatch" in e or "task JSON must remain explicitly unlinked" in e for e in self.errors()))
 def test_note_must_retain_source_urls(self):
  p=self.root/audit.NOTE; s=p.read_text(encoding="utf-8")
  p.write_text(s.replace("https://dictionary.cambridge.org/dictionary/english/harassment","https://example.invalid/harassment"),encoding="utf-8")
  self.assertTrue(any("source URL missing" in e for e in self.errors()))
 def test_task_identity_cannot_be_reassigned(self):
  d=self.packet(); d["entries"][0]["task_id"]="CEFR1000-C1-0999"; self.save(d)
  self.assertTrue(any("unexpected task ID" in e for e in self.errors()))
if __name__=="__main__": unittest.main(verbosity=2)
