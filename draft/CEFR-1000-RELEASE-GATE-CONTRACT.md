# CEFR-1000 release-readiness contract

This is a staging-only description of the repository's existing QC controls. It applies to the user-approved 1,000-total CEFR A1–C1 project, not the superseded 5,000-word plan. No workflow described here merges, publishes, changes `main`, changes GitHub Pages settings or deploys.

## Existing automated safeguards

- `.github/workflows/cefr-1000-five-level-structural-qa.yml` runs five parallel A1/A2/B1/B2/C1 matrix jobs using `scripts/cefr-1000-level-structural-qa.cjs`. It also runs provisional-intake refusal tests, author-side A1 research audits and a release-veto regression. Passing this workflow is structural QA only, not approval.
- `.github/workflows/cefr-1000-go-live-qc-gate.yml` runs source-note provenance checks, extensive exact-sense/CEFR conflict audits, launch-readiness report/self-tests and a protected-production-assets diff. Its optional full-QC dispatch remains a check only; it has no deployment step.
- `.github/workflows/cefr-browser-regression.yml` covers Chromium/WebKit desktop and mobile browser emulation, including the isolated prerecorded CEFR audio UI. Emulation is not a physical iPhone.
- `.github/workflows/cefr-1000-preservation-guard.yml` and `tools/verify_cefr_protected_baseline.py` compare protected learning, IELTS, audio and privacy paths against `origin/main`.
- `tools/validate_cefr_release.py` checks final-manifest shape, human-review flags, source references and (when requested) actual audio file existence/decoding. A pass does not prove real listening or independent review.
- `tools/audit_cefr_1000_launch_readiness.py` is the current release-evidence ledger auditor. It reads `draft/CEFR-1000-RELEASE-EVIDENCE.json`, the separate `draft/CEFR-1000-APPROVED-RELEASE.json` and the named research/conflict packets. It can report blockers without claiming the truth of human attestations.
- `scripts/cefr-1000-release-readiness-gate.cjs` is an additional stricter legacy schema guard that expects separate `draft/CEFR-1000-APPROVED-RELEASE-MANIFEST.json` and `draft/CEFR-1000-INDEPENDENT-RELEASE-EVIDENCE.json` files. Those files are not present; do not treat that guard as passed or manufacture those files merely to satisfy it.

The new A1 packet `draft/CEFR-1000-EVIDENCE-2026-11-30-A1-YES-TO-NOT-EXACT-SENSE-TRIAGE.md/.json` is checked by `tools/validate_cefr1000_evidence_notes.py` against the frozen shortlist and review-task provenance. This is author-side research integrity only.

## Required approved manifest and independent word receipts

The canonical final dataset path in the current ledger is `draft/CEFR-1000-APPROVED-RELEASE.json`. It must contain exactly 1,000 final records, exactly 200 at each level, globally unique headwords, canonical POS/sense identities, English definition, fluent Myanmar meaning and original grammatical example. It must preserve the original task/source provenance; any replacement or retiering needs a documented independent exact-sense decision, not a guessed CEFR label.

The current ledger's `independent_word_review_receipts` must cover every approved `(level, word)` exactly once. Each receipt must bind to the final visible content using `reviewed_content_sha256` (the current audit hashes `word`, `level`, `part_of_speech`, `english_definition`, `burmese_meaning` and `example_sentence`). Its `checks` must include all four stages:

- `english_sense`
- `myanmar_meaning`
- `original_example`
- `sense_specific_cefr`

Each stage needs a dated result, a named non-automated independent human editor/linguist, notes and a reviewer-attestation URL. English and CEFR stages require a directly observed publisher dictionary entry for the exact headword and exact sense; an Oxford word/POS list, a search snippet, dictionary presence or an unlabelled sense is not a source-specific CEFR label. The CEFR source must identify the exact approved level and provide a short source quotation/locator. The reviewer must be distinct from the content author. Myanmar signoff must be by a genuinely fluent/native/professional Myanmar reviewer, not inferred from a bilingual draft or an automated translation.

## British George/Emma audio and actual listening

For every approved headword and every original example sentence, both production voices are required: `bm_george` and `bf_emma`. Audio is keyed by exact text, so byte-for-byte identical example strings may share the same same-voice recording; cross-voice or different-text reuse is forbidden. The current provisional 1,000 entries contain 1,000 unique headwords and 996 unique example strings: **1,996 distinct texts × 2 voices = 3,992 distinct voice/text assets**. Recalculate this exact set from the final approved manifest before release; do not carry forward the provisional count if wording changes.

