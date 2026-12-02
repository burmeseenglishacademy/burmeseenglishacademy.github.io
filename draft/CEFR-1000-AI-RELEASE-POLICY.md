# CEFR-1000 AI-reviewed release policy

**Status:** policy and gate design; not a release approval  
**Scope:** user-approved 1,000-total CEFR A1–C1 vocabulary project only  
**Chosen first-release profile:** AI-reviewed, with explicit disclosure that no independent human review is claimed

## 1. Review model

The first release may use AI-assisted editorial assessment instead of waiting for manual review. The separate AI register must cover all 1,000 entries and preserve the exact shortlist/task/source snapshots.

Every entry must be assessed for:

1. English definition accuracy and exact lexical sense
2. Fluent, context-appropriate Myanmar meaning
3. Original example grammar, naturalness and sense alignment
4. Source-backed exact-sense CEFR placement
5. Cross-level duplicate/sense conflicts
6. Historical WordNet/source-lineage risk
7. Named-entity and homonym risk
8. Unsubstantiated CEFR claims and source-access limitations

A release candidate requires 1,000/1,000 AI assessments and zero unresolved HOLD/REVISE items. Entries with missing source evidence, conflicting exact-sense levels or unclear Myanmar meaning remain held until the text/evidence is corrected and re-assessed. A publisher headword/POS marker must never be represented as exact-sense CEFR proof. A missing label is not evidence for any level.

The AI register is separate from the canonical shortlist and human-review task file. AI review must never populate human reviewer identities, signatures, independent-approval fields or canonical `release_approved` flags. AI assessment is not independent verification.

## 2. Audio: machine QA plus real listening signoff

The frozen list currently maps to 1,996 distinct UTF-8 text passages. For two voices this produces 3,992 unique MP3 assets, mapped to 2,000 headword/example uses per voice. Exact duplicate text may reuse the same audio file only when the mapping and checksum are explicit.

Before an AI-reviewed release, automated audio QA must:

- Generate every required George and Emma recording in British English from the final AI-reviewed text snapshot.
- Validate all expected text/voice mappings, unique asset counts, file existence and SHA-256 checksums.
- Probe codec, sample rate, channels, duration and file size; decode every file to detect corrupt/truncated media.
- Run an English speech-recognition model over all files and compare transcripts with the expected text. Low-confidence, missing, clipped or mismatched output remains blocked.
- Run pronunciation-risk checks for heteronyms, stress and known British-English exceptions; record unresolved cases as holds.
- Preserve source commit, model/version, generation parameters, ASR model/version, timestamps and machine reports.

Machine QA and ASR do not replace listening. Before release, a real listener must review all 3,992 unique George/Emma MP3 files, covering all 4,000 headword/example voice-use slots, and provide a dated signoff with reviewer identity, coverage, results, evidence URL and SHA-256. The release must not claim listening is complete until that evidence is verified. ASR is not proof of perfect pronunciation or accent.

## 3. Browser and mobile QA

Run the current release candidate through the automated desktop Chromium, desktop WebKit, mobile Chromium and mobile WebKit suites. All required suites must pass against the exact candidate commit and final AI-reviewed manifest. Preserve run IDs, job conclusions, logs and artifact references.

A real physical iPhone (not a simulator) Safari review is mandatory. Record the device model, iOS and Safari versions, tester identity, timezone-aware date, tested routes, pass/fail results, evidence URL and SHA-256. Automated mobile WebKit is not a physical iPhone and cannot substitute for this gate.

## 4. Hosting, preservation and deployment

These automated gates remain mandatory:

- Measure actual repository bytes and final published-site bytes against GitHub Pages limits.
- Record actual deployment duration, expected monthly bandwidth and build rate; retain dated evidence and headroom calculations.
- Generate before/after hashes for all 54 existing lessons, the separate IELTS 1,000-word bank, established George/Emma production audio and privacy-sensitive files. A path-only diff is not a substitute for a hash receipt.
- Build and test the final candidate without modifying protected production assets.
- Verify any authorised production deployment by run ID, deployed commit SHA, production URL, HTTP response and timestamp.

This policy does not authorise a merge, main-branch change, public deployment or production-asset modification during staging work. Those actions remain separately gated and must not occur while any required AI, audio, browser, hosting or preservation gate is missing.

## 5. Release labelling

A successful release under this profile must be labelled **AI-reviewed**. It must not be described as independently human-reviewed or human-approved for vocabulary content. Real audio listening and physical iPhone Safari testing may be claimed only after their separate evidence gates pass. Publish AI coverage and disclose that ASR is machine QA, not a substitute for the required listening signoff.

## 6. Current baseline

As of 2 December 2026:

- AI review: 85/1,000 completed; all 85 are HOLD; 915 pending; 0 release-eligible. C1 is 40 reviewed/40 HOLD/160 pending.
- A2 cross-publisher tranche: 15 entries source-bound to the dated Cambridge/Oxford packet; all fifteen remain HOLD.
- Independent human approvals: 0/1,000.
- Final George/Emma candidate audio: not yet generated.
- Machine ASR audio QA: not yet implemented or run.
- Automated staging browser regression: latest verified matrix passed 20/20 tests on staging commit `c7c5fe8b42b2d3d2d7a941f4fd9b8541aa8578ab` (run `46811140782`, 16/16 jobs); this is staging QA, not final AI-candidate regression.
- Hosting measurements, formal preservation hashes and production deployment: not verified.

The current release state is **STAGING ONLY — NOT RELEASE READY**.


## 7. Automated AI-profile gate

A separate staging-only validator evaluates the AI-reviewed vocabulary profile without weakening the legacy human-gated vocabulary workflow. It requires 1,000 AI pass entries with zero pending/HOLD, machine-checked George/Emma British-English audio and ASR, real listening signoff for all unique files and voice-use slots, exact-candidate desktop/mobile regression, a separate physical iPhone Safari review, measured Pages headroom, before/after protected-asset hashes and a confirmed deployment. Independent human vocabulary review is not required for this first AI-reviewed profile, but the absence of that review must be disclosed. The gate performs no merge, deployment or production writes.


- Latest verified AI-register integrity: run [46836657694](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46836657694) passed with 75 source-bound AI assessments (75 HOLD, 925 pending), including the C1 third-tranche tests/audit; no human or release approvals were written.
- Latest AI-profile staging preflight: run [46838554520](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46838554520) passed AI source-binding integrity, all five CEFR structural jobs and the fail-closed staging assertion with 75 AI assessments (75 HOLD, 925 pending). The AI gate's 17 adversarial release tests passed; the final release-verification job was skipped. Real listening signoff, physical iPhone Safari evidence, final-candidate browser regression, hosting measurements, preservation hashes and deployment remain unverified.
- The AI gate verifies the exact Git blob SHAs for the frozen shortlist, independent-review task file and AI register before evaluating release evidence. The corrected preflight passed on commit `e1d613a7a21d8f6190af341dcab00ef6c7d885c8`.
