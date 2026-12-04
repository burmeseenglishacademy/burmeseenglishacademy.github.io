#!/usr/bin/env python3
"""Read-only audit for the C1 racism/abortion/spy/noble/treasury source packet.

The audit checks provenance, exact task mapping, publisher-source scope and
honest hold boundaries. It does not verify linguistic truth or grant approval.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
PACKET = "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-RACISM-SPY-TREASURY-TRIAGE.json"
NOTE = "draft/CEFR-1000-EVIDENCE-2026-12-01-C1-RACISM-SPY-TREASURY-TRIAGE.md"
SHORTLIST = "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS = "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
SHORTLIST_SHA = "475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA = "d9b5dc04b3632ee263a6332b53f9c0d7b5990726"
CURRENT_TASKS_SHA = "65eba56ded2367065c69c0aaf7e7a07a5eff2d72"
OBSERVED = "2026-12-01"
FLAGS = ("reviewed_english", "reviewed_burmese", "reviewed_example",
         "reviewed_level", "reviewed_pronunciation", "release_approved")
TASK_FIELDS = ("english_definition_review", "myanmar_meaning_review",
               "original_example_review", "exact_sense_cefr_review",
               "pronunciation_review")

EXPECTED = {
    "CEFR1000-C1-0803": ("racism", "noun", 71),
    "CEFR1000-C1-0805": ("abortion", "noun", 78),
    "CEFR1000-C1-0818": ("spy", "noun", 159),
    "CEFR1000-C1-0819": ("noble", "adjective", 181),
    "CEFR1000-C1-0822": ("treasury", "noun", 261),
}
SOURCE_EXPECTED = {
    "https://dictionary.cambridge.org/dictionary/learner-english/racism": ("noun", "B2", "EXACT_NOUN_HEADWORD_LABEL", "turn397647search1"),
    "https://www.oxfordlearnersdictionaries.com/definition/american_english/racism": ("noun", None, "NO_EXPLICIT_CEFR_LABEL_OBSERVED", "turn318229search20"),
    "https://dictionary.cambridge.org/dictionary/english/abortion": ("noun", "C1", "EXACT_NOUN_HEADWORD_LABEL", "turn771106search0"),
    "https://www.oxfordlearnersdictionaries.com/definition/english/abortion": ("noun", None, "TOPIC_TAGS_ON_SENSES_1_AND_2_NOT_WORD_LEVEL_CEFR", "turn318229search6"),
    "https://dictionary.cambridge.org/dictionary/learner-english/spy": ("noun", "B1", "EXACT_NOUN_HEADWORD_LABEL", "turn397647search9"),
    "https://dictionary.cambridge.org/dictionary/english/spy": ("noun", "B1", "EXACT_NOUN_HEADWORD_LABEL", "turn397647search11"),
    "https://www.oxfordlearnersdictionaries.com/definition/english/spy_1": ("noun", None, "TOPIC_TAGS_ON_ENTRY_NOT_WORD_LEVEL_CEFR", "turn318229search11"),
    "https://dictionary.cambridge.org/dictionary/learner-english/treasury": ("noun", None, "NO_EXPLICIT_CEFR_LABEL_OBSERVED", "turn771106search7"),
    "https://dictionary.cambridge.org/dictionary/english/treasury": ("noun", None, "NO_EXPLICIT_CEFR_LABEL_OBSERVED", "turn771106search4"),
    "https://www.oxfordlearnersdictionaries.com/definition/english/treasury": ("noun", None, "TOPIC_TAG_ON_SENSE_1_NOT_WORD_LEVEL_CEFR", "turn318229search2"),
    "https://dictionary.cambridge.org/dictionary/english/noble": ("adjective", "C1", "EXACT_ADJECTIVE_MORAL_SENSE_LABEL", "turn397647search0"),
    "https://www.oxfordlearnersdictionaries.com/definition/english/noble_1": ("adjective", None, "TOPIC_TAG_ON_SENSE_1_NOT_WORD_LEVEL_CEFR", "turn318229search5"),
}
ALLOWED_HOSTS = {"dictionary.cambridge.org", "www.oxfordlearnersdictionaries.com"}


def read_json(root: Path, rel: str):
    return json.loads((root / rel).read_text(encoding="utf-8"))


def blob_sha(path: Path) -> str:
    raw = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()


def audit(root: Path = ROOT) -> list[str]:
    root = Path(root)
    errors: list[str] = []
    try:
        packet = read_json(root, PACKET)
        shortlist = read_json(root, SHORTLIST)
        tasks_data = read_json(root, TASKS)
        note = (root / NOTE).read_text(encoding="utf-8")
    except (OSError, UnicodeError, ValueError, TypeError) as exc:
        return [f"cannot load packet/frozen inputs: {exc}"]

    expected_meta = {
        "schema_version": 1,
        "project": "Burmese English Academy CEFR 1000",
        "branch": "cefr-5000-bilingual-qa-staging",
        "status": "AUTHOR_SIDE_PUBLISHER_RESEARCH_ONLY_NOT_INDEPENDENT_SIGNOFF",
        "author_side_only": True,
        "independent_review": False,
        "approval": False,
        "observed_on": OBSERVED,
        "shortlist_path": SHORTLIST,
        "shortlist_blob_sha": SHORTLIST_SHA,
        "review_tasks_path": TASKS,
        "review_tasks_blob_sha": TASKS_SHA,
        "release_effect": "NO_SHORTLIST_CHANGE_NO_REVIEW_STATUS_CHANGE_NO_APPROVAL_NO_DEPLOYMENT",
    }
    for key, value in expected_meta.items():
        if packet.get(key) != value:
            errors.append(f"packet metadata mismatch: {key}")
    if blob_sha(root / SHORTLIST) != SHORTLIST_SHA:
        errors.append("frozen shortlist blob SHA mismatch")
    if blob_sha(root / TASKS) != CURRENT_TASKS_SHA:
        errors.append("review-task blob SHA mismatch")
    if tasks_data.get("source_shortlist_blob_sha") != SHORTLIST_SHA:
        errors.append("review tasks are not bound to frozen shortlist")

    rows = shortlist.get("entries")
    task_rows = tasks_data.get("tasks")
    if not isinstance(rows, list) or len(rows) != 1000:
        return errors + ["shortlist must contain exactly 1000 entries"]
    if not isinstance(task_rows, list) or len(task_rows) != 1000:
        return errors + ["review tasks must contain exactly 1000 rows"]
    shortlist_by_key = {(x.get("level"), x.get("word")): x for x in rows if isinstance(x, dict)}
    task_by_id = {x.get("task_id"): x for x in task_rows if isinstance(x, dict)}
    task_by_key = {(x.get("level"), x.get("headword")): x for x in task_rows if isinstance(x, dict)}

    packet_rows = packet.get("entries")
    if not isinstance(packet_rows, list) or len(packet_rows) != len(EXPECTED):
        return errors + ["packet must contain exactly five C1 task entries"]
    seen_ids: set[str] = set()
    seen_urls: set[str] = set()
    exact_labels = 0
    topic_tags = 0
    no_labels = 0
    for row in packet_rows:
        if not isinstance(row, dict):
            errors.append("packet entry is not an object")
            continue
        task_id = row.get("task_id")
        if task_id in seen_ids:
            errors.append(f"duplicate task ID: {task_id}")
            continue
        seen_ids.add(task_id)
        spec = EXPECTED.get(task_id)
        if spec is None:
            errors.append(f"unexpected task ID: {task_id}")
            continue
        word, pos, index = spec
        if (row.get("headword"), row.get("level"), row.get("part_of_speech")) != (word, "C1", pos):
            errors.append(f"{task_id}: task/headword/POS identity mismatch")
        frozen = shortlist_by_key.get(("C1", word))
        task = task_by_id.get(task_id)
        if not isinstance(frozen, dict) or not isinstance(task, dict):
            errors.append(f"{task_id}: frozen shortlist/task row missing")
            continue
        snapshot = {
            "english_definition": frozen.get("english_definition"),
            "burmese_meaning": frozen.get("burmese_meaning"),
            "example_sentence": frozen.get("example_sentence"),
        }
        if row.get("shortlist_snapshot") != snapshot:
            errors.append(f"{task_id}: frozen bilingual/example snapshot mismatch")
        if frozen.get("source_path") != "draft/A2-C1-EDITORIAL-STARTER.json" or frozen.get("source_index") != index or frozen.get("source_blob_sha") != "b04dd85db5cfae131c25aa4c73109778991b6fdc":
            errors.append(f"{task_id}: frozen source identity mismatch")
        if task.get("source_path") != frozen.get("source_path") or task.get("source_index") != index or task.get("source_blob_sha") != frozen.get("source_blob_sha") or task.get("shortlist_blob_sha") != SHORTLIST_SHA:
            errors.append(f"{task_id}: review-task source identity mismatch")
        if frozen.get("editorial_hold") is not True or any(frozen.get(flag) is not False for flag in FLAGS):
            errors.append(f"{task_id}: shortlist hold/review flags changed")
        if frozen.get("status") != "PROVISIONAL_SHORTLIST_INDEPENDENT_REVIEW_PENDING":
            errors.append(f"{task_id}: shortlist status is no longer provisional")
        if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False:
            errors.append(f"{task_id}: review task is no longer pending/unapproved")
        if any(task.get(field) != "PENDING" for field in TASK_FIELDS):
            errors.append(f"{task_id}: review dimension changed")
        if task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None or task.get("reviewer_assigned") is not None:
            errors.append(f"{task_id}: reviewer assignment/identity/signature must remain unset")

        sources = row.get("source_evidence")
        if not isinstance(sources, list) or not sources:
            errors.append(f"{task_id}: publisher source list missing")
            continue
        for source in sources:
            if not isinstance(source, dict):
                errors.append(f"{task_id}: malformed source row")
                continue
            url = source.get("url")
            if url in seen_urls:
                errors.append(f"duplicate publisher source URL: {url}")
            seen_urls.add(url)
            expected_source = SOURCE_EXPECTED.get(url)
            if expected_source is None:
                errors.append(f"{task_id}: unexpected publisher URL: {url}")
                continue
            expected_pos, expected_label, expected_scope, expected_ref = expected_source
            if (source.get("exact_part_of_speech"), source.get("cefr_label"), source.get("cefr_scope"), source.get("source_search_result_ref")) != (expected_pos, expected_label, expected_scope, expected_ref):
                errors.append(f"{task_id}: source POS/CEFR/scope/ref mismatch for {url}")
            if source.get("observed_on") != OBSERVED or source.get("retrieval_method") != "WEB_SEARCH_RESULT_EXTRACT":
                errors.append(f"{task_id}: source date/retrieval method mismatch for {url}")
            if source.get("direct_page_opened") is not False or source.get("direct_open_status") != "HTTP_403_FORBIDDEN":
                errors.append(f"{task_id}: source must retain direct-open HTTP 403 limitation for {url}")
            if source.get("publisher_source") is not True:
                errors.append(f"{task_id}: source must be a publisher source for {url}")
            parsed = urlparse(str(url))
            if parsed.scheme != "https" or parsed.hostname not in ALLOWED_HOSTS:
                errors.append(f"{task_id}: non-allowlisted publisher URL {url}")
            if url == "https://dictionary.cambridge.org/dictionary/english/treasury":
                if (source.get("exact_headword") != "treasury"
                        or source.get("surface_form") != "the Treasury"
                        or source.get("target_relation") != "RELATED_ARTICLE_PLUS_CAPITALIZED_INSTITUTION_FORM"):
                    errors.append(f"{task_id}: Cambridge Treasury article/capitalization relation mismatch")
            elif source.get("exact_headword") != word or source.get("surface_form") != word:
                errors.append(f"{task_id}: source headword/surface-form mismatch for {url}")
            if expected_label is None:
                if "TOPIC_TAG" in expected_scope:
                    topic_tags += 1
                else:
                    no_labels += 1
            else:
                exact_labels += 1
            if url not in note:
                errors.append(f"{task_id}: source URL missing from Markdown note: {url}")
        wordnet = row.get("wordnet_and_named_entity_provenance", {})
        if wordnet.get("wordnet_version") is not None or wordnet.get("wordnet_synset_id") is not None or wordnet.get("wordnet_derived_cefr") is not False:
            errors.append(f"{task_id}: WordNet must not supply CEFR or be fabricated")
        if wordnet.get("historical_wordnet_audit") != "NOT_PERFORMED":
            errors.append(f"{task_id}: historical WordNet audit must remain explicitly unresolved")
        if row.get("editorial_hold") is not True or row.get("independent_review_pending") is not True or row.get("independent_approval") is not False:
            errors.append(f"{task_id}: hold/independent approval boundary changed")

    if seen_ids != set(EXPECTED):
        errors.append(f"packet task coverage mismatch: {len(seen_ids)}/5")
    summary = packet.get("summary", {})
    required_summary = {
        "entries": 5, "publisher_source_records": 12,
        "explicit_exact_target_cefr_labels": 5,
        "publisher_topic_tag_records": 4, "no_explicit_cefr_label_records": 3,
        "exact_sense_cefr_challenges": 2, "capitalization_or_named_entity_warnings": 1,
        "observed_cefr_label_records": 9, "direct_publisher_page_inspections": 0,
        "independent_approvals": 0,
    }
    if summary != required_summary:
        errors.append("packet summary mismatch")
    if len(seen_urls) != 12 or exact_labels != 5 or topic_tags != 4 or no_labels != 3:
        errors.append("publisher-source coverage/CEFR label accounting mismatch")

    methodology = packet.get("methodology_sources")
    if not isinstance(methodology, list) or len(methodology) != 1:
        errors.append("exactly one Oxford CEFR methodology source required")
    else:
        method = methodology[0]
        if method.get("url") != "https://www.oxfordlearnersdictionaries.com/about/wordlists/cefr" or method.get("source_search_result_ref") != "turn318229search1":
            errors.append("Oxford CEFR methodology source identity mismatch")
        if method.get("observed_on") != OBSERVED or method.get("retrieval_method") != "WEB_SEARCH_RESULT_EXTRACT":
            errors.append("Oxford CEFR methodology provenance/date mismatch")
        if method.get("direct_page_opened") is not False or method.get("direct_open_status") != "NOT_ATTEMPTED":
            errors.append("Oxford methodology direct-open status mismatch")
        if "does not grade specific grammar points or vocabulary items" not in method.get("note", ""):
            errors.append("Oxford methodology note must distinguish ability scales from word labels")
        if method.get("url") not in note:
            errors.append("Oxford CEFR methodology URL missing from Markdown note")

    for required in (SHORTLIST_SHA, TASKS_SHA, "b04dd85db5cfae131c25aa4c73109778991b6fdc", "not an independent review", "author-side", "no approval", "2026-12-01"):
        if required.lower() not in note.lower():
            errors.append(f"Markdown note missing required provenance/scope marker: {required}")
    for task_id in EXPECTED:
        if task_id not in note:
            errors.append(f"Markdown note missing task ID: {task_id}")
    if "Historical WordNet ancestry remains unaudited" not in note:
        errors.append("Markdown note must disclose unresolved historical WordNet audit")
    if "capitalization/named-entity" not in note:
        errors.append("Markdown note must disclose treasury capitalization/named-entity risk")
    if packet.get("author_side_only") is not True or packet.get("independent_review") is not False or packet.get("approval") is not False:
        errors.append("packet must remain author-side and unapproved")
    return errors


if __name__ == "__main__":
    problems = audit()
    if problems:
        print("C1 racism/abortion/spy/noble/treasury packet audit: FAIL")
        for item in problems:
            print(f"- {item}")
        raise SystemExit(1)
    print("C1 racism/abortion/spy/noble/treasury packet audit: PASS")
    print("Five frozen C1 tasks, 12 dated publisher extracts, exact/topic/no-label distinctions, provenance and editorial holds verified.")
    print("Author-side source triage only; independent approval remains 0.")
