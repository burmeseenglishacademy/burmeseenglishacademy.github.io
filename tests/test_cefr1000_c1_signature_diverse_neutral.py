"""Adversarial provenance tests for the C1 signature/diverse/neutral packet."""
import copy
import unittest
from tools.audit_cefr1000_c1_signature_diverse_neutral import (
    audit_data, EXPECTED, SHORTLIST_SHA, TASKS_SHA, CURRENT_TASKS_SHA, OBSERVED
)

def fixtures():
    shortlist_entries=[]
    tasks=[]
    packet_entries=[]
    for task_id, exp in EXPECTED.items():
        word, pos, idx = exp["word"], exp["pos"], exp["index"]
        frozen={
            "word":word,"level":"C1","part_of_speech":pos,"source_index":idx,
            "source_blob_sha":exp["source_blob_sha"],
            "english_definition":"", "burmese_meaning":"", "example_sentence":"",
            "editorial_hold":True,"release_approved":False,
            "reviewed_english":False,"reviewed_burmese":False,"reviewed_example":False,
            "reviewed_level":False,"reviewed_pronunciation":False
        }
        shortlist_entries.append(frozen)
        task={
            "task_id":task_id,"level":"C1","headword":word,"part_of_speech":pos,
            "source_index":idx,"source_blob_sha":exp["source_blob_sha"],
            "shortlist_blob_sha":SHORTLIST_SHA,"source_evidence_urls":[],
            "source_observed_on":None,"review_status":"PENDING_INDEPENDENT_REVIEW",
            "reviewer_assigned":None,"reviewer_identity":None,"reviewer_signed_at":None,
            "approval":False,"english_definition_review":"PENDING","myanmar_meaning_review":"PENDING",
            "original_example_review":"PENDING","exact_sense_cefr_review":"PENDING","pronunciation_review":"PENDING"
        }
        tasks.append(task)
        packet_entries.append({
            "task_id":task_id,"headword":word,"level":"C1","part_of_speech":pos,
            "source_index":idx,"source_blob_sha":exp["source_blob_sha"],
            "shortlist_snapshot":{"english_definition":"","burmese_meaning":"","example_sentence":""},
            "cefr_disposition":{
                "CEFR1000-C1-0804":"C1_PROVISIONAL_CHALLENGED_BY_CAMBRIDGE_AND_OXFORD_B1_NOUN_EVIDENCE_HOLD",
                "CEFR1000-C1-0809":"C1_PROVISIONAL_CHALLENGED_BY_CAMBRIDGE_AND_OXFORD_B2_ADJECTIVE_EVIDENCE_HOLD",
                "CEFR1000-C1-0815":"C1_CAMBRIDGE_EXACT_SENSE_VS_OXFORD_B2_HEADWORD_POS_LEVEL_CONFLICT_HOLD"
            }[task_id],
            "source_evidence":[
                {
                    "url":url,"exact_headword":word,"surface_form":word,"exact_part_of_speech":pos,
                    "cefr_label":rec[0],"cefr_scope":rec[1],"source_search_result_ref":rec[2],
                    "direct_open_status":rec[3],"direct_page_opened":False,
                    "retrieval_method":"SEARCH_INDEXED_EXTRACT","observed_on":OBSERVED,
                    "publisher_source":True,"publisher":"Publisher dictionary"
                }
                for url,rec in zip(exp["urls"],exp["records"])
            ]
        })
    shortlist={"entries":shortlist_entries,"independently_approved_by_level":dict.fromkeys(("A1","A2","B1","B2","C1"),0)}
    tasks_doc={"tasks":tasks,"source_shortlist_blob_sha":SHORTLIST_SHA,
               "independently_approved_by_level":dict.fromkeys(("A1","A2","B1","B2","C1"),0)}
    packet={"branch":"cefr-5000-bilingual-qa-staging","observed_on":OBSERVED,
            "shortlist_blob_sha":SHORTLIST_SHA,"review_tasks_blob_sha":TASKS_SHA,
            "author_side_only":True,"independent_review":False,"approval":False,
            "release_effect":"NO_SHORTLIST_CHANGE_NO_REVIEW_STATUS_CHANGE_NO_APPROVAL_NO_DEPLOYMENT",
            "entries":packet_entries}
    return shortlist,tasks_doc,packet

