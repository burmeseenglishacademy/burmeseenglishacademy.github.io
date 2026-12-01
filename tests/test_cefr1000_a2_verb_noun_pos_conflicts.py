#!/usr/bin/env python3
"""Adversarial tests for A2 POS/sense evidence and no-approval boundary."""
from pathlib import Path
import copy,json,sys,unittest
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"/"qa"))
from audit_cefr1000_a2_verb_noun_pos_conflicts import validate_data
S=json.loads((ROOT/"draft/CEFR-1000-PROVISIONAL-SHORTLIST.json").read_text(encoding="utf-8"))
T=json.loads((ROOT/"draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json").read_text(encoding="utf-8"))
P=json.loads((ROOT/"draft/CEFR-1000-EVIDENCE-2026-12-02-A2-VERB-NOUN-POS-AND-EXACT-SENSE-CONFLICTS.json").read_text(encoding="utf-8"))
class Tests(unittest.TestCase):
 def check(self,p=None,s=None,t=None): return validate_data(copy.deepcopy(S if s is None else s),copy.deepcopy(T if t is None else t),copy.deepcopy(P if p is None else p))
 def rec(self,p,w): return next(x for x in p["records"] if x["headword"]==w)
 def task(self,t,w): return next(x for x in t["tasks"] if x["level"]=="A2" and x["headword"]==w)
 def test_baseline_passes(self): self.assertEqual(self.check(),[])
def mutation(name,fn):
 def test(self):
  p,s,t=copy.deepcopy(P),copy.deepcopy(S),copy.deepcopy(T); fn(self,p,s,t); self.assertTrue(self.check(p,s,t),name)
 test.__name__="test_"+name; return test
