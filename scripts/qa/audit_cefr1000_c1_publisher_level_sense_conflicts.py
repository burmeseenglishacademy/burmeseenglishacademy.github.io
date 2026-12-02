#!/usr/bin/env python3
"""Fail-closed author-side source and no-approval audit for the C1 publisher-conflict tranche."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[2]
SHORTLIST_PATH = ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH = ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
PACKET_PATH = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-03-C1-PUBLISHER-LEVEL-AND-SENSE-CONFLICTS-TRIAGE.json"
SOURCE_PATH = ROOT / "draft/A2-C1-EDITORIAL-STARTER.json"
SHORTLIST_SHA = "475e68ae17ab97bd937e73e5ce4794e0dcd76551"
TASKS_SHA = "b69eb17ce4bef363c774024439c2e2f928e68500"
PACKET_SHA = "2990e8fc7dd9b6ddd6cb0eb209ba5b852547e7d3"
SOURCE_SHA = "b04dd85db5cfae131c25aa4c73109778991b6fdc"
DATE = "2026-12-03"
PACKET_REL = "draft/CEFR-1000-EVIDENCE-2026-12-03-C1-PUBLISHER-LEVEL-AND-SENSE-CONFLICTS-TRIAGE.json"
OXFORD_URL = "https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/The_Oxford_5000.pdf"
EXPECTED = {
    "consistently": "CEFR1000-C1-0806",
    "conversion": "CEFR1000-C1-0807",
    "exclusively": "CEFR1000-C1-0810",
    "naval": "CEFR1000-C1-0814",
    "neutral": "CEFR1000-C1-0815",
    "popularity": "CEFR1000-C1-0816",
    "suspension": "CEFR1000-C1-0820",
    "charter": "CEFR1000-C1-0828",
    "invasion": "CEFR1000-C1-0835",
    "syndrome": "CEFR1000-C1-0848",
    "continuous": "CEFR1000-C1-0849",
    "evaluation": "CEFR1000-C1-0850",
    "imperial": "CEFR1000-C1-0851",
    "vulnerable": "CEFR1000-C1-0854",
    "precisely": "CEFR1000-C1-0857",
    "diagnosis": "CEFR1000-C1-0858",
    "transformation": "CEFR1000-C1-0859",
}
CAMBRIDGE_LABELS = {
    "consistently": "C2", "conversion": "C2", "exclusively": "C1",
    "naval": "C2", "neutral": "C1", "popularity": "B2",
    "suspension": None, "charter": None, "invasion": "B2",
    "syndrome": None, "continuous": "B2", "evaluation": "C1",
    "imperial": None, "vulnerable": "C2", "precisely": "B2",
    "diagnosis": None, "transformation": "C1",
}
OXFORD_LABELS = {
    "consistently": "B2", "conversion": "C1", "exclusively": "C1",
    "naval": "C1", "neutral": "B2", "popularity": None,
    "suspension": "C1", "charter": "C1", "invasion": "B2",
    "syndrome": "C1", "continuous": None, "evaluation": "B2",
    "imperial": None, "vulnerable": "C1", "precisely": "B2",
    "diagnosis": "C1", "transformation": "C1",
}
OXFORD_LINES = {
    "consistently": (388, 388), "conversion": (416, 416),
    "exclusively": (715, 716), "naval": (1229, 1229),
    "neutral": (1239, 1239), "popularity": None,
    "suspension": (1812, 1814), "charter": (278, 278),
    "invasion": (1025, 1026), "syndrome": (1823, 1824),
    "continuous": None, "evaluation": (700, 700),
    "imperial": None, "vulnerable": (1996, 1998),
    "precisely": (1385, 1387), "diagnosis": (547, 549),
    "transformation": (1904, 1904),
}
UNRESOLVED = {
    "consistently", "conversion", "naval", "neutral", "popularity",
    "invasion", "continuous", "evaluation", "vulnerable", "precisely",
}
BROAD_ALIGNMENT = {"exclusively", "transformation"}
REVIEW_FIELDS = (
    "english_definition_review", "myanmar_meaning_review", "original_example_review",
    "exact_sense_cefr_review", "pronunciation_review", "named_entity_review",
    "legacy_wordnet_provenance_review", "cross_level_conflict_review",
    "unsubstantiated_cefr_risk_review",
)
REVIEW_FLAGS = (
    "reviewed_english", "reviewed_burmese", "reviewed_example",
    "reviewed_level", "reviewed_pronunciation",
)
ALLOWED_HOSTS = {"dictionary.cambridge.org", "www.oxfordlearnersdictionaries.com"}

def read_json(path: Path) -> dict:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"{path.name} must contain a JSON object")
    return value

def git_blob_sha(path: Path) -> str:
    raw = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()

def validate_data(shortlist: dict, tasks: dict, packet: dict, source: dict) -> list[str]:
    errors: list[str] = []
    if packet.get("schema") != "bea.cefr1000.publisher-level-sense-conflict-triage.v1":
        errors.append("packet schema mismatch")
    if packet.get("created_on") != DATE or packet.get("scope") != "CEFR-1000 ONLY":
        errors.append("packet date/scope mismatch")
    if packet.get("status") != "AUTHOR_SIDE_RESEARCH_LEADS_ONLY_NOT_INDEPENDENT_VERIFICATION":
        errors.append("packet must remain author-side only")
    if git_blob_sha(SHORTLIST_PATH) != SHORTLIST_SHA:
        errors.append("frozen shortlist blob SHA mismatch")
    if git_blob_sha(TASKS_PATH) != TASKS_SHA:
        errors.append("current review-task blob SHA mismatch")
    if git_blob_sha(PACKET_PATH) != PACKET_SHA:
        errors.append("packet blob SHA mismatch")
    if git_blob_sha(SOURCE_PATH) != SOURCE_SHA:
        errors.append("C1 starter source blob SHA mismatch")

    frozen = packet.get("frozen_inputs", {})
    if frozen.get("shortlist_blob_sha") != SHORTLIST_SHA:
        errors.append("packet shortlist SHA mismatch")
    if frozen.get("review_tasks_blob_sha_before_research") != "dbf5ba31fdec1d07e19dff23ca7625faec41d915":
        errors.append("pre-research task SHA mismatch")
    if frozen.get("review_tasks_blob_sha_after_research") != TASKS_SHA:
        errors.append("post-research task SHA mismatch")
    if frozen.get("source_blob_sha") != SOURCE_SHA:
        errors.append("packet source starter SHA mismatch")

    levels = ("A1", "A2", "B1", "B2", "C1")
    if len(shortlist.get("entries", [])) != 1000 or shortlist.get("scope_target") != {k: 200 for k in levels}:
        errors.append("shortlist must remain exactly 1,000 entries / 200 per level")
    counts = {level: sum(1 for row in shortlist.get("entries", []) if row.get("level") == level) for level in levels}
    if counts != {k: 200 for k in levels}:
        errors.append(f"shortlist level counts changed: {counts}")
    seen = set()
    for row in shortlist.get("entries", []):
        key = (row.get("level"), str(row.get("word", "")).casefold(), row.get("part_of_speech"))
        if key in seen:
            errors.append(f"duplicate level/headword/POS: {key}")
        seen.add(key)
        if row.get("editorial_hold") is not True or row.get("release_approved") is not False:
            errors.append("a shortlist row left editorial hold or was approved")
        if any(row.get(flag) is not False for flag in REVIEW_FLAGS):
            errors.append("a shortlist reviewed flag was promoted")
    if shortlist.get("independently_approved_by_level") != {k: 0 for k in levels}:
        errors.append("independent approvals must remain zero")

    if len(tasks.get("tasks", [])) != 1000:
        errors.append("review task inventory must remain 1,000")
    if tasks.get("source_shortlist_blob_sha") != SHORTLIST_SHA:
        errors.append("review tasks no longer point to frozen shortlist")
    task_by_id = {row.get("task_id"): row for row in tasks.get("tasks", [])}
    shortlist_rows = shortlist.get("entries", [])
    packet_records = packet.get("records", [])
    if len(packet_records) != len(EXPECTED) or {r.get("headword") for r in packet_records} != set(EXPECTED):
        errors.append("packet must contain exactly the 17 expected C1 records")
    if {r.get("task_id") for r in packet_records} != set(EXPECTED.values()):
        errors.append("packet task IDs do not match expected C1 tasks")
    update_rows = [u for u in tasks.get("author_side_evidence_updates", []) if u.get("packet_path") == PACKET_REL]
    if len(update_rows) != 1:
        errors.append("review-task file must contain one author-side evidence pointer")
    elif set(update_rows[0].get("task_ids", [])) != set(EXPECTED.values()) or update_rows[0].get("observed_on") != DATE:
        errors.append("author-side evidence pointer task IDs/date mismatch")

    computed = {
        "records": len(packet_records),
        "cambridge_selected_exact_sense_cefr_labels": sum(1 for r in packet_records if r.get("source_observations", [{}])[0].get("cefr_label") is not None),
        "cambridge_unlabelled_selected_senses": sum(1 for r in packet_records if r.get("source_observations", [{}])[0].get("cefr_label") is None),
        "cambridge_below_c1_selected_sense_evidence": sum(1 for r in packet_records if r.get("source_observations", [{}])[0].get("cefr_label") in {"B2", "B1", "A2", "A1"}),
        "cambridge_above_c1_selected_sense_evidence": sum(1 for r in packet_records if r.get("source_observations", [{}])[0].get("cefr_label") == "C2"),
        "oxford_c1_headword_pos_markers": sum(1 for r in packet_records if len(r.get("source_observations", [])) > 1 and r["source_observations"][1].get("cefr_label") == "C1"),
        "oxford_b2_headword_pos_markers": sum(1 for r in packet_records if len(r.get("source_observations", [])) > 1 and r["source_observations"][1].get("cefr_label") == "B2"),
        "oxford_pdf_text_nonmatches": sum(1 for r in packet_records if len(r.get("source_observations", [])) > 1 and r["source_observations"][1].get("cefr_label") is None),
        "publisher_conflict_or_unsubstantiated_c1_risks": sum(1 for r in packet_records if not r.get("candidate_level_assessment", "").startswith("BROAD_PUBLISHER_ALIGNMENT_ONLY")),
        "broad_publisher_alignments_not_approvals": sum(1 for r in packet_records if r.get("candidate_level_assessment", "").startswith("BROAD_PUBLISHER_ALIGNMENT_ONLY")),
        "independent_approvals": 0,
    }
    if packet.get("counts") != computed:
        errors.append(f"packet counts mismatch: expected {computed}, got {packet.get('counts')}")

    records_by_word = {r.get("headword"): r for r in packet_records}
    for word, task_id in EXPECTED.items():
        row = records_by_word.get(word)
        task = task_by_id.get(task_id)
        source = row.get("shortlist_source", {}) if row else {}
        canonical = next((candidate for candidate in shortlist_rows
            if candidate.get("level") == "C1"
            and candidate.get("word") == word
            and candidate.get("part_of_speech") == (row.get("part_of_speech") if row else None)
            and candidate.get("source_path") == source.get("source_path")
            and candidate.get("source_index") == source.get("source_index")
            and candidate.get("source_blob_sha") == source.get("source_blob_sha")), None)
        if row is None or task is None or canonical is None:
            errors.append(f"{word}: packet/task/shortlist row missing")
            continue
        if task.get("headword") != word or task.get("level") != "C1":
            errors.append(f"{word}: task identity mismatch")
        if row.get("task_id") != task_id or row.get("level") != "C1":
            errors.append(f"{word}: packet task identity mismatch")
        if row.get("part_of_speech") != canonical.get("part_of_speech"):
            errors.append(f"{word}: part of speech mismatch")
        source = row.get("shortlist_source", {})
        if source.get("source_path") != canonical.get("source_path") or source.get("source_index") != canonical.get("source_index") or source.get("source_blob_sha") != SOURCE_SHA:
            errors.append(f"{word}: source lineage mismatch")
        snapshot = {
            "english_definition": canonical.get("english_definition"),
            "burmese_meaning": canonical.get("burmese_meaning"),
            "example_sentence": canonical.get("example_sentence"),
        }
        if row.get("shortlist_snapshot") != snapshot:
            errors.append(f"{word}: frozen bilingual/example snapshot mismatch")
        if row.get("independent_signoff") is not False or row.get("status") != "AUTHOR_SIDE_OBSERVATION_NOT_REVIEWED":
            errors.append(f"{word}: packet cannot claim independent signoff/review")
        old = row.get("task_snapshot_before_research", {})
        if old.get("source_evidence_urls") != [] or old.get("source_observed_on") is not None:
            errors.append(f"{word}: prior task evidence snapshot unexpectedly changed")
        if task.get("source_observed_on") != DATE:
            errors.append(f"{word}: task observation date mismatch")
        expected_urls = {
            f"https://dictionary.cambridge.org/dictionary/english/{word}",
            OXFORD_URL,
        }
        if not expected_urls.issubset(set(task.get("source_evidence_urls", []))):
            errors.append(f"{word}: task source URL leads missing")
        if task.get("review_status") != "PENDING_INDEPENDENT_REVIEW" or task.get("approval") is not False:
            errors.append(f"{word}: task review status/approval changed")
        if any(task.get(field) != "PENDING" for field in REVIEW_FIELDS):
            errors.append(f"{word}: a review dimension left PENDING")
        if any(task.get(field) is not None for field in ("reviewer_assigned", "reviewer_identity", "reviewer_signed_at")):
            errors.append(f"{word}: reviewer identity/signature was fabricated")

        observations = row.get("source_observations", [])
        if len(observations) != 2:
            errors.append(f"{word}: exactly two publisher observations are required")
            continue
        cam, ox = observations
        if cam.get("publisher") != "Cambridge University Press" or cam.get("source_url") != f"https://dictionary.cambridge.org/dictionary/english/{word}":
            errors.append(f"{word}: Cambridge source identity/URL mismatch")
        if cam.get("observed_on") != DATE or cam.get("retrieval_ref") in (None, "") or cam.get("independent_review") is not False:
            errors.append(f"{word}: Cambridge provenance/independence boundary invalid")
        if cam.get("direct_page_access") != "NOT_CONFIRMED_DIRECT_PAGE_OPEN":
            errors.append(f"{word}: Cambridge direct page access overclaimed")
        if cam.get("cefr_label") != CAMBRIDGE_LABELS[word]:
            errors.append(f"{word}: Cambridge selected-sense label mismatch")
        expected_scope = "EXACT_SENSE_CEFR" if CAMBRIDGE_LABELS[word] else "NO_EXPLICIT_CEFR_LABEL_IN_CAPTURE"
        if cam.get("label_scope") != expected_scope or cam.get("sense_role") != "SELECTED_SENSE":
            errors.append(f"{word}: Cambridge label scope/sense role mismatch")
        if not cam.get("exact_sense_summary") or not cam.get("search_extract"):
            errors.append(f"{word}: Cambridge exact-sense summary missing")

        if ox.get("publisher") != "Oxford University Press" or ox.get("source_url") != OXFORD_URL:
            errors.append(f"{word}: Oxford source identity/URL mismatch")
        if ox.get("observed_on") != DATE or ox.get("retrieval_ref") in (None, "") or ox.get("independent_review") is not False:
            errors.append(f"{word}: Oxford provenance/independence boundary invalid")
        if ox.get("direct_page_access") != "CONFIRMED_DIRECT_PDF_OPEN" or ox.get("pdf_open_ref") != "turn147964view0":
            errors.append(f"{word}: Oxford PDF direct-open provenance mismatch")
        if ox.get("cefr_label") != OXFORD_LABELS[word] or ox.get("pdf_line_range") != (list(OXFORD_LINES[word]) if OXFORD_LINES[word] else None):
            errors.append(f"{word}: Oxford label or PDF line range mismatch")
        expected_ox_scope = "HEADWORD_POS_ONLY" if OXFORD_LABELS[word] else "NO_MATCH_IN_SEARCHED_PDF_TEXT"
        if ox.get("label_scope") != expected_ox_scope or ox.get("sense_role") != "HEADWORD_POS_EVIDENCE_NOT_SELECTED_SENSE":
            errors.append(f"{word}: Oxford evidence cannot be promoted to exact-sense evidence")
        if ox.get("label_scope") == "NO_MATCH_IN_SEARCHED_PDF_TEXT" and "not" not in ox.get("exact_sense_summary", "").lower():
            errors.append(f"{word}: Oxford PDF non-match limitation missing")

        triage = row.get("editorial_triage", {})
        if not all(triage.get(field) for field in ("myanmar_meaning", "example_grammar", "named_entity_homonym_risk", "historical_wordnet_risk")):
            errors.append(f"{word}: bilingual/example/legacy-risk triage incomplete")
        if triage.get("independent_review_required") is not True:
            errors.append(f"{word}: independent review requirement missing")

    unresolved = {w for item in packet.get("source_conflicts", []) for w in item.get("headwords", [])}
    if unresolved != UNRESOLVED:
        errors.append("unresolved conflict set mismatch")
    if {w for w,r in records_by_word.items() if r.get("candidate_level_assessment", "").startswith("BROAD_PUBLISHER_ALIGNMENT_ONLY")} != BROAD_ALIGNMENT:
        errors.append("broad alignment set mismatch")
    if packet.get("historical_wordnet_context", {}).get("status") != "NOT_RECOVERED" or packet.get("historical_wordnet_context", {}).get("mapping_claimed") is not False:
        errors.append("historical WordNet non-claim missing")
    ner = packet.get("named_entity_screening", {})
    if ner.get("status") != "SURFACE_ONLY_NOT_EXHAUSTIVE" or ner.get("exhaustive_clearance") is not False:
        errors.append("named-entity clearance cannot be fabricated")
    limitations = packet.get("limitations", [])
    required = (
        "Historical WordNet release/synset mapping and original shortlist lineage are not recovered.",
        "Named-entity and homonym screening is surface-level only, not exhaustive.",
        "No independent human review, fluent Myanmar signoff, original-example originality review, audio listening, physical iPhone Safari testing or release approval is claimed.",
    )
    if any(x not in limitations for x in required):
        errors.append("required limitation statements missing")
    if packet.get("provenance", {}).get("independent_reviewer") is not None or packet.get("provenance", {}).get("independent_signoff") is not False:
        errors.append("independent reviewer/signoff cannot be fabricated")
    if packet.get("provenance", {}).get("cambridge_direct_page_access") != "NOT_CONFIRMED_SEARCH_INDEX_ONLY":
        errors.append("Cambridge search extracts cannot be called direct page inspection")
    if packet.get("provenance", {}).get("oxford_5000_pdf_direct_access") != "CONFIRMED_DIRECT_PDF_OPEN":
        errors.append("Oxford PDF direct-open evidence missing")
    return errors

def main() -> int:
    values = (read_json(SHORTLIST_PATH), read_json(TASKS_PATH), read_json(PACKET_PATH), read_json(SOURCE_PATH))
    errors = validate_data(*values)
    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1
    print("PASS: 1,000-entry manifest remains 200 per level, deduplicated and on editorial hold.")
    print("PASS: 17 C1 author-side publisher/sense records match frozen bilingual/example snapshots.")
    print("PASS: Cambridge/Oxford provenance, label scope, dates, URLs and PDF line evidence are pinned.")
    print("PASS: all 17 review tasks remain pending, unsigned and unapproved; no independent approval was manufactured.")
    print("PASS: WordNet lineage and exhaustive named-entity clearance remain explicitly unclaimed.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
