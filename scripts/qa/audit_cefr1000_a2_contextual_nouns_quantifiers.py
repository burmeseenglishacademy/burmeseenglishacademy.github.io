#!/usr/bin/env python3
"""Fail-closed provenance audit for the 2026-12-02 A2 contextual noun/quantifier tranche.

Author-side integrity only. This script never evaluates or grants independent
linguistic approval and never edits the shortlist or canonical review tasks.
"""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[2]
DRAFT = ROOT / "draft"
SHORTLIST_PATH = DRAFT / "CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH = DRAFT / "CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
PACKET_PATH = DRAFT / "CEFR-1000-EVIDENCE-2026-12-02-A2-CONTEXTUAL-NOUNS-AND-QUANTIFIERS-TRIAGE.json"
SHORTLIST_SHA = "475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA = "2a4a098a23910ebdf56d1507fe69e5d822848477"  # packet-era task snapshot
CURRENT_TASKS_SHA = "b69eb17ce4bef363c774024439c2e2f928e68500"
PACKET_SHA = "c3d0f103f5a2e73ba56412666a258060ce14b1b8"
DATE = "2026-12-02"

EXPECTED = {
    "group": ("CEFR1000-A2-0212", "noun", "CURRENT_A2_ENTRY_MATCHES_CAMBRIDGE_A1_GROUP_NOUN_SENSE; OXFORD_A1_NOUN_CORROBORATES_HEADWORD_POS", {"cambridge": {("A1", "noun")}, "oxford": {("A1", "noun")}}),
    "public": ("CEFR1000-A2-0213", "noun", "CURRENT_A2_ENTRY_AND_EXAMPLE_MATCH_CAMBRIDGE_B1_THE_PUBLIC_NOUN_SENSE", {"cambridge": {("B1", "noun")}, "oxford": set()}),
    "system": ("CEFR1000-A2-0214", "noun", "CURRENT_EXAMPLE_SELECTS_CAMBRIDGE_B1_EQUIPMENT_SYSTEM_SENSE; CAMBRIDGE_B2_METHOD_SENSE_IS_DISTINCT", {"cambridge": {("B1", "noun"), ("B2", "noun"), ("C2", "noun")}, "oxford": set()}),
    "case": ("CEFR1000-A2-0215", "noun", "CURRENT_A2_ENTRY_AND_EXAMPLE_MATCH_CAMBRIDGE_B1_SITUATION_SENSE; CAMBRIDGE_A2_CONTAINER_AND_BAG_SENSES_ARE_DIFFERENT", {"cambridge": {("A2", "noun"), ("B1", "noun"), ("B2", "noun")}, "oxford": {("A2", "noun")}}),
    "person": ("CEFR1000-A2-0216", "noun", "CURRENT_A2_ENTRY_AND_EXAMPLE_MATCH_CAMBRIDGE_A1_HUMAN_BEING_SENSE; OXFORD_A1_NOUN_CORROBORATES", {"cambridge": {("A1", "noun")}, "oxford": {("A1", "noun")}}),
    "enough": ("CEFR1000-A2-0218", "determiner", "CAMBRIDGE_A2_NECESSARY_QUANTIFIER_SENSE; OXFORD_LISTS_ENOUGH_DETERMINER_A1_AND_ADVERB_A2; POS_TAXONOMY_REQUIRES_ADJUDICATION", {"cambridge": {("A2", "pronoun/quantifier"), ("B2", "pronoun/quantifier")}, "oxford": {("A1", "determiner"), ("A1", "pronoun"), ("A2", "adverb")}}),
    "support": ("CEFR1000-A2-0219", "verb", "CURRENT_A2_ENTRY_AND_EXAMPLE_MATCH_CAMBRIDGE_B1_HELP_VERB_SENSE; OXFORD_WORDLIST_A2_VERB_HEADWORD_POS_LEAD_CONFLICTS", {"cambridge": {("B1", "verb"), ("B2", "verb")}, "oxford": {("A2", "verb")}}),
    "power": ("CEFR1000-A2-0220", "noun", "CURRENT_DEFINITION_SELECTS_CAMBRIDGE_B2_CONTROL_SENSE_BUT_EXAMPLE_SELECTS_OFFICIAL_RIGHT_SENSE_WITH_NO_EXPLICIT_CEFR_LABEL_IN_EXTRACT", {"cambridge": {("B1", "noun"), ("B2", "noun"), ("C1", "noun")}, "oxford": set()}),
}
EXPECTED_RELATED_POS = {
    "group": {("verb", "C1")},
    "public": {("adjective", "B2")},
    "person": {("multiword phrase", "B2")},
    "enough": {("adverb", "A2")},
}
SNAPSHOT_FIELDS = (
    "english_definition", "burmese_meaning", "example_sentence", "source_path",
    "source_index", "editorial_hold", "reviewed_english", "reviewed_burmese",
    "reviewed_example", "reviewed_level", "reviewed_pronunciation", "release_approved",
)
REVIEW_FIELDS = (
    "english_definition_review", "myanmar_meaning_review", "original_example_review",
    "exact_sense_cefr_review", "pronunciation_review", "named_entity_review",
    "legacy_wordnet_provenance_review", "cross_level_conflict_review",
    "unsubstantiated_cefr_risk_review",
)

