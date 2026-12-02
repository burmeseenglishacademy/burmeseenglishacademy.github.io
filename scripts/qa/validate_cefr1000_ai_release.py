#!/usr/bin/env python3
"""Fail-closed AI-reviewed release gate; vocabulary review is AI-led, but real audio listening and physical iPhone evidence remain mandatory."""
from __future__ import annotations
import argparse
import hashlib
import json
from datetime import datetime
from collections import Counter
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
SHORTLIST_PATH = ROOT / "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json"
TASKS_PATH = ROOT / "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json"
REGISTER_PATH = ROOT / "draft/CEFR-1000-AI-REVIEW-REGISTER.json"
EVIDENCE_PATH = ROOT / "draft/CEFR-1000-AI-RELEASE-GATE-EVIDENCE.json"
LEVELS = ("A1", "A2", "B1", "B2", "C1")
REQUIRED_BROWSER_SUITES = ("desktop_chromium", "desktop_webkit", "mobile_chromium", "mobile_webkit")
BLOCKING_DIMENSION_STATUSES = {"HOLD", "REVISE", "UNVERIFIED", "SURFACE_SCAN_ONLY", "NOT_REVIEWED", "UNKNOWN", "MISSING", "REVIEWED_WITH_LIMITATION"}

def read(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"{path.name} must be a JSON object")
    return value

def sha_text(value: Any) -> bool:
    return isinstance(value, str) and len(value) == 64 and all(c in "0123456789abcdef" for c in value)

def nonempty(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())

def timezone_aware_timestamp(value: Any) -> bool:
    if not isinstance(value, str) or not value.strip():
        return False
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        return parsed.tzinfo is not None and parsed.utcoffset() is not None
    except ValueError:
        return False

def git_blob_sha(path: Path) -> str:
    payload = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(payload)).encode("ascii") + b"\0" + payload).hexdigest()