class C1LevelConflictAuditTests(unittest.TestCase):
    def setUp(self):
        self.shortlist,self.tasks,self.packet=fixtures()
    def run_audit(self):
        return audit_data(self.shortlist,self.tasks,self.packet,SHORTLIST_SHA,CURRENT_TASKS_SHA)
    def test_baseline_author_side_packet_passes(self):
        self.assertEqual(self.run_audit(),[])
    def test_shortlist_sha_mismatch_fails(self):
        self.assertTrue(audit_data(self.shortlist,self.tasks,self.packet,"0"*40,TASKS_SHA))
    def test_task_sha_mismatch_fails(self):
        self.assertTrue(audit_data(self.shortlist,self.tasks,self.packet,SHORTLIST_SHA,"0"*40))
    def test_packet_cannot_claim_independence(self):
        self.packet["independent_review"]=True
        self.assertTrue(self.run_audit())
    def test_packet_cannot_claim_approval(self):
        self.packet["approval"]=True
        self.assertTrue(self.run_audit())
    def test_missing_packet_entry_fails(self):
        self.packet["entries"].pop()
        self.assertTrue(self.run_audit())
    def test_task_source_urls_are_bound(self):
        self.tasks["tasks"][0]["source_evidence_urls"]=["https://example.org/fake"]
        self.assertTrue(self.run_audit())
    def test_task_date_is_bound(self):
        self.tasks["tasks"][0]["source_observed_on"]="2026-11-30"
        self.assertTrue(self.run_audit())
    def test_fabricated_reviewer_fails(self):
        self.tasks["tasks"][0]["reviewer_identity"]="invented reviewer"
        self.assertTrue(self.run_audit())
    def test_fabricated_approval_fails(self):
        self.tasks["tasks"][0]["approval"]=True
        self.assertTrue(self.run_audit())
    def test_editorial_hold_cannot_be_removed(self):
        self.shortlist["entries"][0]["editorial_hold"]=False
        self.assertTrue(self.run_audit())
    def test_review_flag_cannot_be_self_set(self):
        self.shortlist["entries"][0]["reviewed_english"]=True
        self.assertTrue(self.run_audit())
    def test_cefr_label_cannot_be_relabelled(self):
        self.packet["entries"][0]["source_evidence"][0]["cefr_label"]="C1"
        self.assertTrue(self.run_audit())
    def test_wordlist_level_cannot_be_promoted_to_sense_tag(self):
        self.packet["entries"][0]["source_evidence"][3]["cefr_scope"]="EXACT_HEADWORD_POS_SENSE_LABEL"
        self.assertTrue(self.run_audit())
    def test_direct_page_open_cannot_be_forged(self):
        self.packet["entries"][0]["source_evidence"][0]["direct_page_opened"]=True
        self.assertTrue(self.run_audit())
    def test_pos_cannot_be_transferred(self):
        self.packet["entries"][0]["source_evidence"][0]["exact_part_of_speech"]="adjective"
        self.assertTrue(self.run_audit())
    def test_source_search_reference_is_required(self):
        self.packet["entries"][0]["source_evidence"][0]["source_search_result_ref"]=""
        self.assertTrue(self.run_audit())

    def test_context_reference_cannot_claim_independent_review(self):
        self.packet["task_source_references"] = [{
            "task_id": "CEFR1000-C1-0804",
            "observed_on": OBSERVED,
            "status": "AUTHOR_SIDE_REFERENCE_ONLY_NOT_INDEPENDENT",
            "sources": [
                {"url": "https://dictionary.cambridge.org/dictionary/learner-english/signature",
                 "publisher": "Cambridge University Press", "observed_on": OBSERVED,
                 "observation_method": "TASK_FILE_REFERENCE_ONLY",
                 "scope": "Navigation pointer retained from the review task; not an exact-sense approval."},
                {"url": "https://www.oxfordlearnersdictionaries.co.uk/external/pdf/wordlists/oxford-3000-5000/The_Oxford_5000_by_CEFR_level.pdf",
                 "publisher": "Oxford University Press", "observed_on": OBSERVED,
                 "observation_method": "TASK_FILE_REFERENCE_ONLY",
                 "scope": "Word/POS list context only; not an exact-sense CEFR label."},
                {"url": "https://www.oxfordlearnersdictionaries.com/about/wordlists/oxford3000-5000",
                 "publisher": "Oxford University Press", "observed_on": OBSERVED,
                 "observation_method": "TASK_FILE_REFERENCE_ONLY",
                 "scope": "General methodology only; not a headword-specific CEFR label."}
            ],
            "independent_review": True,
            "approval": False
        }]
        self.tasks["tasks"][0]["source_evidence_urls"] = [
            x["url"] for x in self.packet["task_source_references"][0]["sources"]
        ]
        self.tasks["tasks"][0]["source_observed_on"] = OBSERVED
        self.assertTrue(self.run_audit())

if __name__ == "__main__":
    unittest.main()