def git_blob_sha(path: Path) -> str:
    data = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))

def validate_data(shortlist: dict, tasks_data: dict, packet: dict) -> list[str]:
    errors: list[str] = []
    entries = shortlist.get("entries", [])
    tasks = tasks_data.get("tasks", [])
    levels = ("A1", "A2", "B1", "B2", "C1")
    if len(entries) != 1000:
        errors.append("shortlist must contain exactly 1000 entries")
    if len(tasks) != 1000:
        errors.append("review-task inventory must contain exactly 1000 tasks")
    entry_counts = {level: sum(e.get("level") == level for e in entries if isinstance(e, dict)) for level in levels}
    task_counts = {level: sum(t.get("level") == level for t in tasks if isinstance(t, dict)) for level in levels}
    if entry_counts != {level: 200 for level in levels}:
        errors.append("shortlist must retain exactly 200 entries per level")
    if task_counts != {level: 200 for level in levels}:
        errors.append("review tasks must retain exactly 200 tasks per level")
    words = [str(e.get("word", "")).casefold() for e in entries if isinstance(e, dict)]
    if len(words) != 1000 or len(set(words)) != 1000:
        errors.append("shortlist headwords must remain globally unique")
    task_by_id = {t.get("task_id"): t for t in tasks if isinstance(t, dict)}
    if len(task_by_id) != 1000:
        errors.append("review task IDs must remain unique")
    if packet.get("project_scope") != "USER_APPROVED_1000_TOTAL_A1_C1_NOT_SUPERSEDED_5000":
        errors.append("project scope must remain the approved 1000-word A1-C1 scope")
    if packet.get("status") != "AUTHOR_SIDE_RESEARCH_ONLY_NOT_INDEPENDENT_REVIEW_OR_APPROVAL":
        errors.append("packet must remain author-side research only")
    if packet.get("observed_on") != DATE:
        errors.append("observation date mismatch")
    if packet.get("shortlist_blob_sha") != SHORTLIST_SHA or packet.get("review_tasks_blob_sha") != TASKS_SHA:
        errors.append("frozen shortlist/review-task blob SHA mismatch")
    if "canonical review-task file is byte-identical" not in packet.get("review_task_linkage_note", ""):
        errors.append("canonical review-task immutability must be disclosed")
    expected_counts = {level: 200 for level in levels}
    if packet.get("counts_by_level") != expected_counts:
        errors.append("packet counts must remain 200 per level")
    if packet.get("independently_approved_by_level") != {level: 0 for level in levels}:
        errors.append("packet must not claim any independent approvals")

    by_key = {(e.get("level"), str(e.get("word", "")).casefold(), e.get("part_of_speech")): e
              for e in entries if isinstance(e, dict)}
    records = packet.get("records", [])
    if not isinstance(records, list) or len(records) != len(EXPECTED):
        errors.append("exactly eight A2 research records are required")
        records = records if isinstance(records, list) else []
    seen: set[str] = set()
    for record in records:
        if not isinstance(record, dict):
            errors.append("malformed research record")
            continue
        word = record.get("headword")
        if word not in EXPECTED or word in seen:
            errors.append(f"unexpected or duplicate headword: {word!r}")
            continue
        seen.add(word)
        task_id, pos, assessment, expected_sources = EXPECTED[word]
        if record.get("task_id") != task_id or record.get("level") != "A2" or record.get("part_of_speech") != pos:
            errors.append(f"task/level/POS mismatch for {word}")
        if record.get("candidate_level_assessment") != assessment:
            errors.append(f"candidate assessment mismatch for {word}")
        frozen = by_key.get(("A2", word, pos))
        snapshot = record.get("frozen_shortlist", {})
        if not frozen:
            errors.append(f"shortlist row missing for {word}")
        else:
            for field in SNAPSHOT_FIELDS:
                if snapshot.get(field) != frozen.get(field):
                    errors.append(f"frozen shortlist mismatch {word}:{field}")
            if frozen.get("editorial_hold") is not True or frozen.get("release_approved") is not False:
                errors.append(f"editorial hold must remain for {word}")
            for field in ("reviewed_english", "reviewed_burmese", "reviewed_example", "reviewed_level", "reviewed_pronunciation"):
                if frozen.get(field) is not False:
                    errors.append(f"{field} must remain false for {word}")
        task = task_by_id.get(task_id)
        task_state = record.get("task_state", {})
        if not task or task.get("level") != "A2" or task.get("headword") != word or task.get("part_of_speech") != pos:
            errors.append(f"review task linkage mismatch for {word}")
        else:
            if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False:
                errors.append(f"canonical task must remain pending/unapproved for {word}")
            if task.get("reviewer_assigned") is not None or task.get("reviewer_identity") is not None or task.get("reviewer_signed_at") is not None:
                errors.append(f"reviewer assignment/identity/signature must remain absent for {word}")
            if task.get("source_evidence_urls") != [] or task.get("source_observed_on") is not None:
                errors.append(f"canonical task evidence fields unexpectedly changed for {word}")
            for field in REVIEW_FIELDS:
                if task.get(field) != "PENDING":
                    errors.append(f"{field} must remain PENDING for {word}")
        if task_state.get("review_status") != "PENDING_INDEPENDENT_REVIEW" or task_state.get("approval") is not False:
            errors.append(f"packet task state must remain pending for {word}")
        if task_state.get("reviewer_identity") is not None or task_state.get("reviewer_signed_at") is not None:
            errors.append(f"packet reviewer identity/signature must remain absent for {word}")
        for field in ("myanmar_editorial_note", "proposed_myanmar_example_translation", "example_grammar_note"):
            if not record.get(field):
                errors.append(f"{field} missing for {word}")
        risks = record.get("cross_level_and_sense_risks", [])
        if not isinstance(risks, list) or len(risks) < 2:
            errors.append(f"cross-level/sense risk notes missing for {word}")
        related = record.get("related_pos_uses", [])
        related_pairs = {(x.get("part_of_speech"), x.get("cefr_label")) for x in related if isinstance(x, dict)}
        if related_pairs != EXPECTED_RELATED_POS.get(word, set()):
            errors.append(f"separate-POS/phrase uses mismatch for {word}: {related_pairs}")
        if any(x.get("part_of_speech") == pos for x in related if isinstance(x, dict)):
            errors.append(f"related POS evidence must not be merged into the selected {pos} sense for {word}")

        observations = record.get("source_observations", [])
        if not isinstance(observations, list) or not observations:
            errors.append(f"source observations missing for {word}")
            continue
        pairs_by_publisher: dict[str, set[tuple[str, str]]] = {"cambridge": set(), "oxford": set()}
        for observation in observations:
            if not isinstance(observation, dict):
                errors.append(f"malformed source observation for {word}")
                continue
            url = urlparse(observation.get("source_url", ""))
            publisher = observation.get("publisher")
            if url.scheme != "https":
                errors.append(f"source URL must use HTTPS for {word}")
            if publisher == "Cambridge University Press":
                if url.hostname != "dictionary.cambridge.org" or url.path.rstrip("/").split("/")[-1] != word:
                    errors.append(f"Cambridge URL host/headword mismatch for {word}")
                if observation.get("direct_page_access") != "HTTP_403_CONFIRMED":
                    errors.append(f"Cambridge HTTP 403 limitation must remain explicit for {word}")
                if observation.get("label_scope") != "PUBLISHER_EXACT_SENSE_CEFR_LABELS":
                    errors.append(f"Cambridge exact-sense label scope mismatch for {word}")
                pairs_by_publisher["cambridge"].update((x.get("cefr_label"), x.get("part_of_speech")) for x in observation.get("sense_level_observations", []) if x.get("cefr_label") and x.get("part_of_speech"))
            elif publisher == "Oxford University Press":
                if url.hostname != "www.oxfordlearnersdictionaries.com" or "wordlists/oxford3000-5000" not in url.path:
                    errors.append(f"Oxford word-list URL mismatch for {word}")
                if observation.get("direct_page_access") != "NOT_OPENED_SEARCH_RESULT_VISIBLE":
                    errors.append(f"Oxford direct-access limitation must remain explicit for {word}")
                if observation.get("label_scope") != "HEADWORD_POS_WORDLIST_LEVEL_ONLY_NOT_EXACT_SENSE":
                    errors.append(f"Oxford headword/POS-only label scope mismatch for {word}")
                pairs_by_publisher["oxford"].update((x.get("cefr_label"), x.get("part_of_speech")) for x in observation.get("sense_level_observations", []) if x.get("cefr_label") and x.get("part_of_speech"))
            else:
                errors.append(f"unrecognised publisher for {word}")
            if observation.get("observed_on") != DATE or observation.get("independent_review") is not False:
                errors.append(f"source date/review boundary mismatch for {word}")
            if observation.get("capture_method") != "PUBLISHER_OWNED_SEARCH_RESULT_EXTRACT":
                errors.append(f"publisher search-extract provenance missing for {word}")
            if not observation.get("search_extract") or not observation.get("sense_level_observations"):
                errors.append(f"source extract or sense/POS labels missing for {word}")
        for publisher, expected_labels in expected_sources.items():
            if pairs_by_publisher[publisher] != expected_labels:
                errors.append(f"{publisher} CEFR/POS pair mismatch for {word}: {pairs_by_publisher[publisher]}")

        if record.get("independent_review_status") != "NOT_REVIEWED" or record.get("independent_reviewer") is not None:
            errors.append(f"independent review must not be claimed for {word}")
        if record.get("independent_signoff") is not False or record.get("release_approval") is not False:
            errors.append(f"independent signoff/approval must remain false for {word}")
    if seen != set(EXPECTED):
        errors.append("packet does not cover the exact eight expected headwords")

    limitations = packet.get("source_access_limitations", {})
    if "HTTP 403" not in limitations.get("cambridge", ""):
        errors.append("Cambridge HTTP 403 access limitation must be explicit")
    if "not directly opened" not in limitations.get("oxford", ""):
        errors.append("Oxford search-result-only limitation must be explicit")
    if packet.get("historical_wordnet", {}).get("status") != "UNRESOLVED" or packet.get("historical_wordnet", {}).get("synset_mapping_performed") is not False:
        errors.append("historical WordNet provenance must remain unresolved")
    if packet.get("named_entity_screen", {}).get("status") != "NOT_A_COMPREHENSIVE_MANUAL_SCREEN":
        errors.append("named-entity screening must not be overstated")
    expected_boundary = {
        "editorial_hold": True, "independent_approvals": 0, "shortlist_modified": False,
        "review_tasks_review_fields_modified": False, "audio_generated": False,
        "audio_listened": False, "physical_iphone_safari_review": False,
        "production_deployment": False,
    }
    if packet.get("release_boundary") != expected_boundary:
        errors.append("release boundary must remain fully blocked")
    return errors

def main() -> int:
    for path, expected in ((SHORTLIST_PATH, SHORTLIST_SHA), (TASKS_PATH, CURRENT_TASKS_SHA), (PACKET_PATH, PACKET_SHA)):
        if not path.exists() or git_blob_sha(path) != expected:
            print(f"FAIL: frozen blob SHA mismatch: {path.relative_to(ROOT)}")
            return 1
    errors = validate_data(load(SHORTLIST_PATH), load(TASKS_PATH), load(PACKET_PATH))
    if errors:
        print("FAIL: A2 contextual noun/quantifier source audit")
        for error in errors:
            print(" - " + error)
        return 1
    print("PASS: eight A2 publisher-source records, exact task linkage, frozen bilingual snapshots and pending approval boundary")
    print("NOT independent review; NOT release approval.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