def validate_ai_release(shortlist: dict[str, Any], register: dict[str, Any],
                        evidence: dict[str, Any], release: bool = False,
                        actual_blob_shas: dict[str, str] | None = None) -> list[str]:
    errors: list[str] = []
    if shortlist.get("scope_target") != {level: 200 for level in LEVELS}:
        errors.append("shortlist target must remain exactly 200 per level")
    if shortlist.get("scope") not in (None, "CEFR-1000 ONLY"):
        errors.append("shortlist scope mismatch")
    if register.get("scope") != "CEFR-1000 ONLY" or register.get("review_mode") != "AI_REVIEWED_NOT_INDEPENDENT":
        errors.append("AI register scope/review mode mismatch")
    if evidence.get("scope") != "CEFR-1000 ONLY" or evidence.get("profile") != "AI_REVIEWED":
        errors.append("AI release evidence scope/profile mismatch")
    if evidence.get("release_authorized_only_after_all_gates") is not True:
        errors.append("AI release must remain gated by every required evidence group")
    disclosures = evidence.get("profile_disclosures", {})
    expected_disclosures = {
        "public_label": "AI-reviewed",
        "independent_human_review_required": False,
        "human_listening_required": True,
        "physical_iphone_safari_required": True,
        "must_disclose_no_independent_human_review": True,
        "must_disclose_machine_audio_is_not_human_listening": True,
        "must_disclose_physical_iphone_safari_status": True
    }
    for key, expected in expected_disclosures.items():
        if disclosures.get(key) != expected:
            errors.append(f"profile disclosure {key} must be {expected!r}")

    entries = shortlist.get("entries", [])
    rows = register.get("entries", [])
    if len(entries) != 1000 or len(rows) != 1000:
        errors.append("shortlist and AI register must each contain exactly 1,000 rows")
    entry_counts = Counter(x.get("level") for x in entries if isinstance(x, dict))
    status_counts: Counter[str] = Counter()
    level_status: dict[str, Counter[str]] = {level: Counter() for level in LEVELS}
    seen = set()
    for row in entries:
        if not isinstance(row, dict):
            continue
        level = row.get("level")
        key = (level, str(row.get("word", "")).casefold(), str(row.get("part_of_speech", "")).casefold(),
               " ".join(str(row.get("english_definition", "")).casefold().split()))
        if key in seen:
            errors.append(f"duplicate shortlist headword/POS/sense: {key[0]} {key[1]}")
        seen.add(key)
    for level in LEVELS:
        if entry_counts[level] != 200:
            errors.append(f"{level}: expected exactly 200 written entries")

    if len({x.get("task_id") for x in rows if isinstance(x, dict)}) != len(rows):
        errors.append("AI register task IDs are duplicate or malformed")
    for row in rows:
        if not isinstance(row, dict):
            continue
        status = row.get("ai_review_status")
        level = row.get("level")
        if level not in level_status:
            errors.append(f"{row.get('task_id')}: invalid CEFR level in AI register")
            continue
        if status not in ("AI_REVIEWED_PASS", "AI_REVIEWED_HOLD", "PENDING_AI_REVIEW"):
            errors.append(f"{row.get('task_id')}: invalid AI review status")
            continue
        status_counts[status] += 1
        level_status[level][status] += 1
        review = row.get("ai_review")
        if status == "PENDING_AI_REVIEW":
            if review is not None:
                errors.append(f"{row.get('task_id')}: pending row must not contain an AI review")
            continue
        if not isinstance(review, dict):
            errors.append(f"{row.get('task_id')}: reviewed row is missing AI assessment")
            continue
        expected_verdict = "PASS" if status == "AI_REVIEWED_PASS" else "HOLD"
        if review.get("overall_verdict") != expected_verdict:
            errors.append(f"{row.get('task_id')}: AI verdict/status mismatch")
        for field in ("independent_review", "human_signoff", "approval", "release_eligible"):
            if review.get(field) is not False:
                errors.append(f"{row.get('task_id')}: AI assessment must keep {field}=false")
        if status == "AI_REVIEWED_PASS":
            dimensions = review.get("dimensions", {})
            for dimension, detail in dimensions.items():
                if not isinstance(detail, dict) or detail.get("status") in BLOCKING_DIMENSION_STATUSES:
                    errors.append(f"{row.get('task_id')}: unresolved AI pass dimension {dimension}")

    ai_summary = {
        "total": 1000,
        "ai_reviewed": status_counts["AI_REVIEWED_PASS"] + status_counts["AI_REVIEWED_HOLD"],
        "pending_ai_review": status_counts["PENDING_AI_REVIEW"],
        "ai_reviewed_hold": status_counts["AI_REVIEWED_HOLD"],
        "ai_reviewed_pass": status_counts["AI_REVIEWED_PASS"],
        "release_eligible": 0
    }
    if register.get("summary") != ai_summary:
        errors.append("AI register summary does not match its row statuses")
    for level in LEVELS:
        expected = {
            "total": 200,
            "ai_reviewed": level_status[level]["AI_REVIEWED_PASS"] + level_status[level]["AI_REVIEWED_HOLD"],
            "pending": level_status[level]["PENDING_AI_REVIEW"],
            "hold": level_status[level]["AI_REVIEWED_HOLD"],
            "pass": level_status[level]["AI_REVIEWED_PASS"]
        }
        if register.get("counts_by_level", {}).get(level) != expected:
            errors.append(f"{level}: AI register level counts mismatch")

    frozen = evidence.get("frozen_inputs", {})
    expected_paths = {
        "shortlist_path": "draft/CEFR-1000-PROVISIONAL-SHORTLIST.json",
        "review_tasks_path": "draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json",
        "ai_review_register_path": "draft/CEFR-1000-AI-REVIEW-REGISTER.json"
    }
    for field, expected_path in expected_paths.items():
        if frozen.get(field) != expected_path:
            errors.append(f"AI release evidence has incorrect frozen input path: {field}")
    for field in ("shortlist_blob_sha", "review_tasks_blob_sha", "ai_review_register_blob_sha"):
        value = frozen.get(field)
        if not isinstance(value, str) or len(value) != 40 or any(c not in "0123456789abcdef" for c in value):
            errors.append(f"AI release evidence has invalid frozen input SHA: {field}")
    if actual_blob_shas is not None:
        for field, actual in actual_blob_shas.items():
            if frozen.get(field) != actual:
                errors.append(f"AI release evidence frozen blob SHA mismatch: {field}")
    current_counts = evidence.get("gates", {}).get("ai_editorial_review", {}).get("current_counts", {})
    if current_counts != {
        "total": 1000,
        "ai_reviewed": ai_summary["ai_reviewed"],
        "pending": ai_summary["pending_ai_review"],
        "hold": ai_summary["ai_reviewed_hold"],
        "pass": ai_summary["ai_reviewed_pass"]
    }:
        errors.append("AI release evidence counts differ from the AI review register")

    if not release:
        if evidence.get("release_status") != "STAGING_HOLD_NOT_RELEASE_READY":
            errors.append("staging preflight must remain explicitly not release-ready")
        if not isinstance(evidence.get("current_blockers"), list) or not evidence["current_blockers"]:
            errors.append("staging preflight must retain current release blockers")
        if evidence.get("gates", {}).get("production_deployment", {}).get("status") == "VERIFIED":
            errors.append("staging preflight must not claim production deployment")
        return errors

    if evidence.get("release_status") != "AI_REVIEWED_RELEASE_READY":
        errors.append("release status must be AI_REVIEWED_RELEASE_READY")
    if evidence.get("current_blockers") != []:
        errors.append("release candidate must have no current blockers")
    if ai_summary["ai_reviewed_pass"] != 1000 or ai_summary["pending_ai_review"] != 0 or ai_summary["ai_reviewed_hold"] != 0:
        errors.append("AI editorial gate requires 1,000 AI pass, zero pending and zero HOLD")

    gates = evidence.get("gates", {})
    if gates.get("ai_editorial_review", {}).get("status") != "VERIFIED":
        errors.append("AI editorial review gate is not VERIFIED")

    audio = gates.get("machine_audio_qa", {})
    if audio.get("status") != "VERIFIED":
        errors.append("machine audio QA gate is not VERIFIED")
    voices = audio.get("voices", {})
    if audio.get("expected_unique_text_passages") != 1996 or audio.get("expected_unique_mp3_files_total") != 3992 or audio.get("expected_voice_use_slots_total") != 4000:
        errors.append("audio unique-text, physical-file or voice-use totals mismatch")
    for voice in ("George", "Emma"):
        item = voices.get(voice, {})
        if item.get("locale") != "en-GB" or item.get("generated") is not True:
            errors.append(f"{voice}: British-English audio generation is not verified")
        if item.get("headword_uses_required") != 1000 or item.get("example_uses_required") != 1000:
            errors.append(f"{voice}: expected 1,000 headword and 1,000 example uses")
        if item.get("unique_files_expected") != 1996:
            errors.append(f"{voice}: unique audio file count must be 1,996")
        for field in ("manifest_url", "integrity_report_url", "asr_report_url"):
            if not nonempty(item.get(field)) or not item.get(field).startswith("https://"):
                errors.append(f"{voice}: {field} missing or not HTTPS")
        for field in ("manifest_sha256", "integrity_report_sha256", "asr_report_sha256", "source_text_manifest_sha256"):
            if not sha_text(item.get(field)):
                errors.append(f"{voice}: {field} missing/invalid SHA-256")
        if item.get("asr_passed_unique_files") != 1996 or item.get("asr_failed_unique_files") != 0:
            errors.append(f"{voice}: ASR must pass all 1,996 unique files with zero failures")
        if item.get("unresolved_pronunciation_risks") != 0:
            errors.append(f"{voice}: unresolved pronunciation risks remain")

    listening = gates.get("human_audio_listening", {})
    if listening.get("status") != "VERIFIED":
        errors.append("real human audio listening gate is not VERIFIED")
    if listening.get("expected_unique_mp3_files_total") != 3992 or listening.get("verified_unique_mp3_files") != 3992:
        errors.append("human listening must cover all 3,992 unique MP3 files")
    if listening.get("expected_voice_use_slots_total") != 4000 or listening.get("verified_voice_use_slots_total") != 4000:
        errors.append("human listening must cover all 4,000 George/Emma headword/example uses")
    signoffs = listening.get("signoffs", [])
    if not isinstance(signoffs, list) or not signoffs:
        errors.append("real human listening signoff evidence is missing")
    else:
        for index, signoff in enumerate(signoffs):
            if not isinstance(signoff, dict) or signoff.get("result") != "PASS":
                errors.append(f"human listening signoff {index + 1} is not a passing record")
                continue
            if signoff.get("verified_unique_mp3_files") != 3992 or signoff.get("verified_voice_use_slots_total") != 4000:
                errors.append(f"human listening signoff {index + 1} does not attest complete 3,992-file/4,000-use coverage")
            if not nonempty(signoff.get("reviewer_identity")):
                errors.append(f"human listening signoff {index + 1} lacks reviewer identity")
            if not timezone_aware_timestamp(signoff.get("signed_at")):
                errors.append(f"human listening signoff {index + 1} lacks a timezone-aware timestamp")
            if not nonempty(signoff.get("evidence_url")) or not signoff["evidence_url"].startswith("https://"):
                errors.append(f"human listening signoff {index + 1} lacks an HTTPS evidence URL")
            if not sha_text(signoff.get("evidence_sha256")):
                errors.append(f"human listening signoff {index + 1} lacks a valid evidence SHA-256")

    browser = gates.get("browser_mobile_regression", {})
    if browser.get("status") != "VERIFIED":
        errors.append("browser/mobile regression gate is not VERIFIED")
    if browser.get("physical_iphone_safari_required") is not True:
        errors.append("AI profile must require physical iPhone Safari evidence")
    runs = browser.get("test_runs", [])
    run_by_suite = {r.get("suite"): r for r in runs if isinstance(r, dict)}
    if len(run_by_suite) != len(runs):
        errors.append("browser/mobile test suite entries are duplicated or malformed")
    for suite in REQUIRED_BROWSER_SUITES:
        run = run_by_suite.get(suite, {})
        if run.get("conclusion") != "success" or run.get("test_count") != 5 or run.get("passed") != 5:
            errors.append(f"{suite}: 5/5 passing automated tests are required")
        if run.get("tested_commit_sha") != evidence.get("candidate_commit_sha"):
            errors.append(f"{suite}: test run is not for the candidate commit")
        if run.get("manifest_sha256") != evidence.get("final_ai_manifest_sha256"):
            errors.append(f"{suite}: test run is not for the final AI manifest")
        if not run.get("run_id") or not run.get("job_id"):
            errors.append(f"{suite}: run/job IDs missing")

    iphone = gates.get("physical_iphone_safari", {})
    if iphone.get("status") != "VERIFIED":
        errors.append("physical iPhone Safari gate is not VERIFIED")
    if iphone.get("device_type") != "PHYSICAL_IPHONE" or iphone.get("physical_device_confirmed") is not True:
        errors.append("physical iPhone evidence must explicitly identify a real device, not a simulator")
    for field in ("device_model", "ios_version", "safari_version", "tester_identity"):
        if not nonempty(iphone.get(field)):
            errors.append(f"physical iPhone evidence is missing {field}")
    if not timezone_aware_timestamp(iphone.get("tested_at")):
        errors.append("physical iPhone evidence needs a timezone-aware test timestamp")
    routes = iphone.get("tested_routes", [])
    results = iphone.get("results", [])
    if not isinstance(routes, list) or not routes or not isinstance(results, list) or not results:
        errors.append("physical iPhone evidence needs tested routes and route results")
    elif any(not isinstance(item, dict) or item.get("result") != "PASS" for item in results):
        errors.append("physical iPhone Safari route results must all pass")
    else:
        route_names = [item for item in routes if isinstance(item, str) and item.strip()]
        result_routes = [item.get("route") for item in results if isinstance(item, dict)]
        if len(route_names) != len(routes) or len(set(route_names)) != len(route_names) or set(result_routes) != set(route_names):
            errors.append("physical iPhone Safari results must cover each tested route exactly once")
    if not nonempty(iphone.get("evidence_url")) or not iphone["evidence_url"].startswith("https://"):
        errors.append("physical iPhone evidence URL is missing or not HTTPS")
    if not sha_text(iphone.get("evidence_sha256")):
        errors.append("physical iPhone evidence SHA-256 is missing or invalid")

    hosting = gates.get("github_pages_hosting", {})
    if hosting.get("status") != "VERIFIED":
        errors.append("GitHub Pages hosting gate is not VERIFIED")
    limits = hosting.get("limits", {})
    measurements = hosting.get("measurements", {})
    if not isinstance(measurements.get("custom_actions_workflow"), bool):
        errors.append("custom_actions_workflow must be an explicit boolean")
    for field, limit in (
        ("source_repository_bytes", limits.get("source_repository_recommended_max_bytes")),
        ("published_site_bytes", limits.get("published_site_max_bytes")),
        ("deployment_duration_seconds", limits.get("deployment_timeout_seconds")),
        ("forecast_monthly_bandwidth_bytes", limits.get("soft_monthly_bandwidth_bytes"))
    ):
        value = measurements.get(field)
        if not isinstance(value, (int, float)) or not isinstance(limit, (int, float)) or value < 0 or value >= limit:
            errors.append(f"hosting measurement missing or at/over limit: {field}")
    builds = measurements.get("builds_last_hour")
    if not isinstance(builds, (int, float)) or builds < 0:
        errors.append("builds_last_hour measurement missing")
    elif not measurements.get("custom_actions_workflow") and builds >= limits.get("soft_builds_per_hour", 10):
        errors.append("build rate is at/over the soft limit for non-custom Actions publishing")
    if not nonempty(measurements.get("evidence_url")) or not nonempty(measurements.get("observed_on")):
        errors.append("hosting measurements need dated evidence URL")

    preservation = gates.get("production_asset_preservation", {})
    if preservation.get("status") != "VERIFIED" or not nonempty(preservation.get("receipt_url")):
        errors.append("production preservation gate/receipt is missing")
    assets = preservation.get("assets", {})
    for key in ("lessons_54", "ielts_1000_word_bank", "george_production_audio", "emma_production_audio", "privacy_sensitive_assets"):
        item = assets.get(key, {})
        if key == "lessons_54" and item.get("expected_count") != 54:
            errors.append("preservation must cover exactly 54 existing lessons")
        if key == "ielts_1000_word_bank" and item.get("expected_count") != 1000:
            errors.append("preservation must cover the separate IELTS 1,000-word bank")
        if not sha_text(item.get("before_sha256")) or not sha_text(item.get("after_sha256")):
            errors.append(f"preservation hashes missing for {key}")
        elif item.get("before_sha256") != item.get("after_sha256"):
            errors.append(f"protected production asset changed: {key}")

    deployment = gates.get("production_deployment", {})
    if deployment.get("status") != "VERIFIED":
        errors.append("production deployment gate is not VERIFIED")
    if not deployment.get("run_id") or deployment.get("deployed_commit_sha") != evidence.get("candidate_commit_sha"):
        errors.append("production deployment run/commit does not match the AI release candidate")
    if not nonempty(deployment.get("production_url")) or deployment.get("http_status") != 200 or not nonempty(deployment.get("deployed_at")):
        errors.append("production deployment URL, HTTP 200 or timestamp missing")
    if deployment.get("served_manifest_sha256") != evidence.get("final_ai_manifest_sha256"):
        errors.append("production site is not serving the final AI manifest")
    if not sha_text(evidence.get("final_ai_manifest_sha256")) or not nonempty(evidence.get("candidate_commit_sha")):
        errors.append("final AI manifest SHA/candidate commit missing")
    return errors

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--release", action="store_true", help="Require all AI-profile gates before release")
    parser.add_argument("--assert-blocked", action="store_true", help="Assert that staging is still safely blocked")
    args = parser.parse_args()
    shortlist = read(SHORTLIST_PATH)
    register = read(REGISTER_PATH)
    evidence = read(EVIDENCE_PATH)
    actual_blob_shas = {
        "shortlist_blob_sha": git_blob_sha(SHORTLIST_PATH),
        "review_tasks_blob_sha": git_blob_sha(TASKS_PATH),
        "ai_review_register_blob_sha": git_blob_sha(REGISTER_PATH)
    }
    errors = validate_ai_release(shortlist, register, evidence, release=args.release, actual_blob_shas=actual_blob_shas)
    if errors:
        for error in errors:
            print("FAIL:", error)
        return 1
    summary = register.get("summary", {})
    if args.release:
        print("PASS: AI-reviewed release gates verified. No independent human vocabulary review is claimed; real audio listening and physical iPhone Safari evidence are verified.")
    else:
        print(f"PASS: staging remains fail-closed; AI review {summary.get('ai_reviewed', 0)}/1,000; {summary.get('ai_reviewed_hold', 0)} HOLD; {summary.get('pending_ai_review', 0)} pending; no deployment claimed.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
