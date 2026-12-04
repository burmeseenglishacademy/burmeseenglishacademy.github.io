#!/usr/bin/env python3
"""Fail-closed audit for A2 Cambridge/Oxford exact-sense and cross-level evidence."""
from __future__ import annotations
import hashlib, json
from pathlib import Path
from urllib.parse import urlparse
ROOT=Path(__file__).resolve().parents[2]
SHORTLIST_PATH=ROOT/"draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH=ROOT/"draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
PACKET_PATH=ROOT/"draft/CEFR-1000-EVIDENCE-2026-12-02-A2-CROSS-PUBLISHER-EXACT-SENSE-TRIAGE.json"
SHORTLIST_SHA="475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA="2a4a098a23910ebdf56d1507fe69e5d822848477"  # packet-era task snapshot
CURRENT_TASKS_SHA="65eba56ded2367065c69c0aaf7e7a07a5eff2d72"
DATE="2026-12-02"
OXFORD_URL="https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/The_Oxford_3000_by_CEFR_level.pdf"
REVIEW_FIELDS=("english_definition_review","myanmar_meaning_review","original_example_review","exact_sense_cefr_review","pronunciation_review","named_entity_review","legacy_wordnet_provenance_review","cross_level_conflict_review","unsubstantiated_cefr_risk_review")
EXPECTED_LIST=json.loads(r'''[
  {
    "word": "actually",
    "task": "CEFR1000-A2-0233",
    "pos": "adverb",
    "cam": "https://dictionary.cambridge.org/dictionary/learner-english/actually",
    "cam_label": "A2",
    "cam_sense": "truth of a situation",
    "cam_extract": "used when you are saying what is the truth of a situation",
    "ox_level": "A2",
    "ox_page": 4,
    "ox_line": 929,
    "ox_text": "actually adv.",
    "assessment": "ALIGNS_A2_TRUTH_SENSE_AND_OXFORD_A2_HEADWORD_POS"
  },
  {
    "word": "almost",
    "task": "CEFR1000-A2-0254",
    "pos": "adverb",
    "cam": "https://dictionary.cambridge.org/dictionary/learner-english/almost",
    "cam_label": "A2",
    "cam_sense": "very nearly; close to happening or being the case, but not quite",
    "cam_extract": "If something almost happens, it does not happen but it is very close to happening",
    "ox_level": "A2",
    "ox_page": 4,
    "ox_line": 945,
    "ox_text": "almost adv.",
    "assessment": "ALIGNS_A2_NEAR_COMPLETION_SENSE_AND_OXFORD_A2_HEADWORD_POS"
  },
  {
    "word": "able",
    "task": "CEFR1000-A2-0269",
    "pos": "adjective",
    "cam": "https://dictionary.cambridge.org/dictionary/learner-english/able",
    "cam_label": "A2",
    "cam_sense": "having the ability or possibility to do something, in the be able to construction",
    "cam_extract": "to have the ability to do something or the possibility of doing something",
    "ox_level": "A2",
    "ox_page": 4,
    "ox_line": 921,
    "ox_text": "able adj.",
    "assessment": "ALIGNS_A2_ABILITY_CONSTRUCTION_AND_OXFORD_A2_HEADWORD_POS"
  },
  {
    "word": "available",
    "task": "CEFR1000-A2-0298",
    "pos": "adjective",
    "cam": "https://dictionary.cambridge.org/dictionary/learner-english/available",
    "cam_label": "A2",
    "cam_sense": "ready to be used or obtained",
    "cam_extract": "If something is available, you can use it or get it",
    "ox_level": "A2",
    "ox_page": 4,
    "ox_line": 981,
    "ox_text": "available adj.",
    "assessment": "ALIGNS_A2_READY_TO_USE_SENSE_AND_OXFORD_A2_HEADWORD_POS"
  },
  {
    "word": "company",
    "task": "CEFR1000-A2-0211",
    "pos": "noun",
    "cam": "https://dictionary.cambridge.org/us/dictionary/learner-english/company",
    "cam_label": "A2",
    "cam_sense": "an organisation that sells goods or services",
    "cam_extract": "an organization that sells goods or services",
    "ox_level": "A1",
    "ox_page": 1,
    "ox_line": 164,
    "ox_text": "company n.",
    "assessment": "CAMBRIDGE_A2_BUSINESS_SENSE_VS_OXFORD_A1_HEADWORD_POS_CONFLICT"
  },
  {
    "word": "someone",
    "task": "CEFR1000-A2-0208",
    "pos": "pronoun",
    "cam": "https://dictionary.cambridge.org/dictionary/learner-english/someone",
    "cam_label": "A2",
    "cam_sense": "an unspecified person whose identity is unknown or unimportant",
    "cam_extract": "used to refer to a person when you do not know who they are or when it is not important who they are",
    "ox_level": "A1",
    "ox_page": 3,
    "ox_line": 724,
    "ox_text": "someone pron.",
    "assessment": "CAMBRIDGE_A2_INDEFINITE_PRONOUN_VS_OXFORD_A1_HEADWORD_POS_CONFLICT"
  },
  {
    "word": "health",
    "task": "CEFR1000-A2-0239",
    "pos": "noun",
    "cam": "https://dictionary.cambridge.org/us/dictionary/learner-english/health",
    "cam_label": "A2",
    "cam_sense": "the condition of a person's body",
    "cam_extract": "the condition of your body",
    "ox_level": "A1",
    "ox_page": 2,
    "ox_line": 362,
    "ox_text": "health n.",
    "assessment": "CAMBRIDGE_A2_BODY_CONDITION_VS_OXFORD_A1_HEADWORD_POS_CONFLICT"
  },
  {
    "word": "information",
    "task": "CEFR1000-A2-0242",
    "pos": "noun",
    "cam": "https://dictionary.cambridge.org/dictionary/learner-english/information",
    "cam_label": "A2",
    "cam_sense": "facts about a situation, person or event",
    "cam_extract": "facts about a situation, person, event, etc",
    "ox_level": "A1",
    "ox_page": 2,
    "ox_line": 401,
    "ox_text": "information n.",
    "assessment": "CAMBRIDGE_A2_INFORMATION_SENSE_VS_OXFORD_A1_HEADWORD_POS_CONFLICT"
  },
  {
    "word": "story",
    "task": "CEFR1000-A2-0238",
    "pos": "noun",
    "cam": "https://dictionary.cambridge.org/us/dictionary/learner-english/story",
    "cam_label": "A2",
    "cam_sense": "a description of a series of real or imaginary events intended to entertain",
    "cam_extract": "a description of a series of real or imaginary events which is intended to entertain people",
    "ox_level": "A1",
    "ox_page": 3,
    "ox_line": 750,
    "ox_text": "story n.",
    "assessment": "CAMBRIDGE_A2_NARRATIVE_SENSE_VS_OXFORD_A1_HEADWORD_POS_CONFLICT"
  },
  {
    "word": "area",
    "task": "CEFR1000-A2-0229",
    "pos": "noun",
    "cam": "https://dictionary.cambridge.org/dictionary/learner-english/area",
    "cam_label": "A2",
    "cam_sense": "a region of a country or city",
    "cam_extract": "a region of a country or city",
    "ox_level": "A1",
    "ox_page": 1,
    "ox_line": 41,
    "ox_text": "area n.",
    "assessment": "CAMBRIDGE_A2_REGION_VS_OXFORD_A1_AND_EXAMPLE_B1_PART_SENSE"
  },
  {
    "word": "team",
    "task": "CEFR1000-A2-0207",
    "pos": "noun",
    "cam": "https://dictionary.cambridge.org/dictionary/learner-english/team",
    "cam_label": "A2",
    "cam_sense": "a group of people who play a sport or game together against another group",
    "cam_extract": "a group of people who play a sport or game together against another group of players",
    "ox_level": "A1",
    "ox_page": 3,
    "ox_line": 775,
    "ox_text": "team n.",
    "assessment": "CAMBRIDGE_A2_SPORT_VS_B1_WORK_TEAM_AND_OXFORD_A1"
  },
  {
    "word": "while",
    "task": "CEFR1000-A2-0204",
    "pos": "conjunction",
    "cam": "https://dictionary.cambridge.org/us/dictionary/learner-english/while",
    "cam_label": "A2",
    "cam_sense": "during the time that another action is happening",
    "cam_extract": "during the time that",
    "ox_level": "A2",
    "ox_page": 6,
    "ox_line": 1780,
    "ox_text": "while conj.",
    "assessment": "ALIGNS_A2_TIME_CONJUNCTION_AND_OXFORD_A2_HEADWORD_POS"
  },
  {
    "word": "change",
    "task": "CEFR1000-A2-0217",
    "pos": "verb",
    "cam": "https://dictionary.cambridge.org/dictionary/learner-english/change",
    "cam_label": "A2",
    "cam_sense": "to become different or make someone or something become different",
    "cam_extract": "to become different, or to make someone or something become different",
    "ox_level": "A1",
    "ox_page": 1,
    "ox_line": 138,
    "ox_text": "change v., n.",
    "assessment": "CAMBRIDGE_A2_DIFFERENT_SENSE_BUT_EXAMPLE_SELECTS_A1_SWITCH_SENSE"
  },
  {
    "word": "future",
    "task": "CEFR1000-A2-0265",
    "pos": "noun",
    "cam": "https://dictionary.cambridge.org/dictionary/learner-english/future",
    "cam_label": "B1",
    "cam_sense": "the time that is to come",
    "cam_extract": "the time that is to come",
    "ox_level": "A1",
    "ox_page": 2,
    "ox_line": 327,
    "ox_text": "future n.",
    "assessment": "CAMBRIDGE_B1_TIME_SENSE_NOT_A2_GRAMMAR_SENSE"
  },
  {
    "word": "job",
    "task": "CEFR1000-A2-0222",
    "pos": "noun",
    "cam": "https://dictionary.cambridge.org/us/dictionary/learner-english/job",
    "cam_label": "A1",
    "cam_sense": "regular work done to earn money",
    "cam_extract": "the regular work that you do in order to earn money",
    "ox_level": "A1",
    "ox_page": 2,
    "ox_line": 415,
    "ox_text": "job n.",
    "assessment": "CAMBRIDGE_A1_PAID_EMPLOYMENT_SENSE_NOT_A2_TASK_SENSE"
  }
]''')
EXPECTED={row["word"]:row for row in EXPECTED_LIST}
def read_json(path:Path)->dict:
 value=json.loads(path.read_text(encoding="utf-8"))
 if not isinstance(value,dict): raise ValueError(f"{path.name} must contain an object")
 return value
