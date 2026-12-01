#!/usr/bin/env python3
"""Fail-closed structural and release-readiness checks for the approved CEFR-1000 scope.

This program never changes review or approval fields. It only reads evidence and exits
non-zero when a structural or release gate is missing or inconsistent.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import date, datetime
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
SHORTLIST_PATH = ROOT / "draft" / "CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH = ROOT / "draft" / "CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
GATES_PATH = ROOT / "draft" / "CEFR-1000-RELEASE-GATE-EVIDENCE.json"
LEVELS = ("A1", "A2", "B1", "B2", "C1")
TARGET = 200
HEX40 = re.compile(r"^[0-9a-f]{40}$")
HEX64 = re.compile(r"^[0-9a-f]{64}$")


def read_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, dict):
        raise ValueError(f"{path.relative_to(ROOT)} must contain a JSON object")
    return value


def normalise(value: Any) -> str:
    return " ".join(str(value or "").casefold().split())


def matching_key(record: dict[str, Any]) -> tuple[Any, ...]:
    headword = record.get("headword") if "headword" in record else record.get("word")
    return (str(record.get("level")), normalise(headword), normalise(record.get("part_of_speech")),
            normalise(record.get("source_path")), record.get("source_index"),
            str(record.get("source_blob_sha", "")))


def valid_iso_datetime(value: Any) -> bool:
    if not isinstance(value, str) or not value.strip():
        return False
    try:
        datetime.fromisoformat(value.replace("Z", "+00:00"))
        return True
    except ValueError:
        return False


def valid_iso_date(value: Any) -> bool:
    if not isinstance(value, str) or not value.strip():
        return False
    try:
        date.fromisoformat(value)
        return True
    except ValueError:
        return False


def nonempty(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def load_documents() -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    shortlist = read_json(SHORTLIST_PATH)
    tasks = read_json(TASKS_PATH)
    gates = read_json(GATES_PATH)
    return shortlist, tasks, gates


def structural_errors(shortlist: dict[str, Any], task_doc: dict[str, Any],
                      level: str | None = None) -> tuple[list[str], dict[str, int]]:
    errors: list[str] = []
    entries = shortlist.get("entries")
    tasks = task_doc.get("tasks")
    if not isinstance(entries, list):
        return ["shortlist.entries must be an array"], {}
    if not isinstance(tasks, list):
        return ["tasks.tasks must be an array"], {}

    if shortlist.get("scope_target") != {key: TARGET for key in LEVELS}:
        errors.append("shortlist.scope_target must be exactly 200 for A1, A2, B1, B2 and C1")
    if task_doc.get("scope") != "CEFR-1000 ONLY":
        errors.append("review tasks must declare scope CEFR-1000 ONLY")
    if task_doc.get("source_shortlist_blob_sha") != task_doc.get("tasks", [{}])[0].get("shortlist_blob_sha"):
        errors.append("task-document shortlist SHA does not match the task records")

    selected_levels = (level,) if level else LEVELS
    counts = Counter(item.get("level") for item in entries if isinstance(item, dict))
    task_counts = Counter(item.get("level") for item in tasks if isinstance(item, dict))

    if level is None:
        if len(entries) != 1000:
            errors.append(f"shortlist must contain exactly 1,000 entries; found {len(entries)}")
        if len(tasks) != 1000:
            errors.append(f"review task file must contain exactly 1,000 tasks; found {len(tasks)}")
        for item_level in LEVELS:
            if counts[item_level] != TARGET:
                errors.append(f"{item_level}: expected exactly {TARGET} shortlist entries; found {counts[item_level]}")
            if task_counts[item_level] != TARGET:
                errors.append(f"{item_level}: expected exactly {TARGET} review tasks; found {task_counts[item_level]}")
        expected_meta = {key: TARGET for key in LEVELS}
        if shortlist.get("counts_by_level") != expected_meta:
            errors.append("shortlist.counts_by_level does not match the actual 200-per-level target")
        if task_doc.get("counts_by_level") != expected_meta:
            errors.append("tasks.counts_by_level does not match the actual 200-per-level target")
    else:
        if counts[level] != TARGET:
            errors.append(f"{level}: expected exactly {TARGET} shortlist entries; found {counts[level]}")
        if task_counts[level] != TARGET:
            errors.append(f"{level}: expected exactly {TARGET} review tasks; found {task_counts[level]}")

    selected_entries = [item for item in entries if isinstance(item, dict) and item.get("level") in selected_levels]
    selected_tasks = [item for item in tasks if isinstance(item, dict) and item.get("level") in selected_levels]

    task_ids = [item.get("task_id") for item in selected_tasks]
    if len(task_ids) != len(set(task_ids)):
        errors.append("duplicate task_id detected in selected level(s)")

    tasks_by_key: dict[tuple[Any, ...], list[dict[str, Any]]] = defaultdict(list)
    for task in selected_tasks:
        tasks_by_key[matching_key(task)].append(task)

    seen_senses: dict[tuple[str, str, str, str], str] = {}
    for entry in selected_entries:
        word = entry.get("word")
        item_level = entry.get("level")
        pos = entry.get("part_of_speech")
        definition = entry.get("english_definition")
        if not nonempty(word):
            errors.append(f"{item_level}: blank headword")
            continue
        if word != word.strip().lower():
            errors.append(f"{item_level} {word!r}: headword must be canonical lowercase")
        if not nonempty(pos):
            errors.append(f"{item_level} {word}: missing part_of_speech")
        for field in ("english_definition", "burmese_meaning", "example_sentence", "source_path"):
            if not nonempty(entry.get(field)):
                errors.append(f"{item_level} {word}: missing {field}")
        if not isinstance(entry.get("source_index"), int) or entry.get("source_index") < 0:
            errors.append(f"{item_level} {word}: invalid source_index")
        if not HEX40.fullmatch(str(entry.get("source_blob_sha", ""))):
            errors.append(f"{item_level} {word}: invalid source_blob_sha")
        for field in ("editorial_hold", "reviewed_english", "reviewed_burmese",
                      "reviewed_example", "reviewed_level", "reviewed_pronunciation",
                      "release_approved"):
            if not isinstance(entry.get(field), bool):
                errors.append(f"{item_level} {word}: {field} must be boolean")

        sense_key = (str(item_level), normalise(word), normalise(pos), normalise(definition))
        if sense_key in seen_senses:
            errors.append(f"duplicate headword/POS/sense in {item_level}: {word}")
        else:
            seen_senses[sense_key] = str(entry.get("source_path"))

        matches = tasks_by_key.get(matching_key(entry), [])
        if len(matches) != 1:
            errors.append(f"{item_level} {word}: expected exactly one matching review task; found {len(matches)}")
            continue
        task = matches[0]
        if task.get("part_of_speech") != pos:
            errors.append(f"{item_level} {word}: task part_of_speech does not match shortlist")
        if task.get("source_path") != entry.get("source_path"):
            errors.append(f"{item_level} {word}: task source_path does not match shortlist")
        if task.get("source_index") != entry.get("source_index"):
            errors.append(f"{item_level} {word}: task source_index does not match shortlist")
        if task.get("source_blob_sha") != entry.get("source_blob_sha"):
            errors.append(f"{item_level} {word}: task source_blob_sha does not match shortlist")
        if task.get("shortlist_blob_sha") != task_doc.get("source_shortlist_blob_sha"):
            errors.append(f"{item_level} {word}: task shortlist_blob_sha does not match task-document provenance")
        for field in ("english_definition_review", "myanmar_meaning_review",
                      "original_example_review", "exact_sense_cefr_review",
                      "pronunciation_review", "named_entity_review",
                      "legacy_wordnet_provenance_review", "cross_level_conflict_review",
                      "unsubstantiated_cefr_risk_review"):
            if not nonempty(task.get(field)):
                errors.append(f"{item_level} {word}: missing review dimension {field}")

    if level is None:
        # The same exact headword/POS/sense must not be silently assigned to multiple levels.
        global_senses: dict[tuple[str, str, str], str] = {}
        for entry in entries:
            if not isinstance(entry, dict):
                errors.append("non-object shortlist entry")
                continue
            key = (normalise(entry.get("word")), normalise(entry.get("part_of_speech")),
                   normalise(entry.get("english_definition")))
            prior_level = global_senses.get(key)
            if prior_level and prior_level != entry.get("level"):
                errors.append(f"identical sense duplicated across levels: {entry.get('word')} ({prior_level}/{entry.get('level')})")
            else:
                global_senses[key] = str(entry.get("level"))

        all_ids = [item.get("task_id") for item in tasks if isinstance(item, dict)]
        if len(all_ids) != len(set(all_ids)):
            errors.append("duplicate task_id detected across the 1,000 tasks")
    return errors, {key: counts[key] for key in selected_levels}


def require(condition: bool, message: str, errors: list[str]) -> None:
    if not condition:
        errors.append(message)


def release_gate_errors(shortlist: dict[str, Any], task_doc: dict[str, Any],
                        gate_doc: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    errors.extend(structural_errors(shortlist, task_doc, None)[0])
    entries = shortlist.get("entries", [])
    tasks = task_doc.get("tasks", [])
    expected = {key: TARGET for key in LEVELS}

    require(shortlist.get("independently_approved_by_level") == expected,
            "shortlist independently_approved_by_level must be 200 at every level", errors)
    require(task_doc.get("independently_approved_by_level") == expected,
            "task independently_approved_by_level must be 200 at every level", errors)

    entry_by_key = {matching_key(e): e for e in entries if isinstance(e, dict)}
    dimensions = ("english_definition_review", "myanmar_meaning_review",
                  "original_example_review", "exact_sense_cefr_review",
                  "pronunciation_review", "named_entity_review",
                  "legacy_wordnet_provenance_review", "cross_level_conflict_review",
                  "unsubstantiated_cefr_risk_review")
    for task in tasks:
        level = str(task.get("level"))
        word = str(task.get("headword"))
        key = matching_key(task)
        entry = entry_by_key.get(key)
        for field in dimensions:
            require(task.get(field) == "APPROVED",
                    f"{level} {word}: {field} is not independently APPROVED", errors)
        require(task.get("review_status") == "APPROVED",
                f"{level} {word}: review_status is not APPROVED", errors)
        require(task.get("approval") is True,
                f"{level} {word}: task approval is not true", errors)
        require(nonempty(task.get("reviewer_identity")),
                f"{level} {word}: reviewer_identity is missing", errors)
        require(valid_iso_datetime(task.get("reviewer_signed_at")),
                f"{level} {word}: reviewer_signed_at is missing or invalid", errors)
        urls = task.get("source_evidence_urls")
        require(isinstance(urls, list) and bool(urls) and all(
            isinstance(url, str) and url.startswith("https://") for url in urls),
            f"{level} {word}: source_evidence_urls are missing or invalid", errors)
        require(valid_iso_date(task.get("source_observed_on")),
                f"{level} {word}: source_observed_on is missing or invalid", errors)
        if entry:
            require(entry.get("editorial_hold") is False,
                    f"{level} {word}: editorial_hold is still true", errors)
            for field in ("reviewed_english", "reviewed_burmese", "reviewed_example",
                          "reviewed_level", "reviewed_pronunciation"):
                require(entry.get(field) is True,
                        f"{level} {word}: {field} is not true", errors)
            require(entry.get("release_approved") is True,
                    f"{level} {word}: release_approved is not true", errors)

    gates = gate_doc.get("gates", {})
    gate_names = ("independent_human_review", "british_audio_and_real_listening",
                  "browser_mobile_regression", "physical_iphone_safari",
                  "github_pages_hosting", "production_deployment",
                  "production_asset_preservation")
    for name in gate_names:
        gate = gates.get(name, {})
        require(gate.get("status") == "VERIFIED",
                f"release gate {name} is not VERIFIED", errors)

    review_gate = gates.get("independent_human_review", {})
    require(nonempty(review_gate.get("signoff_url")) and
            valid_iso_datetime(review_gate.get("signed_at")),
            "independent review gate needs dated signoff evidence", errors)
    reviewers = review_gate.get("reviewer_roster")
    require(isinstance(reviewers, list) and bool(reviewers),
            "independent review gate needs a reviewer_roster", errors)
    if isinstance(reviewers, list):
        for reviewer in reviewers:
            require(nonempty(reviewer.get("reviewer_identity")) and
                    reviewer.get("independence_attestation") is True and
                    reviewer.get("authoring_conflict") is False,
                    "reviewer roster contains missing or conflicting independence attestation", errors)

    audio = gates.get("british_audio_and_real_listening", {})
    voices = audio.get("voices", {})
    for voice_name in ("George", "Emma"):
        voice = voices.get(voice_name, {})
        require(voice.get("language_variant") == "British English",
                f"{voice_name}: audio must be British English", errors)
        require(voice.get("headword_clip_count") == 1000 and
                voice.get("example_clip_count") == 1000,
                f"{voice_name}: expected 1,000 headword and 1,000 example clips", errors)
        require(nonempty(voice.get("asset_manifest_url")) and
                HEX64.fullmatch(str(voice.get("asset_manifest_sha256", ""))) is not None,
                f"{voice_name}: audio asset manifest URL/SHA missing", errors)
        listening = voice.get("listening_signoff", {})
        require(listening.get("result") == "PASS" and
                listening.get("listened_clip_count") == 2000 and
                listening.get("human_listening_attestation") is True and
                nonempty(listening.get("reviewer_identity")) and
                valid_iso_datetime(listening.get("signed_at")) and
                nonempty(listening.get("evidence_url")),
                f"{voice_name}: real listening signoff for all 2,000 clips is missing", errors)

    regression = gates.get("browser_mobile_regression", {})
    runs = regression.get("test_runs")
    required_suites = {"desktop_chromium", "desktop_firefox", "desktop_webkit",
                       "android_chrome", "responsive_mobile"}
    require(isinstance(runs, list), "browser/mobile regression test_runs must be an array", errors)
    if isinstance(runs, list):
        seen_suites = set()
        for run in runs:
            suite = run.get("suite")
            seen_suites.add(suite)
            require(run.get("conclusion") == "success" and str(run.get("run_id", "")).strip() != "" and
                    HEX40.fullmatch(str(run.get("commit_sha", ""))) is not None and
                    valid_iso_datetime(run.get("completed_at")) and
                    nonempty(run.get("evidence_url")),
                    f"browser/mobile suite {suite!r} lacks passing run evidence", errors)
        require(required_suites.issubset(seen_suites),
                f"browser/mobile regression is missing suites: {sorted(required_suites - seen_suites)}", errors)

    iphone = gates.get("physical_iphone_safari", {})
    require(iphone.get("device_kind") == "physical" and iphone.get("not_simulator") is True and
            iphone.get("device_family") == "iPhone" and nonempty(iphone.get("device_model")) and
            nonempty(iphone.get("ios_version")) and nonempty(iphone.get("safari_version")) and
            nonempty(iphone.get("tester_identity")) and valid_iso_datetime(iphone.get("tested_at")) and
            iphone.get("result") == "PASS" and nonempty(iphone.get("evidence_url")),
            "physical iPhone Safari evidence is incomplete or is not attested as a real device", errors)

    hosting = gates.get("github_pages_hosting", {})
    required_hosting = ("source_repository_bytes", "published_site_bytes",
                        "deployment_duration_seconds", "forecast_monthly_bandwidth_bytes",
                        "builds_last_hour", "custom_actions_workflow")
    for field in required_hosting:
        require(field in hosting and hosting.get(field) is not None,
                f"GitHub Pages hosting measurement missing: {field}", errors)
    require(isinstance(hosting.get("custom_actions_workflow"), bool),
            "GitHub Pages custom_actions_workflow must be an explicit boolean", errors)
    if all(isinstance(hosting.get(field), (int, float)) for field in
           ("source_repository_bytes", "published_site_bytes",
            "deployment_duration_seconds", "forecast_monthly_bandwidth_bytes",
            "builds_last_hour")):
        require(hosting["source_repository_bytes"] <= 1024 ** 3,
                "source repository exceeds GitHub's recommended 1 GB size", errors)
        require(hosting["published_site_bytes"] <= 1024 ** 3,
                "published GitHub Pages site exceeds the 1 GB maximum", errors)
        require(hosting["deployment_duration_seconds"] < 600,
                "GitHub Pages deployment duration reaches/exceeds the 10-minute timeout", errors)
        require(hosting["forecast_monthly_bandwidth_bytes"] < 100 * 1024 ** 3,
                "forecast monthly bandwidth reaches/exceeds the 100 GB soft limit", errors)
        if hosting.get("custom_actions_workflow") is not True:
            require(hosting["builds_last_hour"] <= 10,
                    "build rate exceeds the 10-per-hour soft limit", errors)
    require(nonempty(hosting.get("evidence_url")) and
            nonempty(hosting.get("reviewer_identity")) and
            valid_iso_datetime(hosting.get("measured_at")),
            "GitHub Pages hosting measurements lack dated evidence/reviewer", errors)

    deployment = gates.get("production_deployment", {})
    require(deployment.get("environment") == "production" and
            nonempty(deployment.get("production_url")) and
            str(deployment.get("workflow_run_id", "")).strip() != "" and
            HEX40.fullmatch(str(deployment.get("commit_sha", ""))) is not None and
            deployment.get("verified_http_status") == 200 and
            valid_iso_datetime(deployment.get("verified_at")) and
            nonempty(deployment.get("evidence_url")),
            "confirmed production deployment evidence is incomplete", errors)

    preservation = gates.get("production_asset_preservation", {})
    lessons = preservation.get("lesson_assets")
    require(isinstance(lessons, list) and len(lessons) == 54,
            "production preservation evidence must cover exactly 54 lessons", errors)
    if isinstance(lessons, list):
        for item in lessons:
            require(HEX40.fullmatch(str(item.get("before_sha", ""))) is not None and
                    item.get("before_sha") == item.get("after_sha"),
                    f"lesson asset {item.get('lesson_id')} changed or lacks before/after hashes", errors)
    for field in ("ielts_1000_word_bank", "george_production_audio", "emma_production_audio"):
        item = preservation.get(field, {})
        require(HEX40.fullmatch(str(item.get("before_sha", ""))) is not None and
                item.get("before_sha") == item.get("after_sha"),
                f"preserved production asset {field} changed or lacks matching hashes", errors)

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--level", choices=LEVELS, help="Run structural checks for one CEFR level")
    parser.add_argument("--all-structure", action="store_true", help="Run whole-manifest structural checks")
    parser.add_argument("--release-gate", action="store_true", help="Run all fail-closed release checks")
    args = parser.parse_args()
    if sum((bool(args.level), args.all_structure, args.release_gate)) != 1:
        parser.error("choose exactly one of --level, --all-structure or --release-gate")

    try:
        shortlist, task_doc, gate_doc = load_documents()
    except Exception as exc:
        print(f"ERROR: unable to load release inputs: {exc}", file=sys.stderr)
        return 2

    if args.release_gate:
        errors = release_gate_errors(shortlist, task_doc, gate_doc)
        mode = "release readiness"
    else:
        errors, counts = structural_errors(shortlist, task_doc, args.level)
        mode = f"{args.level} structural" if args.level else "whole-manifest structural"
        print(f"{mode}: " + ", ".join(f"{key}={value}" for key, value in counts.items()))

    if errors:
        print(f"FAIL: {mode} checks found {len(errors)} issue(s)")
        for error in errors:
            print(f" - {error}")
        return 1

    print(f"PASS: {mode} checks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
