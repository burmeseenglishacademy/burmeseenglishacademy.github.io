#!/usr/bin/env python3
"""Fail-closed A1 article/copula/first-person source audit; author-side only."""
import hashlib,json
from pathlib import Path
from urllib.parse import urlparse
ROOT=Path(__file__).resolve().parents[2]
SHORTLIST=ROOT/"draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS=ROOT/"draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
STARTER=ROOT/"draft/A1-EDITORIAL-STARTER.json"
OXFORD_PACKET=ROOT/"draft/CEFR-1000-OXFORD-A1-SECOND-TWELVE-2026-10-28.json"
AI=ROOT/"draft/CEFR-1000-AI-REVIEW-REGISTER.json"
PACKET=ROOT/"draft/CEFR-1000-EVIDENCE-2026-12-02-A1-ARTICLES-COPULA-FIRST-PERSON-EXACT-SENSE-TRIAGE.json"
OXFORD_URL="https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/The_Oxford_3000_by_CEFR_level.pdf"
EXPECTED={
 "a":("CEFR1000-A1-0001",0,"article","https://dictionary.cambridge.org/us/dictionary/english/a","turn345493search2",5),
 "an":("CEFR1000-A1-0002",1,"article","https://dictionary.cambridge.org/dictionary/english/an","turn453233search27",5),
 "be":("CEFR1000-A1-0003",2,"verb","https://dictionary.cambridge.org/us/dictionary/english/be","turn453233search1",65),
 "i":("CEFR1000-A1-0004",3,"pronoun","https://dictionary.cambridge.org/us/dictionary/english/i","turn453233search5",391)
}
CURRENT_TASKS_SHA="b69eb17ce4bef363c774024439c2e2f928e68500"
FROZEN={"shortlist_blob_sha":"475e68ae17ab97bd937e73e5ce4794e0dcd76551","review_tasks_blob_sha":"2a4a098a23910ebdf56d1507fe69e5d822848477","starter_blob_sha":"ff1e93f60828ef2f94c9146522ce94075183b0ae","prior_oxford_a1_packet_blob_sha":"58f3e5f786c86f16979c562249c1688c63f5f2e1","ai_review_register_blob_sha":"f3ab220b52af4691384f31681ddec69916f9fdd8"}
TASK_FIELDS=("english_definition_review","myanmar_meaning_review","original_example_review","exact_sense_cefr_review","pronunciation_review","named_entity_review","legacy_wordnet_provenance_review","cross_level_conflict_review","unsubstantiated_cefr_risk_review")
REVIEW_FLAGS=("reviewed_english","reviewed_burmese","reviewed_example","reviewed_level","reviewed_pronunciation")
def read(p): return json.loads(p.read_text(encoding="utf-8"))
def blob_sha(p):
 b=p.read_bytes()
 return hashlib.sha1(b"blob "+str(len(b)).encode("ascii")+b"\0"+b).hexdigest()
