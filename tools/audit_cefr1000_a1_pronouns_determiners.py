#!/usr/bin/env python3
"""Fail-closed, read-only integrity audit for ten A1 pronoun/determiner research leads.

This validates frozen provenance and author-side source observations only. It
never approves content, signs off Myanmar, generates/listens to audio, or deploys.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
SHORTLIST_PATH = ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH = ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
STARTER_PATH = ROOT / "draft/A1-EDITORIAL-STARTER.json"
OXFORD_PACKET_PATH = ROOT / "draft/CEFR-1000-OXFORD-A1-SECOND-TWELVE-2026-10-28.json"
PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-11-30-A1-PRONOUNS-DETERMINERS-EXACT-SENSE-TRIAGE.json"

SHORTLIST_SHA = "475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA = "d9b5dc04b3632ee263a6332b53f9c0d7b5990726"
STARTER_SHA = "ff1e93f60828ef2f94c9146522ce94075183b0ae"
OXFORD_PACKET_SHA = "58f3e5f786c86f16979c562249c1688c63f5f2e1"
PACKET_SHA = "ec398e1c61c4ef2886d6c02297258245d4e1e484"
LEVELS = ("A1", "A2", "B1", "B2", "C1")
WORDS = ("the", "this", "that", "he", "she", "it", "my", "your", "you", "we")

OXFORD = {
    "the": (3, 789, "the definite article"),
    "this": (3, 802, "this det./pron."),
    "that": (3, 788, "that det., pron., conj."),
    "he": (2, 360, "he pron."),
    "she": (3, 694, "she pron."),
    "it": (2, 410, "it pron."),
    "my": (2, 512, "my det."),
    "your": (3, 916, "your det."),
    "you": (3, 914, "you pron."),
    "we": (3, 873, "we pron."),
}

CAMBRIDGE = {
    "the": ("https://dictionary.cambridge.org/dictionary/learner-english/the", "determiner", "ALREADY_KNOWN_PARTICULAR"),
    "this": ("https://dictionary.cambridge.org/dictionary/learner-english/this", "determiner", "NEAR"),
    "that": ("https://dictionary.cambridge.org/us/dictionary/learner-english/that", "determiner", "NOT_NEAR"),
    "he": ("https://dictionary.cambridge.org/dictionary/learner-english/he", "pronoun", "MALE_PERSON_SUBJECT"),
    "she": ("https://dictionary.cambridge.org/dictionary/learner-english/she", "pronoun", "FEMALE_PERSON_SUBJECT"),
    "it": ("https://dictionary.cambridge.org/dictionary/english/it", "pronoun", "THING_ANIMAL_SITUATION_IDEA"),
    "my": ("https://dictionary.cambridge.org/dictionary/english/my", "determiner", "SPEAKER_POSSESSION"),
    "your": ("https://dictionary.cambridge.org/dictionary/learner-english/your", "determiner", "ADDRESSEE_POSSESSION"),
    "you": ("https://dictionary.cambridge.org/dictionary/learner-english/you", "pronoun", "PERSON_OR_PEOPLE_ADDRESSED"),
    "we": ("https://dictionary.cambridge.org/us/dictionary/learner-english/we", "pronoun", "SPEAKER_PLUS_OTHER"),
}

EXPECTED_CROSSLEVEL = {
    "the": ["B1 body-part possessive use is a separate sense."],
    "this": ["A2 pronoun; C1 adverb of degree are separate POS/senses."],
    "that": ["A1 pronoun and A2 conjunction are separate POS/senses."],
    "he": ["Old-fashioned ship/country/vehicle uses are not the selected learner sense."],
    "she": ["Old-fashioned ship/country/vehicle uses are not the selected learner sense."],
    "it": ["A2 time/date/weather/distance dummy-subject; A2 IT abbreviation."],
    "my": ["Do not confuse the determiner my with possessive pronoun mine."],
    "your": ["B1 generic people-in-general use is a separate sense."],
    "you": ["A2 generic-you use; singular/plural is context-dependent."],
    "we": ["B1 generic-we use is separate; inclusive/exclusive meaning is context-dependent."],
}

FALSE_FLAGS = (
    "independently_reviewed",
    "release_approved",
    "george_headword_listening_signoffs",
    "emma_headword_listening_signoffs",
    "george_example_listening_signoffs",
    "emma_example_listening_signoffs",
    "physical_iphone_safari_signoffs",
)


def blob_sha(raw: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def load(root: Path = ROOT):
    paths = {
        "shortlist": root / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json",
        "tasks": root / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json",
        "starter": root / "draft/A1-EDITORIAL-STARTER.json",
        "oxford": root / "draft/CEFR-1000-OXFORD-A1-SECOND-TWELVE-2026-10-28.json",
        "packet": root / "draft/CEFR-1000-EVIDENCE-2026-11-30-A1-PRONOUNS-DETERMINERS-EXACT-SENSE-TRIAGE.json",
    }
    expected = {
        "shortlist": SHORTLIST_SHA,
        "tasks": TASKS_SHA,
        "starter": STARTER_SHA,
        "oxford": OXFORD_PACKET_SHA,
        "packet": PACKET_SHA,
    }
    values = {}
    for name, path in paths.items():
        raw = path.read_bytes()
        # Review tasks are an append-only queue. Preserve the historical packet SHA
        # in validate(), but check the current referenced rows field-by-field below.
        if name != "tasks" and blob_sha(raw) != expected[name]:
            raise ValueError(f"{name} blob SHA mismatch; immutable source changed without auditor re-pin")
        values[name] = json.loads(raw)
    return values["packet"], values["shortlist"], values["tasks"], values["starter"], values["oxford"]


def validate(packet, shortlist, tasks, starter, oxford_packet):
    errors = []

    def require(condition, message):
        if not condition:
            errors.append(message)

    require(packet.get("schema") == 1, "packet schema")
    require(packet.get("scope") == "USER_APPROVED_1000_TOTAL_A1_A2_B1_B2_C1_STAGING_ONLY", "project scope")
    require(packet.get("observed_on") == "2026-11-30", "observation date")
    require(packet.get("status") == "A1_TEN_FUNCTION_WORDS_CAMBRIDGE_EXACT_SENSE_AND_MYANMAR_TRIAGE_AUTHOR_SIDE_ONLY_HUMAN_REVIEW_REQUIRED", "author-side status")
    require(packet.get("count") == 10 and packet.get("level") == "A1", "ten A1 records")
    require(packet.get("written_by_level") == dict.fromkeys(LEVELS, 200), "written inventory totals")
    require(packet.get("independently_approved_by_level") == dict.fromkeys(LEVELS, 0), "independent approval totals")
    require(packet.get("frozen_shortlist_blob_sha") == SHORTLIST_SHA, "shortlist provenance binding")
    require(packet.get("frozen_review_tasks_blob_sha") == TASKS_SHA, "review-task provenance binding")
    require(packet.get("source_starter_blob_sha") == STARTER_SHA, "A1 starter provenance binding")
    require(packet.get("prior_oxford_a1_second_twelve_packet_blob_sha") == OXFORD_PACKET_SHA, "prior Oxford packet binding")
    limitations = packet.get("source_access_limitations", "")
    require(isinstance(limitations, str) and "HTTP 403" in limitations and "not direct" in limitations.lower() and "independent verification" in limitations.lower(), "honest publisher access limitations")
    require("Myanmar dictionary source" in limitations and "independent fluent-Myanmar review" in limitations, "Myanmar review limitation")

    entries = shortlist.get("entries", [])
    task_rows = tasks.get("tasks", [])
    require(len(entries) == 1000, "frozen shortlist must contain exactly 1000 entries")
    require(len(task_rows) == 1000, "review-task inventory must contain exactly 1000 tasks")
    expected_counts = dict.fromkeys(LEVELS, 200)
    require(Counter(e.get("level") for e in entries) == Counter(expected_counts), "frozen shortlist 200-per-level counts")
    require(Counter(t.get("level") for t in task_rows) == Counter(expected_counts), "review tasks 200-per-level counts")
    require(shortlist.get("counts_by_level") == expected_counts, "frozen declared level counts")
    require(shortlist.get("independently_approved_by_level") == dict.fromkeys(LEVELS, 0), "frozen shortlist approvals")
    require(len({e.get("word", "").casefold() for e in entries if isinstance(e.get("word"), str)}) == 1000, "frozen casefold headword uniqueness")

    entry_by_key = {(e.get("level"), e.get("word")): e for e in entries}
    task_by_id = {t.get("task_id"): t for t in task_rows if isinstance(t, dict)}
    starter_rows = starter.get("entries", [])
    oxford_by_word = {r.get("word"): r for r in oxford_packet.get("records", [])}
    records = packet.get("records")
    if not isinstance(records, list) or len(records) != 10:
        return errors + ["exactly ten research records required"]

    seen = set()
    for row in records:
        if not isinstance(row, dict):
            errors.append("non-object record")
            continue
        word = row.get("word")
        if word not in WORDS or word in seen:
            errors.append(f"unknown or duplicate headword: {word}")
            continue
        seen.add(word)
        frozen = entry_by_key.get(("A1", word))
        task = task_by_id.get(row.get("task_id"))
        if frozen is None or task is None:
            errors.append(f"{word}: missing frozen shortlist entry or canonical task")
            continue

        require(row.get("task_id") == task.get("task_id"), f"{word}: task ID binding")
        require(task.get("level") == "A1" and task.get("headword") == word, f"{word}: task level/headword binding")
        require(row.get("level") == "A1" and row.get("part_of_speech") == frozen.get("part_of_speech"), f"{word}: level/POS")
        snapshot = {
            "english_definition": frozen.get("english_definition"),
            "burmese_meaning": frozen.get("burmese_meaning"),
            "example_sentence": frozen.get("example_sentence"),
        }
        provenance = {
            "source_path": frozen.get("source_path"),
            "source_index": frozen.get("source_index"),
            "source_blob_sha": frozen.get("source_blob_sha"),
        }
        require(row.get("shortlist_snapshot") == snapshot, f"{word}: frozen bilingual/example snapshot")
        require(row.get("shortlist_provenance") == provenance, f"{word}: source provenance")
        index = frozen.get("source_index")
        require(
            frozen.get("source_path") == "draft/A1-EDITORIAL-STARTER.json"
            and frozen.get("source_blob_sha") == STARTER_SHA
            and isinstance(index, int) and 0 <= index < len(starter_rows),
            f"{word}: starter provenance index",
        )
        if isinstance(index, int) and 0 <= index < len(starter_rows):
            original = starter_rows[index]
            require(
                all(original.get(k) == frozen.get(k) for k in (
                    "word", "level", "part_of_speech", "english_definition",
                    "burmese_meaning", "example_sentence"
                )),
                f"{word}: starter row no longer matches frozen shortlist",
            )
        require(row.get("source_starter_row_matches_frozen_shortlist") is True, f"{word}: recorded starter match")
        require(frozen.get("editorial_hold") is True and frozen.get("release_approved") is False, f"{word}: frozen hold")
        require(all(frozen.get(k) is False for k in (
            "reviewed_english", "reviewed_burmese", "reviewed_example",
            "reviewed_level", "reviewed_pronunciation"
        )), f"{word}: frozen review flags must remain false")

        ox = row.get("oxford_word_pos_source")
        page, line, excerpt = OXFORD[word]
        require(isinstance(ox, dict), f"{word}: Oxford source record")
        if isinstance(ox, dict):
            require(ox.get("publisher") == "Oxford University Press", f"{word}: Oxford publisher")
            require(ox.get("url") == "https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/The_Oxford_3000_by_CEFR_level.pdf", f"{word}: Oxford URL")
            require(ox.get("observed_on") == "2026-11-30" and ox.get("pdf_page") == page and ox.get("web_extraction_line") == line, f"{word}: Oxford page/line/date")
            require(ox.get("source_excerpt") == excerpt and ox.get("source_cefr_level") == "A1", f"{word}: Oxford excerpt/level")
            require(ox.get("evidence_scope") == "DIRECT_PUBLISHER_WORD_POS_LIST_ONLY_NOT_EXACT_SENSE", f"{word}: Oxford scope")
            require(ox.get("access") == "DIRECT_PDF_OPENED_WEB_TEXT_AVAILABLE", f"{word}: Oxford access")

        cb = row.get("cambridge_exact_sense_source")
        url, pos, sense = CAMBRIDGE[word]
        require(isinstance(cb, dict), f"{word}: Cambridge source record")
        if isinstance(cb, dict):
            require(cb.get("publisher") == "Cambridge University Press & Assessment", f"{word}: Cambridge publisher")
            require(cb.get("url") == url and urlparse(url).scheme == "https" and urlparse(url).netloc == "dictionary.cambridge.org", f"{word}: Cambridge exact URL")
            require(cb.get("observed_on") == "2026-11-30", f"{word}: Cambridge observation date")
            require(cb.get("part_of_speech") == pos and cb.get("selected_sense") == sense and cb.get("cefr_label") == "A1", f"{word}: Cambridge exact-sense CEFR binding")
            require(cb.get("evidence_scope") == "PUBLISHER_SEARCH_INDEXED_EXACT_SENSE_RESEARCH_LEAD_NOT_DIRECT_PAGE_VERIFICATION", f"{word}: Cambridge scope")
            require(cb.get("access") == "SEARCH_RESULT_VISIBLE_DIRECT_OPEN_HTTP_403", f"{word}: Cambridge access honesty")
            require(cb.get("independent_verification") is False, f"{word}: no independent verification claim")

        require(row.get("cross_level_and_pos_risk") == EXPECTED_CROSSLEVEL[word], f"{word}: cross-level risk")
        en = row.get("english_editorial_triage")
        my = row.get("burmese_editorial_triage")
        require(isinstance(en, dict) and bool(en.get("candidate_definition_unapproved")) and bool(en.get("finding")) and bool(en.get("original_example_assessment")), f"{word}: English/example triage")
        require(isinstance(my, dict) and bool(my.get("candidate_gloss_unapproved")) and bool(my.get("finding")) and my.get("fluent_myanmar_independent_review_required") is True, f"{word}: Myanmar triage")
        wn = row.get("wordnet_and_named_entity_provenance")
        require(isinstance(wn, dict) and wn.get("wordnet_version") is None and wn.get("wordnet_synset_id") is None and wn.get("wordnet_derived_cefr") is False, f"{word}: WordNet cannot establish CEFR")
        require(isinstance(wn, dict) and "NOT_PERFORMED_PROJECT_WIDE" in str(wn.get("named_entity_sense_review")), f"{word}: named-entity audit limitation")
        require(row.get("editorial_hold") is True and row.get("independently_reviewed") is False and row.get("release_approved") is False, f"{word}: author-side hold flags")
        require(all(row.get(flag) == 0 for flag in FALSE_FLAGS if flag not in ("independently_reviewed", "release_approved")), f"{word}: zero audio/device signoffs")
        require(isinstance(row.get("reviewer_task"), str) and "independent human reviewer" in row.get("reviewer_task", "").lower(), f"{word}: genuine human review requirement")

    require(seen == set(WORDS), "missing required A1 headwords")
    require("Research-only" in str(packet.get("release_effect")), "research-only release effect")

    # The eight entries already present in the earlier Oxford second-twelve packet
    # must remain bound to that historical packet; the two additions are you/we.
    for word in ("the", "this", "that", "he", "she", "it", "my", "your"):
        prior = oxford_by_word.get(word)
        require(isinstance(prior, dict) and prior.get("editorial_hold") is True
                and prior.get("independently_reviewed") is False
                and prior.get("release_approved") is False,
                f"{word}: prior Oxford packet must remain held")
    return errors


def main() -> int:
    try:
        packet, shortlist, tasks, starter, oxford_packet = load()
        errors = validate(packet, shortlist, tasks, starter, oxford_packet)
        if errors:
            for error in errors:
                print("FAIL:", error)
            print(f"BLOCKED: {len(errors)} research-packet integrity error(s); no approval inferred")
            return 1
        print("PASS: ten A1 exact-sense research records bind to frozen shortlist/tasks/starter provenance.")
        print("PASS: Oxford A1 word/POS and Cambridge indexed A1 exact-sense evidence are source-bound; cross-level risks are retained.")
        print("PASS: English, Myanmar and original-example triage is present; independent review remains false.")
        print("RESEARCH ONLY: 10 editorial holds; 0 independent approvals; 0 George/Emma listening and 0 physical iPhone signoffs.")
        print("READ-ONLY: no shortlist, review task, reviewer, audio, device, hosting, production or release field changed.")
        return 0
    except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as exc:
        print(f"BLOCKED: unable to audit A1 pronoun/determiner packet: {exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