def git_blob_sha(path:Path)->str:
 raw=path.read_bytes()
 return hashlib.sha1(b"blob "+str(len(raw)).encode("ascii")+b"\0"+raw).hexdigest()
def validate_data(shortlist:dict,tasks:dict,packet:dict)->list[str]:
 errors=[]; levels=("A1","A2","B1","B2","C1")
 if packet.get("scope")!="CEFR-1000 ONLY" or packet.get("status")!="AUTHOR_SIDE_RESEARCH_LEADS_ONLY_NOT_INDEPENDENT_VERIFICATION": errors.append("packet scope/status mismatch")
 if packet.get("created_on")!=DATE or packet.get("provenance",{}).get("observed_on")!=DATE: errors.append("observation date mismatch")
 frozen=packet.get("frozen_inputs",{})
 if frozen.get("shortlist_blob_sha")!=SHORTLIST_SHA or frozen.get("review_tasks_blob_sha")!=TASKS_SHA: errors.append("frozen input SHA mismatch")
 if shortlist.get("scope_target")!={x:200 for x in levels} or len(shortlist.get("entries",[]))!=1000: errors.append("shortlist must remain exactly 1,000 / 200 per level")
 if tasks.get("scope")!="CEFR-1000 ONLY" or len(tasks.get("tasks",[]))!=1000: errors.append("task manifest scope/count mismatch")
 entries=shortlist.get("entries",[])
 if len({str(e.get("word","")).casefold() for e in entries})!=1000: errors.append("global headword deduplication failed")
 if len({(e.get("level"),str(e.get("word","")).casefold(),e.get("part_of_speech")) for e in entries})!=1000: errors.append("level/word/POS deduplication failed")
 prov=packet.get("provenance",{})
 if prov.get("direct_cambridge_page_access")!="NOT_CONFIRMED_HTTP_403_FOR_ALL_FIFTEEN" or prov.get("direct_oxford_pdf_access")!="CONFIRMED_DIRECT_OPENED": errors.append("publisher access provenance mismatch")
 if prov.get("independent_reviewer") is not None or prov.get("independent_signoff") is not False or prov.get("author_side_only") is not True: errors.append("packet must not claim independent review")
 if packet.get("legacy_wordnet_context",{}).get("headword_synset_mapping_performed") is not False: errors.append("cannot claim WordNet mapping")
 if packet.get("named_entity_screening",{}).get("status")!="NOT_PERFORMED": errors.append("cannot claim named-entity screening")
 if packet.get("cross_level_conflict_screening",{}).get("status")!="PARTIAL_SENSE_NOTES_ONLY": errors.append("cannot claim project-wide conflict screening")
 records=packet.get("records",[])
 if not isinstance(records,list) or len(records)!=15: return errors+["exactly fifteen records required"]
 by_word={r.get("headword"):r for r in records if isinstance(r,dict)}
 if set(by_word)!=set(EXPECTED) or len(by_word)!=15: errors.append("record headword set mismatch")
 task_by_id={t.get("task_id"):t for t in tasks.get("tasks",[]) if isinstance(t,dict)}
 entry_by_key={(e.get("level"),e.get("word"),e.get("part_of_speech")):e for e in entries}
 for word,exp in EXPECTED.items():
  r=by_word.get(word)
  if not r: continue
  if (r.get("task_id"),r.get("part_of_speech"),r.get("candidate_level_assessment"))!=(exp["task"],exp["pos"],exp["assessment"]): errors.append(f"{word}: task/POS/assessment mismatch")
  entry=entry_by_key.get(("A2",word,exp["pos"]))
  if entry is None: errors.append(f"{word}: A2 shortlist entry missing"); continue
  snap={k:entry.get(k) for k in ("english_definition","burmese_meaning","example_sentence")}
  if r.get("shortlist_snapshot")!=snap: errors.append(f"{word}: shortlist snapshot mismatch")
  if entry.get("editorial_hold") is not True: errors.append(f"{word}: editorial hold removed")
  for flag in ("reviewed_english","reviewed_burmese","reviewed_example","reviewed_level","reviewed_pronunciation","release_approved"):
   if entry.get(flag) is not False: errors.append(f"{word}: {flag} must remain false")
  task=task_by_id.get(exp["task"])
  if not task or (task.get("headword"),task.get("level"),task.get("part_of_speech"))!=(word,"A2",exp["pos"]): errors.append(f"{word}: review-task linkage mismatch"); continue
  if any(task.get(k)!=entry.get(k) for k in ("source_path","source_index","source_blob_sha")): errors.append(f"{word}: source pointer mismatch")
  urls=task.get("source_evidence_urls",[])
  if not isinstance(urls,list) or exp["cam"] not in urls or OXFORD_URL not in urls: errors.append(f"{word}: task missing Cambridge/Oxford source URL")
  if task.get("source_observed_on")!=DATE: errors.append(f"{word}: task observation date mismatch")
  if task.get("review_status")!="PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False: errors.append(f"{word}: task must remain pending/unapproved")
  if any(task.get(k) is not None for k in ("reviewer_assigned","reviewer_identity","reviewer_signed_at")): errors.append(f"{word}: reviewer/signature must remain empty")
  for field in REVIEW_FIELDS:
   if task.get(field)!="PENDING": errors.append(f"{word}: {field} must remain PENDING")
  obs=r.get("source_observations",[])
  if not isinstance(obs,list) or len(obs)!=2: errors.append(f"{word}: exactly two publisher observations required"); continue
  cam,ox=obs
  if (cam.get("publisher"),cam.get("source_url"),cam.get("observed_on"),cam.get("cefr_label"),cam.get("label_scope"),cam.get("direct_page_access"))!=("Cambridge University Press",exp["cam"],DATE,exp["cam_label"],"EXACT_SENSE_CEFR","NOT_CONFIRMED_HTTP_403"): errors.append(f"{word}: Cambridge provenance mismatch")
  if cam.get("capture_method")!="OFFICIAL_SEARCH_RESULT_EXTRACT" or cam.get("exact_sense_summary")!=exp["cam_sense"] or cam.get("search_extract")!=exp["cam_extract"] or cam.get("independent_review") is not False: errors.append(f"{word}: Cambridge sense/capture mismatch")
  if len(str(cam.get("search_extract","")).split())>25: errors.append(f"{word}: Cambridge extract exceeds short evidence limit")
  if (ox.get("publisher"),ox.get("source_url"),ox.get("observed_on"),ox.get("cefr_label"),ox.get("label_scope"),ox.get("direct_page_access"),ox.get("pdf_page"),ox.get("pdf_line"))!=("Oxford University Press",OXFORD_URL,DATE,exp["ox_level"],"HEADWORD_POS_ONLY","CONFIRMED",exp["ox_page"],exp["ox_line"]): errors.append(f"{word}: Oxford PDF provenance mismatch")
  if ox.get("capture_method")!="DIRECT_OPENED_PDF_TEXT" or ox.get("search_extract")!=exp["ox_text"] or ox.get("independent_review") is not False: errors.append(f"{word}: Oxford capture mismatch")
  for src in (cam,ox):
   u=urlparse(str(src.get("source_url","")))
   if u.scheme!="https" or not u.hostname: errors.append(f"{word}: invalid source URL")
  if not r.get("myanmar_qa",{}).get("observation") or not r.get("example_grammar_qa",{}).get("grammar"): errors.append(f"{word}: missing Myanmar/example triage")
  if r.get("status")!="AUTHOR_SIDE_OBSERVATION_NOT_REVIEWED" or r.get("independent_review_status")!="NOT_REVIEWED": errors.append(f"{word}: record must remain not reviewed")
  if r.get("independent_reviewer") is not None or r.get("independent_signoff") is not False or r.get("release_approval") is not False: errors.append(f"{word}: fabricated reviewer/signoff/approval")
  if not r.get("cross_level_and_sense_risks"): errors.append(f"{word}: missing sense/conflict risks")
 counts=packet.get("interpretation",{}).get("counts",{})
 if counts.get("records")!=15 or counts.get("independent_approvals")!=0: errors.append("packet count metadata mismatch")
 return errors
def audit()->list[str]:
 for path in (SHORTLIST_PATH,TASKS_PATH,PACKET_PATH):
  if not path.is_file(): return [f"required file missing: {path.relative_to(ROOT)}"]
 s=read_json(SHORTLIST_PATH); t=read_json(TASKS_PATH); p=read_json(PACKET_PATH)
 if git_blob_sha(SHORTLIST_PATH)!=SHORTLIST_SHA: return ["actual shortlist blob SHA mismatch"]
 if git_blob_sha(TASKS_PATH)!=CURRENT_TASKS_SHA: return ["actual task blob SHA mismatch"]
 return validate_data(s,t,p)
if __name__=="__main__":
 errors=audit()
 if errors:
  for e in errors: print("FAIL:",e)
  raise SystemExit(1)
 print("PASS: 15 A2 Cambridge exact-sense/Oxford headword-POS records; all review tasks remain pending and all shortlist entries remain held.")
