#!/usr/bin/env python3
"""Fail-closed audit for A1 CEFR-1000 locomotion/sleep/communication evidence."""
from __future__ import annotations
import hashlib, json
from pathlib import Path
from urllib.parse import urlparse
ROOT=Path(__file__).resolve().parents[2]
SHORTLIST_PATH=ROOT/"draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH=ROOT/"draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
PACKET_PATH=ROOT/"draft/CEFR-1000-EVIDENCE-2026-12-02-A1-LOCOMOTION-AND-DAILY-VERB-CROSS-PUBLISHER-TRIAGE.json"
SHORTLIST_SHA="475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA="2a4a098a23910ebdf56d1507fe69e5d822848477"  # packet-era task snapshot
CURRENT_TASKS_SHA="65eba56ded2367065c69c0aaf7e7a07a5eff2d72"
DATE="2026-12-02"
OXFORD_URL="https://www.oup.com.cn/oxfordselect/-wen-jian-1-niu-jin-3000ci-zhuan-lian-jie-shang-chuan-the-oxford-3000-by-cefr-level.pdf"
REVIEW_FIELDS=("english_definition_review","myanmar_meaning_review","original_example_review","exact_sense_cefr_review","pronunciation_review","named_entity_review","legacy_wordnet_provenance_review","cross_level_conflict_review","unsubstantiated_cefr_risk_review")
EXPECTED={
 "come":{"task":"CEFR1000-A1-0058","cam":"https://dictionary.cambridge.org/us/dictionary/learner-english/come","cam_level":"A1","ox_level":"A1","page":1,"line":162},
 "eat":{"task":"CEFR1000-A1-0074","cam":"https://dictionary.cambridge.org/dictionary/learner-english/eat","cam_level":"A1","ox_level":"A1","page":1,"line":234},
 "drink":{"task":"CEFR1000-A1-0075","cam":"https://dictionary.cambridge.org/dictionary/learner-english/drink","cam_level":"A1","ox_level":"A1","page":1,"line":224},
 "look":{"task":"CEFR1000-A1-0067","cam":"https://dictionary.cambridge.org/dictionary/english/look","cam_level":"A1","ox_level":"A1","page":2,"line":454},
 "sleep":{"task":"CEFR1000-A1-0198","cam":"https://dictionary.cambridge.org/us/dictionary/learner-english/sleep","cam_level":"A1","ox_level":"A1","page":3,"line":714},
 "wake":{"task":"CEFR1000-A1-0199","cam":"https://dictionary.cambridge.org/dictionary/english/wake","cam_level":"A1","ox_level":"A2","page":4,"line":864},
 "speak":{"task":"CEFR1000-A1-0200","cam":"https://dictionary.cambridge.org/dictionary/learner-english/speak","cam_level":"A1","ox_level":"A1","page":3,"line":733},
 "walk":{"task":"CEFR1000-A1-0194","cam":"https://dictionary.cambridge.org/dictionary/english/walk","cam_level":"A1","ox_level":"A2","page":4,"line":865},
 "run":{"task":"CEFR1000-A1-0195","cam":"https://dictionary.cambridge.org/us/dictionary/learner-english/run?q=run_1","cam_level":"A1","ox_level":"A1","page":3,"line":668},
 "stand":{"task":"CEFR1000-A1-0197","cam":"https://dictionary.cambridge.org/dictionary/learner-english/stand","cam_level":"A2","ox_level":"A1","page":3,"line":740},
}
def read_json(path:Path)->dict:
    value=json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value,dict): raise ValueError(f"{path.name} must contain an object")
    return value
def git_blob_sha(path:Path)->str:
    raw=path.read_bytes()
    return hashlib.sha1(b"blob "+str(len(raw)).encode("ascii")+b"\0"+raw).hexdigest()
