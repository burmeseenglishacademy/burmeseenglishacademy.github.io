#!/usr/bin/env python3
"""Fail-closed structural and release-evidence checks for BEA's 1,000-word CEFR bank.

Structural mode is intentionally not an editorial approval. The pre-deployment
and post-deployment modes require human evidence and stop on any missing gate.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path, PurePosixPath
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
SHORTLIST_PATH = ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH = ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
SOURCE_REGISTER_PATH = ROOT / "draft/CEFR-1000-SOURCE-EVIDENCE-REGISTER.json"
RELEASE_EVIDENCE_PATH = ROOT / "draft/CEFR-1000-RELEASE-EVIDENCE.json"
DATA_JS_PATH = ROOT / "cefr-vocabulary-data.js"
AUDIO_JS_PATH = ROOT / "cefr-audio-manifest.js"

TARGETS = {"A1": 200, "A2": 200, "B1": 200, "B2": 200, "C1": 200}
REVIEW_FIELDS = (
    "english_definition_review",
    "myanmar_meaning_review",
    "original_example_review",
    "exact_sense_cefr_review",
    "pronunciation_review",
)
ROW_REVIEW_FLAGS = (
    "reviewed_english",
    "reviewed_burmese",
    "reviewed_example",
    "reviewed_level",
    "reviewed_pronunciation",
)
PREDEPLOY_GATES = (
    "independent_review",
    "source_evidence",
    "audio_generation",
    "audio_listening",
    "browser_regression",
    "mobile_regression",
    "physical_iphone_safari",
    "hosting_limits",
    "protected_assets",
)
POSTDEPLOY_GATES = PREDEPLOY_GATES + ("production_deployment",)
BROWSER_PROJECTS = ("chromium-desktop", "firefox-desktop", "webkit-desktop")
MOBILE_PROJECT = "webkit-mobile-emulation"
PROTECTED_FILES = {
    "content.js",
    "ielts-vocabulary-data.js",
    "audio-manifest.js",
    "audio-player.js",
    "audio-integration.js",
    "privacy.html",
    "terms.html",
}
PROTECTED_AUDIO_PREFIX = "audio/"


def read_json(path: Path, errors: list[str]):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"cannot read {path.relative_to(ROOT)}: {exc}")
        return {}


def normalise(value: str) -> str:
    return unicodedata.normalize("NFKC", str(value or "")).strip().casefold()


def valid_date(value) -> bool:
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        return False
    try:
        return date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


def valid_url(value) -> bool:
    if not isinstance(value, str) or not value.startswith("https://"):
        return False
    parsed = urlparse(value)
    return bool(parsed.netloc)


def task_is_independently_approved(task: dict) -> bool:
    return (
        task.get("review_status") == "APPROVED"
        and task.get("approval") is True
        and all(task.get(field) == "APPROVED" for field in REVIEW_FIELDS)
        and isinstance(task.get("reviewer_identity"), str)
        and bool(task.get("reviewer_identity", "").strip())
        and valid_date(task.get("reviewer_signed_at"))
        and task.get("reviewer_independence_declaration") is True
        and task.get("reviewer_conflict_of_interest") is False
        and valid_url(task.get("reviewer_attestation_url"))
    )


def row_key(row: dict):
    return (row.get("level"), normalise(row.get("word")), row.get("part_of_speech"))


def validate_structure(requested_level: str | None):
    errors: list[str] = []
    shortlist = read_json(SHORTLIST_PATH, errors)
    tasks_doc = read_json(TASKS_PATH, errors)
    entries = shortlist.get("entries", []) if isinstance(shortlist, dict) else []
    tasks = tasks_doc.get("tasks", []) if isinstance(tasks_doc, dict) else []

    if shortlist.get("scope_target") != TARGETS:
        errors.append("shortlist scope_target must be exactly 200 for A1, A2, B1, B2 and C1")
    if len(entries) != 1000:
        errors.append(f"shortlist has {len(entries)} entries; expected exactly 1000")
    if len(tasks) != 1000:
        errors.append(f"independent-review task file has {len(tasks)} tasks; expected exactly 1000")

    counts = Counter(row.get("level") for row in entries)
    task_counts = Counter(task.get("level") for task in tasks)
    for level, target in TARGETS.items():
        if counts[level] != target:
            errors.append(f"{level}: shortlist count {counts[level]}, expected {target}")
        if task_counts[level] != target:
            errors.append(f"{level}: review-task count {task_counts[level]}, expected {target}")
    if shortlist.get("counts_by_level") != TARGETS:
        errors.append("shortlist counts_by_level metadata does not match the 200-per-level target")

    seen_words: dict[str, str] = {}
    seen_senses: set[tuple] = set()
    for row in entries:
        word = row.get("word")
        level = row.get("level")
        if level not in TARGETS:
            errors.append(f"invalid CEFR level on headword {word!r}: {level!r}")
            continue
        key = normalise(word)
        if not key:
            errors.append("blank headword found")
            continue
        if key in seen_words:
            errors.append(f"duplicate headword across the 1,000-word bank: {word!r} ({seen_words[key]} and {level})")
        else:
            seen_words[key] = level
        sense_key = (key, normalise(row.get("part_of_speech")), normalise(row.get("english_definition")))
        if sense_key in seen_senses:
            errors.append(f"duplicate headword/POS/definition sense: {word!r}")
        seen_senses.add(sense_key)
        if word != str(word).strip() or word != str(word).lower():
            errors.append(f"headword is not stored in trimmed lowercase form: {word!r}")
        for field in ("part_of_speech", "english_definition", "burmese_meaning", "example_sentence"):
            if not isinstance(row.get(field), str) or not row[field].strip():
                errors.append(f"{level} {word}: missing {field}")
        burmese = str(row.get("burmese_meaning", ""))
        if not any(0x1000 <= ord(ch) <= 0x109F or 0xAA60 <= ord(ch) <= 0xAA7F for ch in burmese):
            errors.append(f"{level} {word}: Burmese meaning has no Myanmar-script character")
        for flag in ROW_REVIEW_FLAGS + ("editorial_hold", "release_approved"):
            if not isinstance(row.get(flag), bool):
                errors.append(f"{level} {word}: {flag} must be an explicit boolean")

    task_map: dict[tuple, dict] = {}
    task_ids: set[str] = set()
    for task in tasks:
        key = row_key(task)
        task_id = task.get("task_id")
        if not isinstance(task_id, str) or not task_id.strip() or task_id in task_ids:
            errors.append(f"missing or duplicate task_id: {task_id!r}")
        else:
            task_ids.add(task_id)
        if key in task_map:
            errors.append(f"duplicate review task for {key}")
        task_map[key] = task

    shortlist_keys = set()
    for row in entries:
        key = row_key(row)
        shortlist_keys.add(key)
        task = task_map.get(key)
        if not task:
            errors.append(f"no exact independent-review task for {row.get('level')} {row.get('word')}")
            continue
        if task.get("source_path") != row.get("source_path") or task.get("source_index") != row.get("source_index"):
            errors.append(f"task provenance does not match shortlist for {row.get('word')}")
    for key in set(task_map) - shortlist_keys:
        errors.append(f"orphan review task not represented in shortlist: {key}")

    approved_counts = Counter()
    for task in tasks:
        if task_is_independently_approved(task):
            approved_counts[task.get("level")] += 1
    approved = {level: approved_counts[level] for level in TARGETS}
    for doc_name, doc in (("shortlist", shortlist), ("review tasks", tasks_doc)):
        metadata = doc.get("independently_approved_by_level")
        if metadata != approved:
            errors.append(f"{doc_name} independently_approved_by_level metadata does not match fully attested tasks")

    summary = {
        "shortlist_counts": {level: counts[level] for level in TARGETS},
        "review_task_counts": {level: task_counts[level] for level in TARGETS},
        "unique_headwords": len(seen_words),
        "independently_approved": approved,
        "written_fields_complete": all(
            all(isinstance(row.get(field), str) and row[field].strip() for field in
                ("word", "part_of_speech", "english_definition", "burmese_meaning", "example_sentence"))
            for row in entries
        ),
    }
    if requested_level and requested_level != "all":
        summary["matrix_level"] = requested_level
        summary["matrix_level_count"] = counts[requested_level]
    return errors, shortlist, tasks_doc, summary


def load_runtime_js(errors: list[str]):
    node_code = r"""