def validate_data(s,t,st,o,a,p):
 e=[]; f=p.get("frozen_inputs",{})
 for k,path in (("shortlist_blob_sha",SHORTLIST),("starter_blob_sha",STARTER),("prior_oxford_a1_packet_blob_sha",OXFORD_PACKET),("ai_review_register_blob_sha",AI)):
  if f.get(k)!=blob_sha(path): e.append(k+" mismatch")
 if blob_sha(TASKS)!=CURRENT_TASKS_SHA: e.append("current review-task inventory SHA mismatch")
 if FROZEN!={k:f.get(k) for k in FROZEN}: e.append("frozen input SHA map mismatch")
 if p.get("scope")!="CEFR-1000 ONLY" or p.get("status")!="AUTHOR_SIDE_RESEARCH_LEADS_ONLY_NOT_INDEPENDENT_VERIFICATION": e.append("scope/status mismatch")
 prov=p.get("provenance",{})
 if prov.get("observed_on")!="2026-12-02" or prov.get("author_side_only") is not True or prov.get("independent_reviewer") is not None or prov.get("independent_signoff") is not False: e.append("author-side provenance boundary mismatch")
 if prov.get("cambridge_direct_page_opened")!=[] or set(prov.get("cambridge_direct_page_not_confirmed",[]))!=set(EXPECTED) or prov.get("oxford_pdf_direct_opened") is not True: e.append("source-access honesty mismatch")
 if prov.get("oxford_pdf_observation_scope")!="HEADWORD_POS_ONLY_NOT_EXACT_SENSE_CEFR" or prov.get("historical_wordnet_mapping")!="NOT_PERFORMED": e.append("Oxford/WordNet scope mismatch")
 if len(s.get("entries",[]))!=1000 or len(t.get("tasks",[]))!=1000 or len(a.get("entries",[]))!=1000: e.append("canonical 1,000-row inventory changed")
 levels=("A1","A2","B1","B2","C1")
 if {l:sum(x.get("level")==l for x in s.get("entries",[])) for l in levels}!={l:200 for l in levels}: e.append("200-per-level shortlist count mismatch")
 if {l:sum(x.get("level")==l for x in t.get("tasks",[])) for l in levels}!={l:200 for l in levels}: e.append("200-per-level task count mismatch")
 sb={(x.get("level"),x.get("word")):x for x in s.get("entries",[])}
 tb={x.get("task_id"):x for x in t.get("tasks",[])}
 ab={x.get("task_id"):x for x in a.get("entries",[])}
 stmap={x.get("word"):x for x in st.get("entries",[])}
 recs=p.get("records",[])
 if len(recs)!=4 or {x.get("headword") for x in recs}!=set(EXPECTED): e.append("four-record headword set mismatch")
 for r in recs:
  w=r.get("headword")
  if w not in EXPECTED: continue
  tid,index,pos,url,ref,line=EXPECTED[w]
  if r.get("task_id")!=tid or r.get("level")!="A1" or r.get("part_of_speech")!=pos: e.append(w+": task/level/POS mismatch")
  row=sb.get(("A1",w)); task=tb.get(tid); starter=stmap.get(w); airow=ab.get(tid)
  if not row or not task or not starter or not airow: e.append(w+": missing canonical source/task/AI row"); continue
  src=r.get("shortlist_source",{})
  if src.get("source_path")!="draft/A1-EDITORIAL-STARTER.json" or src.get("source_index")!=index or src.get("source_blob_sha")!=FROZEN["starter_blob_sha"]: e.append(w+": starter pointer mismatch")
  if any(row.get(k)!=v for k,v in (("source_path","draft/A1-EDITORIAL-STARTER.json"),("source_index",index),("source_blob_sha",FROZEN["starter_blob_sha"]))): e.append(w+": shortlist source pointer mismatch")
  snap={"english_definition":row.get("english_definition"),"burmese_meaning":row.get("burmese_meaning"),"example_sentence":row.get("example_sentence")}
  if r.get("shortlist_snapshot")!=snap or r.get("shortlist_sense")!=row.get("english_definition") or r.get("shortlist_myanmar_meaning")!=row.get("burmese_meaning") or r.get("shortlist_example")!=row.get("example_sentence"): e.append(w+": frozen bilingual/example snapshot mismatch")
  if any(starter.get(k)!=v for k,v in (("english_definition",row.get("english_definition")),("burmese_meaning",row.get("burmese_meaning")),("example_sentence",row.get("example_sentence")))): e.append(w+": starter row no longer matches shortlist")
  if row.get("editorial_hold") is not True or row.get("release_approved") is not False or any(row.get(k) is not False for k in REVIEW_FLAGS): e.append(w+": shortlist hold/review flags changed")
  if task.get("review_status")!="PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False or task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None or any(task.get(k)!="PENDING" for k in TASK_FIELDS): e.append(w+": independent task not pending")
  if airow.get("ai_review_status")!="PENDING_AI_REVIEW" or airow.get("ai_review") is not None: e.append(w+": AI review state unexpectedly changed")
  obs=r.get("source_observations",[])
  if len(obs)!=2: e.append(w+": expected Cambridge and Oxford observations"); continue
  c=next((x for x in obs if x.get("publisher")=="Cambridge University Press"),None)
  ox=next((x for x in obs if x.get("publisher")=="Oxford University Press"),None)
  if not c or not ox: e.append(w+": missing publisher observation"); continue
  cu=urlparse(c.get("source_url",""))
  if c.get("source_url")!=url or cu.scheme!="https" or cu.netloc!="dictionary.cambridge.org" or c.get("retrieval_ref")!=ref: e.append(w+": Cambridge exact URL/ref mismatch")
  if c.get("observed_on")!="2026-12-02" or c.get("cefr_label")!="A1" or c.get("label_scope")!="EXACT_SENSE_CEFR" or c.get("access")!="SEARCH_RESULT_EXTRACT_ONLY" or c.get("independent_review") is not False: e.append(w+": Cambridge exact-sense CEFR/access binding mismatch")
  if ox.get("source_url")!=OXFORD_URL or ox.get("observed_on")!="2026-12-02" or ox.get("cefr_label")!="A1" or ox.get("label_scope")!="HEADWORD_POS_ONLY" or ox.get("pdf_line")!=line or ox.get("section_heading_line")!=4 or ox.get("independent_review") is not False: e.append(w+": Oxford headword/POS line/scope mismatch")
  if r.get("display_word")!=("I" if w=="i" else w): e.append(w+": display-word/capitalization note mismatch")
  if r.get("status")!="AUTHOR_SIDE_OBSERVATION_NOT_REVIEWED" or r.get("independent_review_status")!="NOT_REVIEWED" or r.get("independent_reviewer") is not None or r.get("independent_signoff") is not False or r.get("release_approval") is not False: e.append(w+": author-side hold flags changed")
  my=r.get("myanmar_qa",{})
  if my.get("fluent_myanmar_independent_review_required") is not True or my.get("independent_signoff") is not False or not my.get("review_prompt"): e.append(w+": Myanmar review boundary/prompt missing")
  ex=r.get("example_grammar_qa",{})
  if ex.get("original_example_independent_review_required") is not True or ex.get("independent_signoff") is not False or not ex.get("observation"): e.append(w+": example grammar review boundary missing")
  if not r.get("cross_level_and_sense_risks"): e.append(w+": cross-level/sense risks missing")
 if p.get("counts",{}).get("records")!=4 or p.get("counts",{}).get("independent_approvals")!=0: e.append("summary count mismatch")
 if p.get("legacy_wordnet_context",{}).get("headword_synset_mapping_performed") is not False or p.get("legacy_wordnet_context",{}).get("wordnet_derived_cefr") is not False: e.append("WordNet provenance/CEFR claim")
 if p.get("named_entity_screening",{}).get("status")!="NOT_PERFORMED" or p.get("named_entity_screening",{}).get("exhaustive_scan") is not False: e.append("named-entity completion claim")
 risk=p.get("cross_level_conflict_screening",{})
 if risk.get("status")!="PARTIAL_SENSE_NOTES_ONLY" or not any("a/an" in x for x in risk.get("issues",[])) or not any("uppercase" in x.lower() for x in risk.get("issues",[])): e.append("article allomorph/uppercase I conflict note missing")
 b=p.get("release_boundary",{})
 for k,v in {"editorial_hold":True,"independent_approvals":0,"shortlist_or_task_fields_changed":False,"ai_review_register_changed":False,"audio_generated_or_listened":False,"physical_iphone_safari_review":False,"production_deployment":False}.items():
  if b.get(k)!=v: e.append("release boundary "+k)
 return e
def main():
 s=read(SHORTLIST); t=read(TASKS); st=read(STARTER); o=read(OXFORD_PACKET); a=read(AI); p=read(PACKET)
 errors=validate_data(s,t,st,o,a,p)
 if errors:
  for x in errors: print("FAIL:",x)
  return 1
 print("PASS: four A1 article/copula/first-person source snapshots, exact-sense labels, Oxford headword/POS lines and no-approval boundaries.")
 return 0
if __name__=="__main__": raise SystemExit(main())