def validate_data(shortlist:dict,tasks:dict,packet:dict)->list[str]:
    errors=[]; levels=("A1","A2","B1","B2","C1")
    if packet.get("scope")!="CEFR-1000 ONLY": errors.append("packet scope mismatch")
    if packet.get("status")!="AUTHOR_SIDE_RESEARCH_LEADS_ONLY_NOT_INDEPENDENT_VERIFICATION": errors.append("packet must remain author-side only")
    if packet.get("created_on")!=DATE or packet.get("provenance",{}).get("observed_on")!=DATE: errors.append("observation date mismatch")
    frozen=packet.get("frozen_inputs",{})
    if frozen.get("shortlist_blob_sha")!=SHORTLIST_SHA or frozen.get("review_tasks_blob_sha")!=TASKS_SHA: errors.append("frozen blob SHA declaration mismatch")
    if shortlist.get("scope_target")!={x:200 for x in levels} or len(shortlist.get("entries",[]))!=1000: errors.append("shortlist must remain exactly 1,000 / 200 per level")
    if tasks.get("scope")!="CEFR-1000 ONLY" or len(tasks.get("tasks",[]))!=1000: errors.append("task manifest scope/count mismatch")
    entries=shortlist.get("entries",[])
    if len({str(e.get("word","")).casefold() for e in entries})!=1000: errors.append("global headword deduplication failed")
    if packet.get("provenance",{}).get("direct_cambridge_page_access")!="NOT_CONFIRMED_HTTP_403_FOR_ALL_TEN": errors.append("Cambridge direct-page limitation must remain explicit")
    if packet.get("provenance",{}).get("direct_oxford_pdf_access")!="CONFIRMED_DIRECT_OPENED": errors.append("Oxford PDF direct-open provenance missing")
    if packet.get("legacy_wordnet_context",{}).get("headword_synset_mapping_performed") is not False: errors.append("cannot claim WordNet mapping")
    if packet.get("named_entity_screening",{}).get("status")!="NOT_PERFORMED": errors.append("cannot claim named-entity screening")
    if packet.get("cross_level_conflict_screening",{}).get("status")!="PARTIAL_SENSE_NOTES_ONLY": errors.append("cannot claim project-wide conflict screening")
    records=packet.get("records",[])
    if not isinstance(records,list) or len(records)!=10: return errors+["exactly ten research records required"]
    by_word={r.get("headword"):r for r in records if isinstance(r,dict)}
    if set(by_word)!=set(EXPECTED) or len(by_word)!=10: errors.append("record headword set mismatch")
    task_by_id={t.get("task_id"):t for t in tasks.get("tasks",[]) if isinstance(t,dict)}
    for word,exp in EXPECTED.items():
        r=by_word.get(word)
        if not r: continue
        if (r.get("task_id"),r.get("part_of_speech"))!=(exp["task"],"verb"): errors.append(f"{word}: task/POS mismatch")
        matches=[e for e in entries if e.get("word")==word and e.get("level")=="A1" and e.get("part_of_speech")=="verb"]
        if len(matches)!=1: errors.append(f"{word}: expected one A1 verb shortlist entry"); continue
        entry=matches[0]; snap={k:entry.get(k) for k in ("english_definition","burmese_meaning","example_sentence")}
        if r.get("shortlist_snapshot")!=snap: errors.append(f"{word}: frozen shortlist snapshot mismatch")
        if entry.get("editorial_hold") is not True: errors.append(f"{word}: editorial hold removed")
        for flag in ("reviewed_english","reviewed_burmese","reviewed_example","reviewed_level","reviewed_pronunciation","release_approved"):
            if entry.get(flag) is not False: errors.append(f"{word}: {flag} must remain false")
        task=task_by_id.get(exp["task"])
        if not task or (task.get("headword"),task.get("level"),task.get("part_of_speech"))!=(word,"A1","verb"):
            errors.append(f"{word}: review-task linkage mismatch"); continue
        if task.get("source_evidence_urls")!=[exp["cam"],OXFORD_URL] or task.get("source_observed_on")!=DATE: errors.append(f"{word}: task source URL/date mismatch")
        if task.get("review_status")!="PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False: errors.append(f"{word}: task must remain pending/unapproved")
        if any(task.get(k) is not None for k in ("reviewer_assigned","reviewer_identity","reviewer_signed_at")): errors.append(f"{word}: reviewer identity/signature must remain empty")
        for field in REVIEW_FIELDS:
            if task.get(field)!="PENDING": errors.append(f"{word}: {field} must remain PENDING")
        obs=r.get("source_observations",[])
        if not isinstance(obs,list) or len(obs)!=2: errors.append(f"{word}: exactly Cambridge and Oxford observations required"); continue
        cam,ox=obs
        if (cam.get("publisher"),cam.get("source_url"),cam.get("observed_on"),cam.get("cefr_label"),cam.get("label_scope"),cam.get("direct_page_access"))!=("Cambridge University Press",exp["cam"],DATE,exp["cam_level"],"EXACT_SENSE_CEFR","NOT_CONFIRMED_HTTP_403"):
            errors.append(f"{word}: Cambridge exact-sense provenance mismatch")
        if cam.get("capture_method")!="OFFICIAL_SEARCH_RESULT_EXTRACT" or not cam.get("search_extract") or cam.get("independent_review") is not False: errors.append(f"{word}: Cambridge capture/independence provenance mismatch")
        if (ox.get("publisher"),ox.get("source_url"),ox.get("observed_on"),ox.get("cefr_label"),ox.get("label_scope"),ox.get("direct_page_access"),ox.get("pdf_page"),ox.get("pdf_line"))!=("Oxford University Press",OXFORD_URL,DATE,exp["ox_level"],"HEADWORD_POS_ONLY","CONFIRMED",exp["page"],exp["line"]):
            errors.append(f"{word}: Oxford headword/POS PDF provenance mismatch")
        if ox.get("capture_method")!="DIRECT_OPENED_PDF_TEXT" or ox.get("search_extract")!=f"{word} v." or ox.get("independent_review") is not False: errors.append(f"{word}: Oxford capture/independence provenance mismatch")
        for source in (cam,ox):
            u=urlparse(str(source.get("source_url","")))
            if u.scheme!="https" or not u.hostname: errors.append(f"{word}: invalid source URL")
        if r.get("status")!="AUTHOR_SIDE_OBSERVATION_NOT_REVIEWED" or r.get("independent_review_status")!="NOT_REVIEWED": errors.append(f"{word}: record must remain not reviewed")
        if r.get("independent_reviewer") is not None or r.get("independent_signoff") is not False or r.get("release_approval") is not False: errors.append(f"{word}: fabricated reviewer/signoff/approval")
        if r.get("myanmar_qa",{}).get("current_gloss")!=entry.get("burmese_meaning"): errors.append(f"{word}: Myanmar snapshot mismatch")
        if r.get("example_grammar_qa",{}).get("current_example")!=entry.get("example_sentence"): errors.append(f"{word}: example snapshot mismatch")
        if not r.get("cross_level_and_sense_risks"): errors.append(f"{word}: missing sense/conflict risks")
    return errors
def main()->int:
    s=read_json(SHORTLIST_PATH); t=read_json(TASKS_PATH); p=read_json(PACKET_PATH)
    if git_blob_sha(SHORTLIST_PATH)!=SHORTLIST_SHA: print("ERROR: frozen shortlist SHA mismatch"); return 1
    if git_blob_sha(TASKS_PATH)!=CURRENT_TASKS_SHA: print("ERROR: frozen task SHA mismatch"); return 1
    errors=validate_data(s,t,p)
    if errors:
        for e in errors: print("ERROR:",e)
        return 1
    print("PASS: 10 A1 verb records; Cambridge exact-sense/Oxford headword-POS evidence, cross-publisher conflicts and pending-review boundaries intact.")
    return 0
if __name__=="__main__": raise SystemExit(main())