const fs = require('fs');
const vm = require('vm');
const sandbox = { window: {} };
vm.runInNewContext(fs.readFileSync('cefr-vocabulary-data.js', 'utf8'), sandbox, { timeout: 2000 });
vm.runInNewContext(fs.readFileSync('cefr-audio-manifest.js', 'utf8'), sandbox, { timeout: 2000 });
process.stdout.write(JSON.stringify({
  data: sandbox.window.CEFR_VOCAB_BANK || null,
  audio: sandbox.window.CEFR_AUDIO_MANIFEST || null
}));
"""
    try:
        result = subprocess.run(
            ["node", "-e", node_code],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
            timeout=15,
        )
    except Exception as exc:
        errors.append(f"could not inspect CEFR browser data/audio manifests with Node: {exc}")
        return None, None
    if result.returncode != 0:
        errors.append("Node could not load CEFR browser manifests: " + (result.stderr.strip() or f"exit {result.returncode}"))
        return None, None
    try:
        payload = json.loads(result.stdout)
        return payload.get("data"), payload.get("audio")
    except Exception as exc:
        errors.append(f"CEFR browser manifest output was not valid JSON: {exc}")
        return None, None


def add_blocker(counts, examples, category: str, detail: str):
    counts[category] += 1
    if len(examples[category]) < 5:
        examples[category].append(detail)


def check_source_evidence(shortlist: dict, tasks_doc: dict, counts, examples):
    register = read_json(SOURCE_REGISTER_PATH, [])
    records = register.get("records", []) if isinstance(register, dict) else []
    by_task = {record.get("task_id"): record for record in records if isinstance(record, dict)}
    tasks = tasks_doc.get("tasks", [])
    for task in tasks:
        task_id = task.get("task_id")
        row_record = by_task.get(task_id)
        urls = task.get("source_evidence_urls")
        observed = task.get("source_observed_on")
        if not isinstance(urls, list) or not urls or not all(valid_url(url) for url in urls):
            add_blocker(counts, examples, "source_evidence", f"{task_id}: missing HTTPS source_evidence_urls")
        if not valid_date(observed):
            add_blocker(counts, examples, "source_evidence", f"{task_id}: missing source_observed_on date")
        if not row_record:
            add_blocker(counts, examples, "source_evidence", f"{task_id}: no exact-sense source register record")
            continue
        if row_record.get("source_url") not in (urls or []):
            add_blocker(counts, examples, "source_evidence", f"{task_id}: task URL does not match evidence-register URL")
        if not valid_url(row_record.get("source_url")) or not valid_date(row_record.get("source_observed_on")):
            add_blocker(counts, examples, "source_evidence", f"{task_id}: invalid source URL or observation date")
        if not isinstance(row_record.get("exact_sense_summary"), str) or not row_record["exact_sense_summary"].strip():
            add_blocker(counts, examples, "source_evidence", f"{task_id}: no exact-sense description")
        if row_record.get("source_cefr_label") != task.get("level"):
            add_blocker(counts, examples, "source_evidence", f"{task_id}: source CEFR {row_record.get('source_cefr_label')!r} does not support {task.get('level')}")
        if row_record.get("independent_approval") is not False:
            add_blocker(counts, examples, "source_evidence", f"{task_id}: source register must not impersonate independent approval")


def check_review_signoff(shortlist: dict, tasks_doc: dict, counts, examples):
    tasks = tasks_doc.get("tasks", [])
    task_map = {row_key(task): task for task in tasks}
    for row in shortlist.get("entries", []):
        task = task_map.get(row_key(row), {})
        task_id = task.get("task_id", row.get("word"))
        if row.get("editorial_hold") is not False or row.get("release_approved") is not True:
            add_blocker(counts, examples, "independent_review", f"{task_id}: editorial hold remains or release_approved is not true")
        if not all(row.get(flag) is True for flag in ROW_REVIEW_FLAGS):
            add_blocker(counts, examples, "independent_review", f"{task_id}: one or more shortlist review flags are not true")
        if not task_is_independently_approved(task):
            add_blocker(counts, examples, "independent_review", f"{task_id}: complete independent human signoff is absent")
        if not isinstance(task.get("reviewer_affiliation"), str) or not task.get("reviewer_affiliation", "").strip():
            add_blocker(counts, examples, "independent_review", f"{task_id}: reviewer affiliation/independence context is missing")


def safe_repo_file(relative_path: str):
    path = PurePosixPath(relative_path)
    if path.is_absolute() or ".." in path.parts:
        return None
    candidate = (ROOT / Path(*path.parts)).resolve()
    try:
        candidate.relative_to(ROOT.resolve())
    except ValueError:
        return None
    return candidate


def check_browser_run(record: dict, expected_project: str) -> bool:
    return (
        record.get("project") == expected_project
        and record.get("conclusion") == "success"
        and str(record.get("run_id", "")).isdigit()
        and re.fullmatch(r"[0-9a-f]{40}", str(record.get("commit_sha", ""))) is not None
        and valid_url(record.get("run_url"))
        and valid_date(record.get("tested_at"))
        and int(record.get("tests_passed", 0) or 0) > 0
    )


def check_release_evidence(shortlist: dict, tasks_doc: dict, mode: str):
    counts = Counter()
    examples = defaultdict(list)
    release = read_json(RELEASE_EVIDENCE_PATH, [])
    if not isinstance(release, dict) or release.get("scope") != "CEFR-1000 ONLY":
        add_blocker(counts, examples, "release_evidence", "missing or wrong-scope CEFR-1000 release evidence file")
        release = {}

    check_source_evidence(shortlist, tasks_doc, counts, examples)
    check_review_signoff(shortlist, tasks_doc, counts, examples)

    data, audio = load_runtime_js(errors=[])
    if not isinstance(data, dict):
        add_blocker(counts, examples, "browser_data", "CEFR_VOCAB_BANK is missing or cannot be loaded")
        data = {}
    if data.get("release_status") != "VERIFIED_FOR_RELEASE":
        add_blocker(counts, examples, "browser_data", "CEFR_VOCAB_BANK release_status is not VERIFIED_FOR_RELEASE")
    if data.get("targets") != TARGETS:
        add_blocker(counts, examples, "browser_data", "browser data targets are not exactly 200 per level")
    if not isinstance(data.get("entries"), list) or len(data.get("entries", [])) != 1000:
        add_blocker(counts, examples, "browser_data", "browser data does not contain exactly 1,000 entries")
    gate = data.get("release_gate") or {}
    required_gates = POSTDEPLOY_GATES if mode == "postdeploy" else PREDEPLOY_GATES
    for gate_name in required_gates:
        if gate.get(gate_name) is not True:
            add_blocker(counts, examples, "browser_data", f"browser release_gate.{gate_name} is not true")

    shortlist_by_key = {row_key(row): row for row in shortlist.get("entries", [])}
    data_entries = data.get("entries", []) if isinstance(data.get("entries"), list) else []
    data_counts = Counter(row.get("level") for row in data_entries if isinstance(row, dict))
    seen_data_words = set()
    for level, target in TARGETS.items():
        if data_counts[level] != target:
            add_blocker(counts, examples, "browser_data", f"browser data {level} count is {data_counts[level]}, expected {target}")
    for row in data_entries:
        if not isinstance(row, dict):
            add_blocker(counts, examples, "browser_data", "browser data contains a non-object entry")
            continue
        key = row_key(row)
        if key not in shortlist_by_key:
            add_blocker(counts, examples, "browser_data", f"browser entry is not in the approved 1,000 shortlist: {row.get('word')}")
        word_key = normalise(row.get("word"))
        if word_key in seen_data_words:
            add_blocker(counts, examples, "browser_data", f"duplicate browser headword: {row.get('word')}")
        seen_data_words.add(word_key)
        if row.get("editorial_hold") is not False or row.get("release_approved") is not True:
            add_blocker(counts, examples, "browser_data", f"{row.get('word')}: browser row is held or not release-approved")
        if not all(row.get(flag) is True for flag in ROW_REVIEW_FLAGS):
            add_blocker(counts, examples, "browser_data", f"{row.get('word')}: browser row lacks all review flags")
        review = row.get("independent_review") or {}
        if not (
            review.get("status") == "APPROVED"
            and isinstance(review.get("reviewer_identity"), str)
            and review.get("reviewer_identity", "").strip()
            and valid_date(review.get("signed_at"))
            and review.get("independence_declaration") is True
            and review.get("conflict_of_interest") is False
            and valid_url(review.get("attestation_url"))
        ):
            add_blocker(counts, examples, "browser_data", f"{row.get('word')}: browser row has no complete independent reviewer attestation")
        evidence = row.get("source_evidence")
        if not isinstance(evidence, list) or not any(
            item.get("cefr_label") == row.get("level")
            and valid_url(item.get("source_url"))
            and valid_date(item.get("observed_on"))
            and isinstance(item.get("exact_sense"), str)
            and item.get("exact_sense", "").strip()
            for item in evidence if isinstance(item, dict)
        ):
            add_blocker(counts, examples, "browser_data", f"{row.get('word')}: no exact-sense source-backed CEFR evidence in browser row")

    if not isinstance(audio, dict):
        add_blocker(counts, examples, "audio_generation", "CEFR_AUDIO_MANIFEST is missing or cannot be loaded")
        audio = {}
    if audio.get("release_status") != "VERIFIED_FOR_RELEASE":
        add_blocker(counts, examples, "audio_generation", "CEFR audio manifest is not VERIFIED_FOR_RELEASE")
    voices = audio.get("voices") or {}
    for voice in ("bm_george", "bf_emma"):
        if (voices.get(voice) or {}).get("locale") != "en-GB":
            add_blocker(counts, examples, "audio_generation", f"{voice} is not explicitly en-GB")
    clips = audio.get("clips") or {}
    listening = audio.get("listening_signoffs") or {}
    missing_clips = 0
    missing_signoffs = 0
    for row in data_entries:
        if not isinstance(row, dict):
            continue
        for text in (row.get("display_word") or row.get("word"), row.get("example_sentence")):
            voice_map = clips.get(text) or {}
            signoff_map = listening.get(text) or {}
            for voice in ("bm_george", "bf_emma"):
                clip_path = voice_map.get(voice)
                prefix = f"cefr-audio/{voice}/"
                if not isinstance(clip_path, str) or not clip_path.startswith(prefix):
                    missing_clips += 1
                    continue
                filename = clip_path[len(prefix):]
                if not re.fullmatch(r"[0-9a-f]{24}[.]mp3", filename):
                    missing_clips += 1
                    continue
                file_path = safe_repo_file(clip_path)
                if not file_path or not file_path.is_file() or file_path.stat().st_size <= 0:
                    missing_clips += 1
                signoff = signoff_map.get(voice) or {}
                if not (
                    signoff.get("result") == "PASS"
                    and signoff.get("method") == "human_playback"
                    and isinstance(signoff.get("listener_identity"), str)
                    and signoff.get("listener_identity", "").strip()
                    and valid_date(signoff.get("listened_at"))
                    and valid_url(signoff.get("evidence_url"))
                    and signoff.get("listener_independence_declaration") is True
                ):
                    missing_signoffs += 1
    if missing_clips:
        add_blocker(counts, examples, "audio_generation", f"{missing_clips} required George/Emma headword/example clip slots are missing or invalid")
    if missing_signoffs:
        add_blocker(counts, examples, "audio_listening", f"{missing_signoffs} required real human listening signoffs are missing or invalid")

    browser = release.get("browser_regression") or {}
    browser_runs = browser.get("runs", []) if isinstance(browser, dict) else []
    for project in BROWSER_PROJECTS:
        matches = [run for run in browser_runs if isinstance(run, dict) and run.get("project") == project]
        if not any(check_browser_run(run, project) for run in matches):
            add_blocker(counts, examples, "browser_regression", f"no successful, SHA-linked evidence for {project}")
    mobile = release.get("mobile_regression") or {}
    mobile_runs = mobile.get("runs", []) if isinstance(mobile, dict) else []
    if not any(check_browser_run(run, MOBILE_PROJECT) for run in mobile_runs if isinstance(run, dict)):
        add_blocker(counts, examples, "mobile_regression", "no successful, SHA-linked WebKit mobile-emulation evidence")

    iphone = release.get("physical_iphone_safari") or {}
    if not (
        iphone.get("status") == "PASS"
        and iphone.get("physical_device") is True
        and iphone.get("device_model")
        and iphone.get("ios_version")
        and iphone.get("safari_version")
        and iphone.get("tester_identity")
        and valid_date(iphone.get("tested_at"))
        and iphone.get("audio_playback_tested") is True
        and iphone.get("headword_and_example_playback_tested") is True
        and valid_url(iphone.get("evidence_url"))
    ):
        add_blocker(counts, examples, "physical_iphone_safari", "physical iPhone Safari review, real audio playback and dated evidence are not signed off")

    hosting = release.get("hosting_review") or {}
    site_size = hosting.get("site_size_bytes")
    duration = hosting.get("deployment_duration_seconds")
    bandwidth = hosting.get("monthly_bandwidth_estimate_bytes")
    builds = hosting.get("pages_builds_last_hour")
    within_hosting_limits = (
        hosting.get("status") == "PASS"
        and isinstance(site_size, int) and 0 < site_size < 1_000_000_000
        and isinstance(duration, (int, float)) and 0 < duration < 600
        and isinstance(bandwidth, int) and 0 < bandwidth <= 100_000_000_000
        and isinstance(builds, int) and builds >= 0
        and (builds <= 10 or hosting.get("custom_actions_deployment") is True)
        and hosting.get("draft_excluded_from_artifact") is True
        and hosting.get("measurement_method")
        and hosting.get("reviewer_identity")
        and valid_date(hosting.get("measured_at"))
        and valid_url(hosting.get("evidence_url"))
    )
    if not within_hosting_limits:
        add_blocker(counts, examples, "hosting_limits", "no dated hosting review proving the 1 GB site, 10-minute deploy, 100 GB/month soft bandwidth and build-rate conditions, with draft files excluded")

    protected = release.get("protected_assets_verification") or {}
    protected_records = protected.get("files", []) if isinstance(protected, dict) else []
    protected_map = {item.get("path"): item for item in protected_records if isinstance(item, dict)}
    required_protected = PROTECTED_FILES
    protected_ok = (
        protected.get("status") == "PASS"
        and protected.get("baseline_ref") == "main"
        and protected.get("verified_by")
        and valid_date(protected.get("verified_at"))
        and valid_url(protected.get("evidence_url"))
        and all(
            path in protected_map
            and re.fullmatch(r"[0-9a-f]{64}", str(protected_map[path].get("sha256", ""))) is not None
            for path in required_protected
        )
        and isinstance(protected.get("production_audio_file_count"), int)
        and protected.get("production_audio_file_count") >= 4652
        and re.fullmatch(r"[0-9a-f]{64}", str(protected.get("production_audio_manifest_sha256", ""))) is not None
    )
    if not protected_ok:
        add_blocker(counts, examples, "protected_assets", "no signed SHA-256 preservation evidence for the 54-lesson source, IELTS bank, production audio and privacy/terms assets")

    if mode == "postdeploy":
        production = release.get("production_deployment") or {}
        production_ok = (
            production.get("status") == "LIVE_CONFIRMED"
            and production.get("branch") == "main"
            and valid_url(production.get("production_url"))
            and production.get("http_status") == 200
            and re.fullmatch(r"[0-9a-f]{40}", str(production.get("deployed_commit_sha", ""))) is not None
            and str(production.get("workflow_run_id", "")).isdigit()
            and valid_url(production.get("workflow_run_url"))
            and valid_url(production.get("pull_request_url"))
            and valid_date(production.get("deployed_at"))
            and valid_date(production.get("verified_at"))
            and production.get("draft_not_public") is True
            and production.get("production_assets_preserved") is True
            and production.get("privacy_check_passed") is True
        )
        if not production_ok:
            add_blocker(counts, examples, "production_deployment", "production deployment is not confirmed live on main with verified SHA, successful Actions run, draft exclusion and preserved assets")

    return counts, examples


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--level", choices=tuple(TARGETS), help="Run one parallel CEFR structural check")
    parser.add_argument("--predeploy-gate", action="store_true", help="Require all pre-deployment human and technical evidence")
    parser.add_argument("--postdeploy-gate", action="store_true", help="Require all gates plus verified live production deployment")
    args = parser.parse_args()

    if sum(bool(x) for x in (args.level, args.predeploy_gate, args.postdeploy_gate)) != 1:
        parser.error("choose exactly one of --level, --predeploy-gate or --postdeploy-gate")

    errors, shortlist, tasks_doc, summary = validate_structure(args.level or "all")
    if errors:
        print(json.dumps({"status": "STRUCTURAL_FAILURE", "errors": errors[:80], "error_count": len(errors), "summary": summary}, ensure_ascii=False, indent=2))
        return 1

    if args.level:
        print(json.dumps({"status": "STRUCTURAL_PASS_ONLY_NOT_EDITORIAL_APPROVAL", "summary": summary}, ensure_ascii=False, indent=2))
        return 0

    mode = "postdeploy" if args.postdeploy_gate else "predeploy"
    counts, examples = check_release_evidence(shortlist, tasks_doc, mode)
    if counts:
        report = {
            "status": "RELEASE_GATE_BLOCKED",
            "mode": mode,
            "blocker_counts": dict(sorted(counts.items())),
            "blocker_total": sum(counts.values()),
            "examples": dict(examples),
            "structural_summary": summary,
        }
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 1

    print(json.dumps({
        "status": "PREDEPLOY_GATES_PASS" if mode == "predeploy" else "POSTDEPLOY_LIVE_VERIFIED",
        "mode": mode,
        "structural_summary": summary,
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
