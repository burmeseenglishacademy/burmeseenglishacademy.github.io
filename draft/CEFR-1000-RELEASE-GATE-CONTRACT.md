# CEFR-1000 release-gate evidence contract

This contract applies only to the user-approved 1,000-total CEFR A1–C1 project. It does not authorize a deployment. The staging workflow is read-only and has no production deploy job.

## Structural invariants

- The provisional shortlist and independent-review tasks each contain exactly 1,000 records: exactly 200 at each of A1, A2, B1, B2 and C1.
- Headwords are unique across all 1,000 records (case/whitespace normalized). No silent cross-level duplicates.
- Each review task maps one-to-one to a shortlist headword, level and part of speech.
- All provisional shortlist entries remain on editorial hold. All `reviewed_*` and `release_approved` flags remain false; review tasks remain pending until a human independently signs a receipt.
- Structural CI is five parallel jobs, one per CEFR level. Passing structural CI is not editorial approval.

## Independent word-review receipt

The release evidence `independent_word_review_receipts` must contain exactly one unique receipt for every final approved-manifest task ID. Required fields:

- `receipt_id`, `task_id`, `headword`, `level`, `part_of_speech`
- `content_sha256`: SHA-256 of the UTF-8 string `english_definition + "\n" + burmese_meaning + "\n" + example_sentence` from the approved manifest.
- `reviewer_identity`, `reviewer_role`, `myanmar_proficiency` (`fluent`, `native` or `professional`), `independence_attestation: true`, `conflict_of_interest: false`, `signed_at` (ISO date/time).
- `checks.english`, `checks.myanmar`, `checks.example` each contain `status: "PASS"` and substantive `notes`.
- `checks.cefr` contains `status: "PASS"` and at least one source object with HTTPS `url`, `source_name`, `observed_on`, `level` matching the manifest, `part_of_speech` matching the manifest, non-empty `exact_sense`, and `exact_sense_matches: true`.

The project author account `waiyanlinyuwai-cpu` cannot be the independent reviewer. Author-side research packets, automated linting, self-assessment, empty receipts or unsigned reviewer assignments do not count.

## Full British audio and real listening receipts

For every final manifest task, `audio_listening_receipts` must cover all four combinations:

- George / headword
- George / example
- Emma / headword
- Emma / example

That is 4,000 unique receipts for 1,000 words. Each receipt must include `task_id`, `voice`, `asset_type`, local `asset_path`, `asset_sha256`, `text_sha256`, `generated_at`, `generator`, `listener_identity`, `listened_at`, `listening_method: "human_playback"`, `verdict: "PASS"` and notes. The asset must exist in the checked-out site and match its SHA-256. `text_sha256` must match the exact headword or example text. The listener cannot be the project author. Synthesis completion, MP3 integrity, browser mocks or a file existing are not real listening signoff.

## Automated browser/mobile regression

`automated_browser_checks` must contain passing, commit-bound evidence for all four profiles:

- `chromium-desktop`
- `webkit-desktop`
- `chromium-pixel7`
- `webkit-iphone13-emulation`

Each receipt needs `result: "PASS"`, `tested_at`, a 40-character `tested_commit_sha`, `workflow_run_id`, HTTPS `workflow_run_url`, and true checks for CEFR route/content, George/Emma audio selection, all 54 lessons, the separate 1,000-word IELTS bank and privacy. Emulation is not a physical iPhone.

## Physical iPhone Safari

`physical_iphone_safari_check` must identify `physical_device: true`, an actual iPhone model, Safari, iOS and Safari versions, a tested commit SHA, timestamp, independent tester, `result: "PASS"`, evidence URLs and passing checks for CEFR vocabulary, real George and Emma audio, lesson navigation, IELTS and privacy. Simulator/emulator screenshots cannot satisfy this gate.

## GitHub Pages hosting and protected production assets

`hosting_limits_check` must be an actual measured GitHub Pages assessment with a verifier, timestamp, evidence URLs and these measured values: published site bytes, source repository bytes, deployment duration, monthly bandwidth estimate, builds in the busiest hour and whether a custom Actions publishing workflow is used.

Current documented GitHub Pages guardrails: published site max 1 GB; deployment timeout 10 minutes; soft bandwidth limit 100 GB/month; soft limit 10 builds/hour (the build-frequency limit does not apply to a custom Actions publishing workflow); recommended source-repository size 1 GB. Measure the full final site including all CEFR audio; do not extrapolate from the current production build.

`protected_production_assets_check` must be a signed PASS comparison against `main`, with base/staging SHAs, evidence URLs, and exact unchanged hashes for `content.js`, `ielts-vocabulary-data.js`, `audio-manifest.js`, `audio-player.js` and `audio-integration.js`. It must confirm 54 lessons, 1,000 IELTS entries, the existing 2,326 George and 2,326 Emma production audio assets, and privacy regression. The staging workflow independently diffs these protected paths against `origin/main` and runs the existing production static/browser suites.

Official limits: https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits

## Two-stage release boundary

- `--predeploy` checks every editorial, audio, browser, physical-device, hosting and protected-asset gate. It must pass before a human initiates any production release. Evidence status must be `READY_FOR_DEPLOYMENT`.
- `--postdeploy` repeats those checks and additionally requires a production deployment confirmation with `environment: "production"`, `deployed_ref: "main"`, deployed SHA, deployment run ID/URL, HTTPS production URL, HTTP 200, live approved-manifest SHA, timestamp and verifier. Evidence status must be `LIVE_CONFIRMED`.
- The staging workflow never merges, publishes, modifies `main`, changes GitHub Pages settings or deploys. A successful structural/browser CI run is not permission to publish.
- Until every required receipt and the real production confirmation exist, status stays blocked and the project stays on staging.