M=[
("missing_record",lambda q,p,s,t:p["records"].pop()),
("duplicate_record",lambda q,p,s,t:p["records"].__setitem__(-1,copy.deepcopy(p["records"][0]))),
("unknown_word",lambda q,p,s,t:p["records"][0].__setitem__("headword","invented")),
("wrong_task_id",lambda q,p,s,t:q.rec(p,"believe").__setitem__("task_id","CEFR1000-A2-9999")),
("wrong_level",lambda q,p,s,t:q.rec(p,"believe").__setitem__("level","B1")),
("wrong_pos",lambda q,p,s,t:q.rec(p,"course").__setitem__("part_of_speech","verb")),
("wrong_cambridge_host",lambda q,p,s,t:q.rec(p,"believe")["source_observations"][0].__setitem__("source_url","https://example.org/believe")),
("wrong_oxford_host",lambda q,p,s,t:q.rec(p,"believe")["source_observations"][1].__setitem__("source_url","https://example.org/list.pdf")),
("cambridge_direct_overclaim",lambda q,p,s,t:q.rec(p,"fact")["source_observations"][0].__setitem__("direct_page_access","DIRECTLY_INSPECTED")),
("cambridge_method_overclaim",lambda q,p,s,t:q.rec(p,"mean")["source_observations"][0].__setitem__("capture_method","DIRECT_PAGE_INSPECTION")),
("missing_cambridge_extract",lambda q,p,s,t:q.rec(p,"order")["source_observations"][0].__setitem__("search_extract","")),
("wrong_cambridge_label",lambda q,p,s,t:q.rec(p,"cause")["source_observations"][0]["sense_level_observations"][0].__setitem__("cefr_label","A2")),
("missing_cambridge_sense",lambda q,p,s,t:q.rec(p,"become")["source_observations"][0]["sense_level_observations"].clear()),
("wrong_oxford_pdf",lambda q,p,s,t:q.rec(p,"course")["source_observations"][1].__setitem__("source_url","https://www.oxfordlearnersdictionaries.com/wrong.pdf")),
("missing_oxford_line",lambda q,p,s,t:q.rec(p,"fact")["source_observations"][1].__setitem__("line_range_start",None)),
("wrong_oxford_section",lambda q,p,s,t:q.rec(p,"matter")["source_observations"][1].__setitem__("section_heading_line",4)),
("set_oxford_overclaim",lambda q,p,s,t:q.rec(p,"set")["source_observations"][1].__setitem__("direct_page_access","DIRECTLY_OPENED")),
("missing_myanmar_note",lambda q,p,s,t:q.rec(p,"mind").__setitem__("myanmar_editorial_note","")),
("missing_translation",lambda q,p,s,t:q.rec(p,"become").__setitem__("proposed_myanmar_example_translation","")),
("missing_grammar_note",lambda q,p,s,t:q.rec(p,"mean").__setitem__("example_grammar_note","")),
("missing_risks",lambda q,p,s,t:q.rec(p,"order").__setitem__("cross_level_and_sense_risks",[])),
("signoff_fabricated",lambda q,p,s,t:q.rec(p,"mind").__setitem__("independent_signoff",True)),
("reviewer_fabricated",lambda q,p,s,t:q.rec(p,"believe").__setitem__("independent_reviewer","Reviewer")),
("release_approval_fabricated",lambda q,p,s,t:q.rec(p,"course").__setitem__("release_approval",True)),
("task_approval_fabricated",lambda q,p,s,t:q.task(t,"cause").__setitem__("approval",True)),
("task_status_promoted",lambda q,p,s,t:q.task(t,"fact").__setitem__("review_status","APPROVED")),
("reviewer_assigned",lambda q,p,s,t:q.task(t,"order").__setitem__("reviewer_assigned","Reviewer")),
("review_timestamp",lambda q,p,s,t:q.task(t,"set").__setitem__("reviewer_signed_at","2026-12-02T00:00:00Z")),
("review_dimension_promoted",lambda q,p,s,t:q.task(t,"mean").__setitem__("exact_sense_cefr_review","APPROVED")),
("hold_lifted",lambda q,p,s,t:next(x for x in s["entries"] if x["level"]=="A2" and x["word"]=="believe").__setitem__("editorial_hold",False)),
("reviewed_flag_set",lambda q,p,s,t:next(x for x in s["entries"] if x["level"]=="A2" and x["word"]=="mind").__setitem__("reviewed_english",True)),
("shortlist_approval_set",lambda q,p,s,t:next(x for x in s["entries"] if x["level"]=="A2" and x["word"]=="cause").__setitem__("release_approved",True)),
("wordnet_mapping_claimed",lambda q,p,s,t:p["historical_wordnet"].__setitem__("synset_mapping_performed",True)),
("wordnet_resolved",lambda q,p,s,t:p["historical_wordnet"].__setitem__("status","RESOLVED")),
("named_entity_complete",lambda q,p,s,t:p["named_entity_screen"].__setitem__("status","COMPLETE")),
("audio_generated",lambda q,p,s,t:p["release_boundary"].__setitem__("audio_generated",True)),
("audio_listened",lambda q,p,s,t:p["release_boundary"].__setitem__("audio_listened",True)),
("iphone_claimed",lambda q,p,s,t:p["release_boundary"].__setitem__("physical_iphone_safari_review",True)),
("deployment_claimed",lambda q,p,s,t:p["release_boundary"].__setitem__("production_deployment",True)),
("wrong_scope",lambda q,p,s,t:p.__setitem__("project_scope","SUPERSEDED_5000")),
("wrong_shortlist_sha",lambda q,p,s,t:p.__setitem__("shortlist_blob_sha","0"*40)),
("wrong_tasks_sha",lambda q,p,s,t:p.__setitem__("review_tasks_blob_sha","0"*40)),
("wrong_counts",lambda q,p,s,t:p["counts_by_level"].__setitem__("A2",199)),
("nonzero_approvals",lambda q,p,s,t:p["independently_approved_by_level"].__setitem__("A2",1)),
("cambridge_limitation_erased",lambda q,p,s,t:p["source_access_limitations"].__setitem__("cambridge","All pages directly inspected")),
("oxford_403_erased",lambda q,p,s,t:p["source_access_limitations"].__setitem__("oxford","All pages directly inspected")),
("snapshot_tampered",lambda q,p,s,t:q.rec(p,"matter")["frozen_shortlist"].__setitem__("example_sentence","changed")),
("duplicate_shortlist_key",lambda q,p,s,t:s["entries"][1].__setitem__("word",s["entries"][0]["word"]))
]
for n,fn in M: setattr(Tests,"test_"+n,mutation(n,fn))
if __name__=="__main__": unittest.main(verbosity=2)