CEFR audio must live under the separate `cefr-audio/{voice}/` namespace and be indexed by `cefr-audio-manifest.js`. The protected production `audio/` directory and `audio-manifest.js` must remain byte-for-byte unchanged. `cefr-vocabulary.js` must play the prerecorded CEFR asset selected from this separate manifest; it must not silently fall back to browser text-to-speech. The ledger's `audio_listening_receipts` must cover the exact distinct text/voice set without duplicates, include an independent listener, author separation, review date, notes, the recording SHA-256, exact `voice_id`, `locale: "en-GB"`, generator provenance URL and separate listening-evidence URL. It must match the actual immutable MP3 bytes under `cefr-audio/`. A file existing, a generated file, a successful HTTP request, waveform inspection or a synthetic fixture is not real listening. A human must listen to the complete headword and complete example for each voice and sign off.

## Browser/mobile and physical iPhone

The ledger must include four successful, manifest-hash-bound browser profiles: `desktop-chromium`, `desktop-webkit`, `mobile-chromium`, `mobile-webkit`. Each needs a real Actions run URL, named human reviewer, date, notes and the exact approved dataset SHA-256. This covers automated browser/mobile regression, not physical-device certification.

`physical_iphone_safari_check` must identify an actual physical iPhone, model, iOS version, Safari version, reviewer, date, evidence URL, the exact approved dataset SHA-256 and explicit confirmation that both British voices were listened to. Simulator or iPhone emulation cannot satisfy this gate.

## GitHub Pages hosting limits

The ledger's `hosting_limits_check` must be measured against the exact approved dataset and production commit, include the artifact SHA-256, official policy URL, measurement method, human reviewer, date and real Pages Actions run URL.

Current official guardrails: published site max 1 GB; source repository recommended size 1 GB; Pages deployment timeout 10 minutes; monthly bandwidth soft limit 100 GB; native Pages builds soft limit 10/hour (custom Actions publishing is exempt from that build-frequency limit); Actions Pages artifact upload cap 10 GB. The final measurement must include all CEFR audio and the actual deploy artifact, not an estimate based only on the existing production site.

Official reference: https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits

## Production preservation and confirmed live deployment

Before release, verify unchanged production paths against `main`: the 54-lesson catalogue, separate 1,000-word IELTS bank, George/Emma production audio manifest and files, player/integration code, privacy tools/policy and site configuration. The protected baseline comparison is a read-only pre-deployment check. New CEFR recordings are kept outside `audio/` in `cefr-audio/`, so the complete existing production audio tree can remain hash-identical to `main`; this is not proof of user-facing QA or live deployment.

The ledger's `protected_production_assets_check` must be independently documented and tied to the exact production commit. `production_deployment_confirmation` must be a separate post-deployment receipt for `https://burmeseenglishacademy.github.io/`, with the exact live commit, approved manifest SHA-256, human reviewer, timestamp and notes. The audit's after-deployment mode must confirm the live site; a staging commit, successful workflow or expected URL is not deployment evidence.

## Current evidence boundary

The first-pass shortlist and review tasks remain frozen, with all 1,000 entries on editorial hold and 0 independently approved. The staging report records 200 written first-pass entries per level and 0 independently checked entries per level. The current CEFR audio target is 3,992 distinct voice/text assets (1,996 unique texts × two voices), with 0 generated and 0 human-listening signoffs. The A1 source packet is author-side only; it does not populate review receipts, audio receipts, browser/device signoffs, hosting clearance, protected-asset signoff or production deployment evidence.

Until the current ledger auditor reports every required gate complete against the final approved manifest and the live production deployment is independently confirmed, remain on `cefr-5000-bilingual-qa-staging` only.


## Explicit row-level editorial-hold and release-approval flags

The frozen provisional shortlist must retain `editorial_hold: true` and `release_approved: false` for every unapproved row. An author-side source note, search-indexed dictionary snippet, automated test, self-assessment or generated audio file cannot lift that hold.

Every row in a future approved release manifest and browser dataset must explicitly carry `editorial_hold: false` and `release_approved: true`. These are separate final-state assertions, not substitutes for the per-dimension independent English, fluent Myanmar, original-example and exact-sense CEFR receipts. The Node release-manifest gate, Python release-data validator and browser UI gate all enforce the explicit booleans. A missing field is a failure, not an implicit approval.

The browser data must also declare the exact `targets` object `{A1: 200, A2: 200, B1: 200, B2: 200, C1: 200}`; the UI counts the actual entries independently. The empty staging placeholder remains `UNVERIFIED_DRAFT_DO_NOT_PUBLISH`.
