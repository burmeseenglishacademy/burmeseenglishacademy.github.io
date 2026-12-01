# CEFR-1000 staging report — 2026-12-01

**Scope:** The user-approved **1,000-total** A1–C1 project only. This report does not revive the superseded 5,000-word plan.  
**Branch:** `cefr-5000-bilingual-qa-staging`  
**Latest fully verified staging snapshot (before this report-only addendum):** `dde40989d4307fdbfd93e3de5b3b86254b115bc6`. **Latest B1 research/audit code commit (not yet CI-verified):** `8086a14311deb1f2a50811e8d7ba725b2c41c427`. **Latest B2 research/workflow commit (not yet CI-verified):** `26365533772f1431ad0ab970e29ab3ff403a6600`. **Staging structural checks:** [run 46633015330 — 8/8 jobs succeeded](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46633015330). **Browser/mobile and adversarial QA:** [run 46633015452 — 15/15 jobs succeeded, including desktop/mobile Chromium and WebKit](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46633015452). **Five-level structural QA:** [run 46633015563 — 15/15 jobs succeeded](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46633015563). **Independent evidence gate:** [run 46633015468 — controlled denial verified](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46633015468). **Go-live documentary QC:** [run 46633015397 — 1/1 report-only blocker audit succeeded](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46633015397); no deployment occurred.
**Disposition:** STAGING ONLY — NOT APPROVED FOR PUBLICATION.

## Exact inventory and review counts

| CEFR level | First-pass written | Independent English | Independent Myanmar | Independent examples | Independent exact-sense/CEFR | Fully checked / approved |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| A2 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| B1 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| B2 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| C1 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| **Total** | **1,000/1,000** | **0/1,000** | **0/1,000** | **0/1,000** | **0/1,000** | **0/1,000** |

All 1,000 remain on editorial hold. All review-task dimensions remain `PENDING`; reviewer identities, independent decisions and approval flags remain unset/false. The 16-record Cambridge source register remains author-side research only. The current review-task blob is `d359cbe47e4ea334fa931efe3fbdde0fa1214928`; it contains 67 tasks with 141 dated author-side source URLs (A1 2 tasks/2 URLs; A2 2/2; B1 15/17; B2 6/21; C1 42/99). These are source leads, not direct publisher verification or independent signoff. The shortlist blob remains `475e68ae17ab97bd937e73e5ce4794e0dcd76551`.

## Source-supported research added

- The 16-record Cambridge register remains a search-indexed author-side evidence set: 13 explicit Cambridge CEFR labels, 11 matching the provisional level, 2 mismatches, and 3 records without an explicit Cambridge CEFR label. Direct page access limitations and observation dates remain recorded.
- Added `draft/CEFR-1000-EVIDENCE-2026-12-01-CROSS-PUBLISHER-LEVEL-CONFLICTS.md` and Oxford secondary observations for six high-risk headwords:
  - **impact:** Cambridge B2 exact effect sense and Oxford B2 noun list challenge provisional B1.
  - **analysis:** Cambridge B2 exact process sense conflicts with Oxford B1 noun-list evidence.
  - **sustainable:** Cambridge C1 environmental sense conflicts with Oxford B2 adjective list.
  - **alacrity:** Oxford 3000 A2 is a strong challenge to provisional C1.
  - **obfuscate:** Oxford supports the formal deliberate-obscuring verb sense, but the consulted entry supplies no CEFR band; C1 remains unsupported.
  - **affable:** Oxford's Personal qualities topic page displays C2 beside the exact adjective; an earlier author-side dismissal of that tag was corrected. Human adjudication is still required.
- These are dated publisher search-result observations, not direct page inspection or independent approval. No shortlist CEFR level was changed and no review task was approved.

## Second publisher exact-sense research batch — 2026-12-01

Added `draft/CEFR-1000-EVIDENCE-2026-12-01-SECONDARY-EXACT-SENSE-TRIAGE.md` and recorded dated publisher URLs in eight matching C1 review tasks. The updated review-task blob is `b1272a7a74b885547d7feb7b10574ed3cce7bf0a`; the 1,000-entry shortlist blob remains `475e68ae17ab97bd937e73e5ce4794e0dcd76551`.

| Task | Headword / exact POS sense | New author-side source finding | Status |
|---|---|---|---|
| CEFR1000-C1-0840 | integrity — noun, honesty | Cambridge C2 vs Oxford Personal qualities C1 | Hold; cross-publisher tension |
| CEFR1000-C1-0842 | legitimate — adjective, lawful/reasonable | Cambridge C2 vs Oxford Permission/Law C1 | Hold; cross-publisher tension |
| CEFR1000-C1-0813 | municipal — adjective, town/city government | Cambridge C1 + Oxford Buildings C1 | Hold; C1 alignment lead |
| CEFR1000-C1-0827 | burden — noun, difficult responsibility | Cambridge C1 + Oxford Difficulty/failure C1 | Hold; C1 alignment lead |
| CEFR1000-C1-0802 | trigger — verb, cause an event/reaction | Oxford exact verb sense B2; Cambridge US extract says Intermediate but gives no CEFR band | Hold; C1 challenged |
| CEFR1000-C1-0801 | tribute — noun, respectful act/statement | Cambridge C2; Oxford exact sense but no observed band | Hold; C1 challenged |
| CEFR1000-C1-0924 | bias — noun, unfair preference | Cambridge C2; Oxford noun extract unbanded; Oxford C1 tag belongs to the separate verb | Hold; C1 challenged and POS risk |
| CEFR1000-C1-0824 | warrant — noun, legal document | Oxford Law and justice C1; Cambridge confirms sense without observed band | Hold; single-publisher C1 lead |

**Evidence limitation:** publisher results were search-indexed extracts observed on 2026-12-01. Direct Cambridge/Oxford page opens returned HTTP 403 in this run. These are not direct page inspections, independent receipts or reviewer signoffs. The report note records exact URLs, selected sense/POS, example-grammar observations and unapproved Myanmar wording directions. No shortlist level or bilingual field was changed.

The task update changed only `source_evidence_urls` and `source_observed_on` for these eight tasks. All 1,000 review tasks remain pending, all approval fields remain false, and the per-level counts remain 200 written / 0 independently checked. The historical WordNet/synset audit and named-entity/homonym screening remain open.

## CI evidence

All listed runs completed successfully. Run links expose the job conclusions and logs.

| Workflow | Run / result | Validated commit |
|---|---|---|
| Five-level structural QA (A1–C1, parallel jobs) | [46475163373 — 9/9 jobs passed](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46475163373) | `8cb72620` |
| Staging structural QA and adversarial regressions | [46475163375 — 11/11 jobs passed](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46475163375) | `8cb72620` |
| Go-live documentary QC (report-only; no deployment) | [46475163380 — 1/1 job passed](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46475163380) | `8cb72620` |
| Independent evidence gate | [46474907701 — 1/1 job passed](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46474907701) | `d199ea0c` |
| Staging structural checks | [46474907809 — 8/8 jobs passed](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46474907809) | `d199ea0c` |
| Staging structural QA | [46474907936 — 14/14 jobs passed](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46474907936) | `d199ea0c` |
| Review-selection structural QA | [46474084102 — all jobs passed](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46474084102) | `ff2017bd` |
| Source-scope guard | [46474084145 — 1/1 job passed](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46474084145) | `ff2017bd` |
| Provisional and release-gate regressions | [46473625591 — 5/5 jobs passed](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46473625591) | `6cfdfe97` |
| Release-gate adversarial regression | [46473625380 — 5/5 jobs passed](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46473625380) | `6cfdfe97` |

The latest go-live QC log reports: provisional written counts 200 per level; independent English, Myanmar, examples, exact-sense/CEFR and fully checked counts all 0 per level; both-voice listening 0 per level; actual production confirmation `False`. It records these explicit blockers:
- no separately independently approved 1,000-entry release manifest;
- 0 of 1,000 independent word-review packets recorded;
- the release candidate has not been formally approved.

The go-live workflow is a documentary gate only. Its success means the blockers were truthfully detected and recorded, not that release is ready. The CI also reports that protected production assets were untouched by the staging migration.

### Superseded failing runs and repairs

Earlier failures were retained in Actions history and were not treated as passes:

- Runs [46473625488](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46473625488), [46473625491](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46473625491), [46473625271](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46473625271), [46473625420](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46473625420), [46473625226](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46473625226) and [46473625395](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46473625395) exposed inconsistent treatment of author-side source leads, stale task-blob pins and an incomplete synthetic release-gate fixture. The source-lead validators, packet provenance and fixture were corrected in the subsequent staging commits.
- Runs [46474907805](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46474907805), [46474907838](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46474907838) and [46474907692](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46474907692) exposed one remaining test expectation mismatch: the audit correctly rejected a swapped task ID with a `task level/headword binding` error, but the test did not accept that diagnostic. The test assertion was corrected in commit `8cb72620fb89836b0d29900717ea9dccecf835ef`; the corresponding latest five-level, staging and go-live runs above then passed.

## Remaining mandatory release gates

1. Genuine independent human review of all 1,000 entries: English definition, fluent Myanmar meaning, original-example grammar and source-backed exact-sense CEFR decision, with reviewer identity and evidence.
2. Full British George and Emma audio for every headword and example, followed by real listening and per-item signoff. The final shortlist currently has **0 generated audio and 0 listening signoffs**; existing production audio was not changed.
3. Browser and mobile regression on the actual release candidate.
4. Real physical iPhone Safari review evidence; no such evidence is recorded.
5. Actual GitHub Pages artifact-size, bandwidth and deployment measurements against the configured limits. The limits and custom-Actions exception are covered by regression tests, but actual release measurements are not supplied.
6. A confirmed production deployment of the approved commit, with independently verifiable live-site evidence.
7. Final production-preservation evidence for the 54 lessons, separate IELTS 1,000-word bank, established George/Emma production audio and privacy assets.

## Change boundary

This work stayed on `cefr-5000-bilingual-qa-staging`. It changed only staging draft/evidence, validation scripts and tests. It did not merge, publish, alter `main`, change the 54 lessons, modify the separate IELTS bank, replace production George/Emma audio, change privacy assets, or deploy the CEFR-1000 project.

**Release decision:** remain on staging. Do not publish or merge until every independent review, audio/listening, browser/mobile, physical iPhone Safari, hosting, production-preservation and live-deployment gate is genuinely evidenced.


## CI evidence freshness boundary after the second research batch

The following existing Actions runs were independently re-opened during this audit and their actual job conclusions/logs inspected:

- [46475163373 — Five-level structural QA](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46475163373): **9/9 jobs succeeded**. The five level jobs each reported 200 provisional entries, 200 matching review tasks, 0 independently verified, and `STRUCTURAL_ONLY_NOT_APPROVAL`. The A1/A2/B1/B2/C1 lanes all retained the 200-per-level counts. The release-veto log explicitly rejected launch for missing independent reviews, full George/Emma audio/listening and device QA.
- [46475163375 — Staging structural QA](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46475163375): **11/11 jobs succeeded**. The logs show all 20 corruption/forgery cases rejected in the intake regression and the per-level structural/adversarial suites completed without test failures. The inspected tests include rejection of missing Myanmar fields, missing review flags, altered provenance, fabricated signoffs and attempts to pass a release without external evidence.
- [46475163380 — Documentary launch gate](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46475163380): **1/1 job succeeded** as a report-only blocker check. Its log reports 214/214 synthetic source/bilingual/provenance/approval mutations rejected; 200 written per level; independent English, Myanmar, examples, exact-sense CEFR and fully checked all 0 per level; both-voice listening 0; actual production confirmation false. It explicitly blocks the missing independently approved manifest, real listening receipts, desktop/mobile regression, physical iPhone Safari evidence, measured Pages limits, production-preservation evidence and formal release approval. The log also confirms protected production assets were untouched.

These three historical runs validate commit `8cb72620fb89836b0d29900717ea9dccecf835ef`, not the later evidence-only commits. At the time this earlier section was written, no newer push-run had been retrieved. That limitation was subsequently resolved; see the latest revalidation section below. Do not use these historical runs as evidence for newer commits.

The inspected logs also show GitHub's Node.js 20 deprecation warning for actions/checkout@v4 and actions/setup-python@v5 while the runner forces Node.js 24. This is not a failed job in the cited runs, but should be addressed in a future workflow-maintenance pass.


## Latest source research, provenance repairs and CI evidence — 2026-12-01

### New exact-sense and lexical-unit research

Added two held C1 records in:

- `draft/CEFR-1000-EVIDENCE-2026-12-01-C1-NAVAL-TREASURY-EXACT-SENSE-NAMED-ENTITY-TRIAGE.md`
- `draft/CEFR-1000-EVIDENCE-2026-12-01-C1-NAVAL-TREASURY-EXACT-SENSE-NAMED-ENTITY-TRIAGE.json`

Both are author-side search-result observations dated 2026-12-01. Direct publisher pages were not opened in this pass; the packet explicitly records that limitation and does not claim independent verification.

| Task | Provisional C1 item | Publisher observation | Required adjudication |
|---|---|---|---|
| CEFR1000-C1-0814 | **naval** — adjective, navy-related | Cambridge exact adjective entry: C2; Oxford exact entry: War and conflict C1 | Genuine C1/C2 publisher conflict for the same adjective sense; no automatic retiering |
| CEFR1000-C1-0822 | **treasury** — noun, government finance department | Cambridge confirms the government-department sense but no visible CEFR label; Oxford's **“the Treasury”** government-department sense carries Money C2 | C1 challenged, but first resolve whether the intended lexical unit is a named, capitalised institution or a generic lower-case noun; do not conflate the separate storehouse sense |

English/example triage: the frozen **naval** definition and “The port hosts an annual naval exercise” example match the adjective sense and are grammatical. **Treasury**'s definition matches a government department, but “The treasury released…” may not match the publisher surface form **“the Treasury”**; capitalisation, article, country scope and example must be decided by an independent reviewer.

Myanmar triage (unapproved only): **naval** — “ရေတပ်ဆိုင်ရာ”; **treasury** — “အစိုးရဘဏ္ဍာရေးဌာန”. Neither is an independent fluent-Myanmar signoff. The packet records no WordNet version/synset and prohibits WordNet-derived CEFR inference; the historical WordNet and project-wide named-entity audits remain open.

The earlier ten-task C1 Cambridge packet also remains held: its publisher observations challenge provisional C1 for **racism** (B2), **signature** (B1), and **diverse** (B2), while **abortion** has matching C1 evidence. Other C1 entries retain their own exact-sense limitations. These are source leads, not decisions.

### Provenance and fail-closed audit repairs

The review-task blob remains `b1272a7a74b885547d7feb7b10574ed3cce7bf0a`; the 1,000-entry shortlist blob remains `475e68ae17ab97bd937e73e5ce4794e0dcd76551`. The A1 pronoun/determiner packet, C1 tenth-four Oxford packet and C1 Cambridge 0801–0810 packet were rebound to the current review-task blob after the review-task metadata refresh. The C1 Cambridge Markdown note was updated to match that provenance.

Added `tools/audit_cefr1000_c1_naval_treasury.py` and `tests/test_cefr1000_c1_naval_treasury.py`. The auditor binds both rows to frozen shortlist/task identities and source blobs, exact headword/POS/surface forms, dated publisher URLs and CEFR scopes; rejects invented direct-page access, WordNet-derived CEFR and approval; and requires the treasury named-entity/capitalisation review to remain open. Adversarial tests cover false CEFR alignment, source-form substitution, false direct-page claims, forged approval, wrong headword, missing named-entity risk, stale task provenance and the Git blob NUL separator.

The go-live workflow now runs this report-only audit and its test file. It does not approve or deploy anything.

Earlier failures were not hidden:
- `46498297973` / `46498297644` exposed a stale C1 Cambridge packet task-blob pin. The packet and note were rebound; subsequent run `46498888553` passed the documentary gate.
- `46499193862` and `46499193897` exposed the new note's missing literal “not independent signoff” disclaimer. The note and validator were corrected; later run `46499764145` passed.
- `46499387892` exposed an incorrect Git blob SHA header in the new naval/treasury auditor. The NUL separator was fixed and a regression test added; the latest structural and go-live runs below passed.

### Exact-head CI evidence

The following two runs checked commit `f016cf584af043fd0c2dc28ea8d40551fcf3a7bd` and their actual job conclusions/logs were inspected:

- [46500180553 — CEFR-1000 staging structural QA](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46500180553): **11/11 jobs succeeded**. All five A1/A2/B1/B2/C1 structural lanes passed; all five adversarial regression lanes passed. The inspected A1 adversarial job completed **306 tests — OK**. Structural success means inventory/provenance/hold checks only, not independent approval.
- [46500180524 — CEFR 1000 go-live evidence QC](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46500180524): **1/1 job succeeded** as a documentary blocker gate. The new naval/treasury audit step passed, as did the protected-production-assets SHA comparison against `main`. The log still reports 200 written per level, 0 independent English/Myanmar/example/CEFR checks per level, both-voice listening 0, production confirmation false, and blocks the missing approved manifest, real listening, physical iPhone Safari, actual hosting measurement and formal release approval. The success is not launch approval.

The run also confirmed that Pages policy guards cover 1 GB artifact size, 100 GB bandwidth, 600-second deployment and the native 10-builds/hour limit, with the custom Actions exception scoped. These are policy/guard checks only; an actual release build size/bandwidth measurement is still missing.

### Current exact inventory and release evidence

| CEFR | First-pass written | Independent English | Independent Myanmar | Independent examples | Independent exact-sense/CEFR | Fully checked / approved |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| A2 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| B1 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| B2 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| C1 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| **Total** | **1,000/1,000** | **0/1,000** | **0/1,000** | **0/1,000** | **0/1,000** | **0/1,000** |

The CEFR-only audio manifest still has an empty `clips` object and the `cefr-audio/` directory contains **0 files**. The current provisional texts comprise 1,000 unique headwords plus 996 unique example strings = 1,996 distinct texts; two voices require **3,992** assets. Generated CEFR audio remains 0; actual listening signoffs remain 0. The protected production audio manifest and production audio files were not changed.

The release evidence ledger remains `BLOCKED_PENDING_INDEPENDENT_QC_DO_NOT_PUBLISH`. It contains 0 independent word receipts, 0 audio-listening receipts, 0 release browser/mobile receipts, no physical iPhone Safari evidence, no actual release hosting measurement and no production deployment confirmation. The separate independently approved 1,000-entry release manifest does not yet exist.

### Branch and production boundary

All changes were made only on `cefr-5000-bilingual-qa-staging`; the branch name was retained. The branch was unprotected when checked (`protected=false`), and `main` was not written to. The automated read-only preservation check passed, but final human production-preservation signoff remains unrecorded. No merge, publication or deployment occurred. The 54 lessons, separate IELTS 1,000-word bank, established George/Emma production audio and privacy assets remain protected.

**Disposition remains STAGING ONLY.** Independent human review, complete George/Emma audio generation and real listening, browser/mobile release regression, physical iPhone Safari evidence, actual hosting measurement, final production-preservation signoff, an approved manifest and confirmed live deployment are all still mandatory.


## Latest C1 four-word research and verified staging revalidation — 2026-12-01

### Four additional exact-sense observations

Added the author-side packet and readable note:

- `draft/CEFR-1000-EVIDENCE-2026-12-01-C1-FOUR-UNLABELLED-CEFR-TRIAGE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-01-C1-FOUR-UNLABELLED-CEFR-TRIAGE.md`
- Read-only auditor: `tools/audit_cefr1000_c1_four_unlabelled.py`
- Adversarial tests: `tests/test_cefr1000_c1_four_unlabelled.py`

The four held C1 rows are **circumspect** (CEFR1000-C1-0933), **equanimity** (CEFR1000-C1-0984), **tenacious** (CEFR1000-C1-0963) and **ubiquitous** (CEFR1000-C1-0964). Cambridge and Oxford search-result extracts support the selected adjective/noun senses and the packet records eight publisher entry URLs, exact POS, observation date 2026-12-01, source-result references, direct-open attempts and provenance. All eight direct publisher page attempts returned HTTP 403; the Oxford CEFR methodology page attempt also returned HTTP 403. No explicit CEFR label was visible in these eight entry extracts. The C1 placements therefore remain **unsubstantiated by this batch**; no CEFR label was invented and no row was re-tiered.

The note also records author-side Myanmar alternatives and grammar/collocation triage for each frozen original example. These are editorial suggestions, not fluent-Myanmar approval. A mechanical scan found each of the four headword spellings exactly once in the 1,000-entry shortlist; this is not semantic-sense adjudication. No WordNet version or synset was supplied; historical WordNet and project-wide named-entity audits remain open.

The shortlist blob remains `475e68ae17ab97bd937e73e5ce4794e0dcd76551`; the review-task blob remains `b1272a7a74b885547d7feb7b10574ed3cce7bf0a`. The review-task source URL/date fields were not changed; the eight publisher URLs and observation date are retained in the separate packet. All four shortlist rows remain held, all review dimensions remain pending, and approvals remain false.

### Failure found and repaired

The first implementation commit `53bff648be08986b0caec38bdf8419bdc125e4cb` exposed a defect in the new auditor's Git blob header: it used an escaped backslash-zero sequence rather than the required NUL byte. Actual Actions logs showed the resulting SHA mismatch; the documentary go-live gate and the new parallel structural provenance job correctly failed closed. The failure was not reclassified as success.

Commit `8b2ef21c415c98bb8d1256b0a890f51c56d721d7` corrected the hash header to use `bytes([0])` and added a regression asserting the canonical Git blob SHA. The subsequent exact-head runs below passed.

### Actual GitHub Actions results for commit `8b2ef21c415c98bb8d1256b0a890f51c56d721d7`

- [46503982141 — CEFR-1000 staging structural checks](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46503982141): **8/8 jobs succeeded**. Five parallel level lanes each reported exactly 200 provisional entries and zero structural errors. The evidence/provenance job passed: **89 author-side evidence notes; 439 canonical task IDs referenced**; the four-word C1 audit passed; its adversarial suite ran **13 tests — OK**; the evidence-note suite ran **29 tests — OK**; the intake provenance suite ran **8 tests — OK**.
- [46503981958 — CEFR-1000 staging structural QA](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46503981958): **11/11 jobs succeeded**. All five per-level provisional structural lanes, all five adversarial regression lanes and the corruption/release-refusal regression succeeded.
- [46503981878 — CEFR 1000 go-live evidence QC](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46503981878): **1/1 job succeeded; 84/84 steps completed successfully**. The four-word C1 source-bound audit passed. The log explicitly reports zero independent English, Myanmar, example and exact-sense/CEFR checks per level; zero George/Emma listening receipts; missing matched desktop/mobile Chromium and WebKit release regression; no physical iPhone Safari evidence; no actual hosting measurements; and no final production-preservation signoff. It records `actual production confirmed False` and keeps the release blocked.
- The documentary log also confirms the automated diff check found the protected production lesson/content, IELTS, audio integration and privacy paths unchanged relative to `main`. This is a successful automated preservation check for the staging change, not the missing final human preservation signoff.

The staging structural workflow now also triggers on dated evidence Markdown/JSON and runs the read-only evidence-note validator plus the four-word packet audit. Its action references were upgraded from checkout v4 / setup-python v5 to checkout v7 / setup-python v7, with persisted checkout credentials disabled. The report update itself will trigger a further staging-only revalidation.

### Current exact inventory and remaining launch gates

| CEFR | First-pass written | Independent English | Independent Myanmar | Independent examples | Independent exact-sense/CEFR | Fully checked / approved |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| A2 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| B1 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| B2 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| C1 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| **Total** | **1,000/1,000** | **0/1,000** | **0/1,000** | **0/1,000** | **0/1,000** | **0/1,000** |

A machine scan confirms 1,000 distinct shortlist headword spellings and 1,000 matching review tasks; it does not certify semantic sense uniqueness. The 16-record source register has 13 explicit publisher CEFR labels (11 same-level, 2 mismatches) and 3 exact-sense sources without a visible CEFR label. The separate note inventory now validates 89 notes and 439 distinct canonical task IDs. Only 24 review-task rows currently have task-level source URL/date fields; all such evidence remains author-side and non-independent.

The CEFR audio manifest still has an empty `clips` object and the `cefr-audio/` tree contains **0 files**. No British George/Emma headword/example audio was generated or actually listened to. The two voices remain defined as en-GB in the CEFR-only draft manifest; this is not an audio artifact or listening receipt. The UI structural test is not a substitute for real desktop/mobile browser regression.

The Pages policy guard checks the documented 1 GB artifact, 100 GB bandwidth, 600-second deployment and native 10-builds/hour limits, with the custom Actions exception scoped. These are guard checks only: there is still no actual release artifact/bandwidth measurement. No matched browser/mobile regression, physical iPhone Safari review, final human production-preservation signoff, approved release manifest or confirmed production deployment exists.

**Disposition: STAGING ONLY — DO NOT MERGE, PUBLISH OR DEPLOY.** No changes were made to `main`. The 54 lessons, separate IELTS 1,000-word bank, established George/Emma production audio and privacy assets remain outside this staging work and were not modified. Human-independent signoff and every remaining release gate are still mandatory.


## Report and CI-maintenance commit revalidation — 2026-12-01

The report/structural-workflow maintenance commit `6358dd5cc8c9e9118aee4438b8ab51a210767354` changed only this staging report and `.github/workflows/cefr1000-staging-structural.yml`. The workflow now uses `actions/checkout@v7` and `actions/setup-python@v7`; every checkout step disables persisted credentials. The provisional shortlist, review-task inventory, source packets, audio manifests, production files and `main` were not changed by this maintenance commit.

- [46504550417 — CEFR-1000 staging structural checks](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46504550417): **8/8 jobs succeeded**. All five level-specific jobs reported exactly 200 provisional entries and zero structural errors. The evidence/provenance job again passed with 89 dated author-side notes and 439 canonical task IDs, the four-word C1 audit passed, and the C1 adversarial (13), evidence-note (29) and review-intake (8) test suites all completed OK. The logs confirm checkout v7 and setup-python v7 were actually used.
- [46504550299 — CEFR-1000 independent evidence gate](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46504550299): **1/1 job succeeded by controlled denial**. The Node.js gate returned BLOCKED as expected, asserted zero unverified independent approvals at all five levels, required at least 1,009 missing per-task/external blockers, and uploaded the denial evidence artifact. This is a successful refusal to release, not a release pass.

The report/workflow maintenance commit described above is `6358dd5cc8c9e9118aee4438b8ab51a210767354`; a subsequent report-only follow-up was committed as `8721c703899ed14eba74718a5e51541a7a6efa7c`. The observed `main` head remains `dca0db7aa30118ecc18350db8dc406e6cac91554`. No merge, publication or deployment occurred. The later report-commit revalidation is recorded below; all release blockers remain open.


## Final report-commit revalidation — 2026-12-01

The report-only follow-up commit `8721c703899ed14eba74718a5e51541a7a6efa7c` was rechecked through the staging workflows. All returned jobs completed successfully:

- [46504777507 — CEFR 1000 go-live evidence QC](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46504777507): **1/1 job succeeded; 85/85 steps succeeded**. The four-word C1 audit and 89-note/439-task provenance validation passed. The final gate reports 200 written and 0 independently checked/approved at each level, both-voice listening 0, and actual production confirmation false. It explicitly blocks missing real George/Emma listening, matched desktop/mobile Chromium and WebKit regression, physical iPhone Safari evidence, actual hosting measurements and final production-preservation signoff. The Pages policy guard passed; the automated protected-production diff check passed.
- [46504777648 — CEFR-1000 staging structural checks](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46504777648): **8/8 jobs succeeded**, including all five parallel CEFR structural lanes, fail-closed intake/provenance and adversarial checks.
- [46504778003 — CEFR-1000 staging structural QA](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46504778003): **14/14 jobs succeeded**, including five level-specific structural checks, five Node cross-level lanes and release-denial/adversarial checks.
- [46504777794 — CEFR-1000 five-level structural QA](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46504777794): **9/9 jobs succeeded**, including A1–C1 structural checks and source-packet integrity.
- [46504778193 — CEFR-1000 independent evidence gate](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46504778193): **1/1 job succeeded by controlled denial** because authenticated independent evidence is absent. This is not approval.

The staging branch head at this verification was `8721c703899ed14eba74718a5e51541a7a6efa7c`; `main` remained `dca0db7aa30118ecc18350db8dc406e6cac91554`. These checks do not waive any human, audio, device, hosting or production gate.


## C1 invasion/terrorism exact-sense B2 conflict research — 2026-12-01

Evidence packet commit: `0e390c8cc33016a5a0412f497c7a8805916c4bf1` on `cefr-5000-bilingual-qa-staging`.

Added an author-side research packet for two frozen C1 noun rows:

- `CEFR1000-C1-0821 — terrorism`: Cambridge Learner's Dictionary labels the political-violence noun sense B2; Oxford's War and conflict topic list also displays B2.
- `CEFR1000-C1-0835 — invasion`: Cambridge Learner's Dictionary labels the military noun sense B2; Cambridge Advanced Learner's Dictionary separately labels the military sense B2 and distinct unwanted-influx/privacy senses C2; Oxford's War and conflict topic list displays B2.

The packet now retains **seven publisher source records** (three Cambridge, two Oxford War and conflict topic-list entries, and two Oxford 5000 PDF entries), direct URLs, observation date 2026-12-01, search-result references, direct-open attempts and access outcomes. The Oxford 5000 PDF was directly opened: its B2 section heading is at lines 3–5, with invasion at line 294 and terrorism at line 449. The Oxford topic-page line ranges remain invasion 2424–2426 and terrorism 4199–4201. Cambridge entry pages returned HTTP 403 on direct open, so those records remain search-indexed extracts. Both Oxford word lists provide B2 publisher evidence, but neither is treated as a universal lexical CEFR test or independent sense signoff. The Oxford CEFR-methodology page direct-open attempt returned HTTP 403; its search extract explains CEFR as learner ability and Oxford core word lists as CEFR-aligned guidance.

The C1 placements are challenged by convergent B2 publisher evidence, but **no level was automatically changed**. The Cambridge C2 labels for non-military invasion senses were not transferred to the military sense. Author-side English example triage records that the terrorism example is grammatical and the invasion example is grammatical but could signal its military sense more clearly. Myanmar alternatives are suggestions only: “အကြမ်းဖက်ဝါဒ” with the political-purpose element made explicit, and a more specific military-sense gloss for invasion. No fluent Myanmar approval is claimed.

Added the read-only auditor `tools/audit_cefr1000_c1_invasion_terrorism.py`, now covered by 21 adversarial tests at `tests/test_cefr1000_c1_invasion_terrorism.py`, and workflow integration in the go-live, five-level structural and staging structural workflows. The auditor binds each packet row to its exact shortlist/task identity and source-batch blob SHA, checks publisher URLs, CEFR labels, observation dates, access status and line ranges, and rejects fabricated approvals, reviewer identities, changed editorial holds, WordNet-derived CEFR and altered source provenance.

The frozen shortlist blob remains `475e68ae17ab97bd937e73e5ce4794e0dcd76551`; the current review-task blob is `d9b5dc04b3632ee263a6332b53f9c0d7b5990726`. The separate task file and shortlist were not edited by this packet update. Both rows remain on editorial hold; all independent review dimensions remain pending and approvals remain false. No WordNet version/synset was supplied; historical WordNet audit and project-wide named-entity/homonym audit remain open.

### Actual GitHub Actions results for evidence packet commit 0e390c8cc33016a5a0412f497c7a8805916c4bf1

- [46519922757 — CEFR 1000 go-live evidence QC](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46519922757): **1/1 job succeeded; 86/86 steps succeeded**. The new two-word auditor passed and all **18/18** adversarial tests passed. The release-readiness output still explicitly reports all five levels at 200 written and 0 independently checked, both-voice listening 0, and `actual production confirmed False`. It blocks the missing independently approved release manifest, 1,000 independent word-review packets, real George/Emma listening, matched desktop/mobile Chromium and WebKit regression, physical iPhone Safari evidence, actual hosting measurements, final production-preservation signoff and formal release approval. This is a successful documentary gate run with a blocked release, not a launch approval.
- [46519922814 — CEFR-1000 five-level structural QA](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46519922814): **10/10 jobs succeeded**. The five parallel level jobs each logged exactly 200 provisional entries, 200 review tasks and 0 independently verified entries; each level's release state remained BLOCKED. The new C1 packet job passed and ran **18/18 tests**.
- [46519922828 — CEFR-1000 staging structural QA](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46519922828): **14/14 jobs succeeded**.
- [46519922864 — CEFR-1000 staging structural checks](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46519922864): **8/8 jobs succeeded**.
- [46519922729 — CEFR-1000 staging structural QA](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46519922729): **11/11 jobs succeeded**.
- [46519922678 — CEFR-1000 independent evidence gate](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46519922678): **1/1 job succeeded by controlled denial** because authenticated independent approval evidence is absent. This is not approval.

The go-live log validates **90 author-side evidence notes and 440 canonical task IDs referenced**, with dates, URLs, provenance SHAs and non-independent scope present. The Pages policy guard checked the documented 1 GB artifact, 100 GB bandwidth, 600-second deployment and native 10-builds/hour limits, but the log still reports no actual hosting measurements. The automated protected-production diff check passed: no drift was detected in the protected 54-lesson/site content, separate IELTS bank, established production audio integration or privacy paths. That automated check does not replace final human preservation signoff.

### Exact inventory and remaining release blockers after commit 0e390c8

| CEFR | First-pass written | Independent English | Independent Myanmar | Independent examples | Independent exact-sense/CEFR | Fully checked / approved |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| A2 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| B1 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| B2 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| C1 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| **Total** | **1,000/1,000** | **0/1,000** | **0/1,000** | **0/1,000** | **0/1,000** | **0/1,000** |

The CEFR-only audio manifest still has an empty `clips` object; no CEFR headword/example clips are present in that manifest. British George/Emma voices are declared as en-GB placeholders only; generated audio and real listening receipts remain **0**. Matched browser/mobile regression remains missing; physical iPhone Safari evidence remains missing; actual Pages hosting measurements remain missing; final human production-preservation signoff remains missing; production confirmation remains false.

The staging branch head for the evidence packet validation was `0e390c8cc33016a5a0412f497c7a8805916c4bf1`; the observed `main` head remains `dca0db7aa30118ecc18350db8dc406e6cac91554`. This report-only update triggers a fresh staging revalidation; its own run IDs are not yet available at the time of this report commit.

**Disposition: STAGING ONLY — DO NOT MERGE, PUBLISH OR DEPLOY.** No shortlist level, independent review flag, reviewer identity, approval flag, production asset or `main` content was changed.


## C1 exact-sense CEFR and morphology research — 2026-12-01

The following author-side research packet was added on `cefr-5000-bilingual-qa-staging`:

- Packet: `draft/CEFR-1000-EVIDENCE-2026-12-01-C1-CEFR-MORPHOLOGY-CONFLICTS.json` (blob `12ca09b8df66bf2d2b50e3c219b78bca505c2f14`).
- Research note: `draft/CEFR-1000-EVIDENCE-2026-12-01-C1-CEFR-MORPHOLOGY-CONFLICTS.md` (blob `d4758e419ebc8afd58134dd60244ea52f70480a4`).
- Frozen shortlist blob remains `475e68ae17ab97bd937e73e5ce4794e0dcd76551`.
- Updated review-task blob is `f8bb730fedb04b0611b312a1815fff224cda8bd1`; only author-side source URL/date fields for five existing C1 tasks were populated. Their review status, reviewer identity/signature and approval remain pending/unset/false.

| Task | Exact target | Publisher evidence observed | Editorial disposition |
|---|---|---|---|
| CEFR1000-C1-0977 | conscientious — adjective | Cambridge C1; Oxford Personal qualities C1; Oxford definition confirms careful/correct conduct | C1 alignment lead; check whether the frozen definition combines effort and care too broadly |
| CEFR1000-C1-0961 | scrutinize — verb | Cambridge English–Korean entry displays C1 for careful examination; Oxford confirms the same verb sense without a visible CEFR label | C1 alignment lead; British spelling variant is **scrutinise** |
| CEFR1000-C1-0969 | ameliorate — verb | Oxford Change, cause and effect topic list directly inspected: C2, lines 198–200; Cambridge confirms the intended transitive sense without a visible band | C1 challenged by exact-verb C2 publisher evidence |
| CEFR1000-C1-0962 | stringent — adjective | Oxford Permission and obligation list displays C2; Cambridge confirms the adjective sense without a visible band | C1 challenged; Cambridge C1 for **stringency** is a separate noun and must not be transferred |
| CEFR1000-C1-0964 | ubiquitous — adjective | Cambridge and Oxford confirm the adjective sense but no explicit band was observed; Cambridge C1 belongs to **ubiquitously**, an adverb | No base-adjective CEFR label established; do not transfer the derived-adverb C1 tag |

The packet contains **13 publisher source records**, **5 explicit CEFR labels for the exact target headword/POS**, **2 related-form C1 labels explicitly marked non-transferable**, and **2 direct publisher-page inspections**. The other publisher pages were search-indexed extracts whose direct-open attempts returned HTTP 403 or a fetch error. The Oxford C2 topic-list observations are useful publisher evidence but are not treated as universal lexical CEFR verdicts.

English/example triage:
- **conscientious:** the frozen example about an inspector recording defects is grammatical and fits the careful-work sense; the definition blends the Cambridge effort sense with Oxford's careful/correct sense.
- **scrutinize:** the frozen safety-report example is grammatical and natural; the definition closely matches both publisher senses.
- **ameliorate:** the frozen “ameliorate flooding” example is understandable, but “ameliorate the effects of seasonal flooding” is more idiomatic because the drainage system improves the effects rather than the act of flooding itself.
- **stringent:** “stringent hygiene rules” is idiomatic; the definition is a learner-friendly simplification of strict/restrictive requirements.
- **ubiquitous:** the frozen smartphone example is grammatical and natural.

Unapproved Myanmar wording suggestions are in the note. None is fluent-Myanmar independent signoff. No shortlist definition, Myanmar meaning, example or level was changed. No CEFR decision was derived from WordNet; no WordNet version/synset was supplied. Historical WordNet and project-wide named-entity/homonym audits remain open.

### C1 packet validation safeguards

Added:
- `tools/audit_cefr1000_c1_cefr_morphology_conflicts.py` (blob `7c48dd8fd528a2206157e4f9486169bcf685c842`).
- `tests/test_cefr1000_c1_cefr_morphology_conflicts.py` (blob `eb324cab27b5931109bd69b8768990b61e9fd12a`; 20 adversarial test methods).
- Integration in `.github/workflows/cefr1000-staging-structural.yml` (blob `b222d0a6ad0f921445b4cdec8c5f3b10608e5922`): the existing parallel A1/A2/B1/B2/C1 structural matrix is retained, and the new packet auditor plus 20-test suite now run in the provenance job. The new script/test paths were added to the workflow path filters.

A read-only connector-side data audit on the branch verified the packet's task/shortlist blob pins, all five exact task identities and source indexes, 13 source records, 5 exact-target labels, 2 related-form labels, 2 direct inspections, dated task URLs, 200 entries per level and unchanged pending/hold states. This is not a substitute for Python CI execution.

### CI freshness boundary

The latest completed Actions runs that were retrievable in this audit are for the **previous code/evidence commit** `9607567fdf15cf9d82c3a8f8913f82e6f897e7b8`, not the new morphology packet or workflow commit:

- [46520521721 — documentary go-live QC](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46520521721): 1/1 job, 86/86 steps succeeded. Logs report 200 written per level; independent English, Myanmar, examples, exact-sense CEFR and fully checked all 0 per level; both-voice listening 0; actual production confirmation false; protected production assets untouched.
- [46520521750 — five-level structural QA](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46520521750): 10/10 jobs succeeded; this run checked out the previous `9607567` commit.
- [46520521730 — staging structural checks](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46520521730): 8/8 jobs succeeded; this run checked out the previous `9607567` commit.
- [46520521691 — staging structural QA](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46520521691): 14/14 jobs succeeded; this run checked out the previous `9607567` commit.
- [46520521710 — independent evidence gate](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46520521710): 1/1 job succeeded by controlled denial; no independent approval evidence was accepted.

The new workflow integration commit is `73e5dee830439460635445caa0d42d12a9ccf9cf`. The available commit-workflow-run query returned no run records for this commit (that endpoint is PR-run filtered), and its combined commit-status response contained no status contexts. Therefore **no run ID or successful CI conclusion is claimed for the new 20-test suite yet**. The workflow is committed and will run on matching staging pushes, but its actual execution remains unverified in this report.

### Inventory and release state remain unchanged

| CEFR | Written | Independent English | Independent Myanmar | Independent examples | Independent exact-sense/CEFR | Fully checked / approved |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| A2 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| B1 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| B2 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| C1 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| **Total** | **1,000/1,000** | **0/1,000** | **0/1,000** | **0/1,000** | **0/1,000** | **0/1,000** |

British George/Emma headword/example audio remains 0 generated and 0 real listening signoffs. Matched browser/mobile regression, physical iPhone Safari evidence, actual Pages hosting measurements, final human production-preservation signoff and confirmed production deployment remain missing. The 54 lessons, separate IELTS bank, established production audio and privacy assets remain protected; no merge, publication or deployment occurred.

**Disposition: STAGING ONLY — DO NOT MERGE, PUBLISH OR DEPLOY.**


### Go-live preflight binding

A further fail-closed integration was committed after the structural workflow update:

- `scripts/cefr1000_release_preflight.py` now imports and runs `tools/audit_cefr1000_c1_cefr_morphology_conflicts.py` whenever the release preflight runs against the repository root. If the author-side packet auditor is missing or raises an error, preflight records a blocking error.
- This integrity check does **not** turn author-side research into independent approval and does not satisfy any release gate.
- Release-preflight script blob: `39bd5a3589b48303e745c170c157fc7b1372b90d`.
- Integration commit: `a4aa9e81a1310cccd25fd6583942ff52f1158058`.

The new preflight integration is committed, but no actual Actions run/job logs for this commit or the preceding morphology-packet workflow commits were retrievable in this pass. Do not infer that the new 20-test suite or go-live invocation has passed until a run tied to the new commit is inspected.


## C1 exact-sense, POS and bilingual triage — spy, sacred, legendary — 2026-12-01

This run added a source-bound author-side packet for three existing C1 provisional rows. It did not change the shortlist, CEFR level, English definition, Myanmar meaning or example, and it did not record any independent approval.

### Source findings

| Task | Frozen target sense | Publisher evidence observed | Editorial disposition |
|---|---|---|---|
| CEFR1000-C1-0818 | **spy — noun** | Cambridge Learner's and Advanced dictionary extracts label the noun B1; Oxford's noun entry and War and conflict topic list label the noun C1. Cambridge's separate C1 label is for the verb, not the noun. | Genuine Cambridge B1 vs Oxford C1 exact-POS conflict. Hold for independent adjudication; never transfer verb C1 to the noun. |
| CEFR1000-C1-0817 | **sacred — adjective, holy/religious sense** | Cambridge labels the holy and connected-with-religion senses C1, but a separate figurative “too important to be changed” sense C2. Oxford's directly inspected Religion and festivals topic tag is C1 for the religious sense. | C1 evidence aligns for the frozen religious meaning. Keep the separate C2 figurative sense distinct. |
| CEFR1000-C1-0836 | **legendary — adjective, famous/admired sense** | Cambridge labels both the famous/admired sense and the separate “from a legend” sense C1. Oxford confirms both senses but the captured extract shows no CEFR label. | C1 publisher evidence for the target sense; refine Myanmar wording so “famous and admired” is not confused with “from a legend”. |

The packet contains **13 publisher source records**, **9 explicit CEFR labels for the target headword/POS**, **1 related-POS CEFR label recorded only to prevent transfer**, and **2 direct publisher page inspections**. Cambridge entry-page attempts and several Oxford entry-page attempts returned HTTP 403; those records are explicitly marked as search-indexed extracts. The two direct inspections were Oxford's War and conflict topic list (spy noun/verb, lines 3902–3912) and Oxford's sacred entry (religious sense C1 topic tag, lines 107–117; separate figurative sense at lines 134–138). No search-indexed result is misrepresented as a direct page inspection.

### English, Myanmar and example triage

- **spy:** the frozen English definition is understandable but broad; the example is grammatical, although “passed information to another country” is less precise than naming a recipient. An optional original alternative for human review is “The spy secretly sent military information to a foreign government.” “သူလျှို” is concise; a longer explanatory Myanmar gloss is only a suggestion.
- **sacred:** the frozen definition and example are grammatical and clearly select the religious/holy sense. A fluent Myanmar reviewer should decide whether the two phrases in the current gloss are complementary or repetitive.
- **legendary:** the frozen definition and example select the famous/admired sense, not the “from a legend” sense. The current Myanmar phrase “ဒဏ္ဍာရီလာလို” may blur those senses; a possible clearer gloss is “အလွန်ကျော်ကြားပြီး လူအများက လေးစားပြောဆိုကြသော”. This is editorial triage only.

All three examples remain unchanged. These suggestions are not independent English, Myanmar or grammar signoff.

### Files and commits on the staging branch

- Review-task source URL/date update (only the three matching tasks): commit `498d8d1f5e2dc817a161f7e63fb45ad5776064ce`; task blob `1fac127729a151e527369b4e012cb9d5270f4c4b`.
- Evidence JSON packet: final corrected packet commit `f68b4341a3e23afa286803d1a1d807cb02bd9c62`; blob `77e445631fa6197b9604b0777439ec26cd58d6e6`.
- Research note: final scope-disclosure commit `e3d4a93cf7ce40a887532e3897d9a15aca686722`; blob `a70541e7154870c861ebf89f7882aece19687659`.
- Read-only source auditor: commit `6c9fba2dd9c2cf0ff05aa9721e0e0bac78b7b651`.
- Adversarial test suite: commit `0d348f7d386ab01ff67509839ab9bd3061041f95`; 29 test methods.
- Parallel staging structural workflow integration: commit `9b6ca086c9daac477d82c3273933bb17c9bd8cf6`.
- Default-deny release preflight integration: commit `496e5819caed97b8beb63e84b42dbb4a8e638fb8`.

The new auditor binds all three packet rows to the frozen shortlist and separate review-task identities, source-batch SHA, exact POS/sense, dated source URLs, direct-open status and Oxford line ranges. It rejects altered CEFR labels, noun/verb transfers, fabricated direct access, changed source provenance, WordNet-derived CEFR, invented reviewer identities, forged approvals and removal of editorial holds. The 29-test suite is wired into the existing staging structural workflow; the release preflight also fails closed if this auditor is missing or invalid. The existing parallel A1/A2/B1/B2/C1 matrix remains in place.

### CI freshness boundary for the new commits

The latest research/guard commit at this point is `496e5819caed97b8beb63e84b42dbb4a8e638fb8`. Its combined commit-status response returned **no status contexts**. The available commit-workflow-run query returned **no runs**; that connector endpoint is PR-triggered-run filtered and does not expose the push-triggered staging runs needed here. Therefore **no new run ID, job conclusion or successful execution of the 29 tests is claimed**. The workflow and preflight integrations are committed, but actual Actions execution for these latest commits remains unverified. Earlier successful run IDs elsewhere in this report validate earlier commits only and must not be reused as evidence for this new packet.

### Exact inventory remains unchanged

| CEFR | Written | Independent English | Independent Myanmar | Independent examples | Independent exact-sense/CEFR | Fully checked / approved |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| A2 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| B1 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| B2 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| C1 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| **Total** | **1,000/1,000** | **0/1,000** | **0/1,000** | **0/1,000** | **0/1,000** | **0/1,000** |

All three new rows remain `PENDING_INDEPENDENT_REVIEW`, reviewer identity/signature unset, approval false and editorial hold true. No shortlist CEFR level or bilingual content was changed. The review-task source URLs/date were added as author-side research provenance only.

### Release blockers and protection boundary

No new British George/Emma CEFR headword/example audio was generated and no real listening receipt was added: **0 generated / 0 listened-and-signed-off** remains the recorded state. Matched desktop/mobile Chromium and WebKit regression, physical iPhone Safari evidence, actual GitHub Pages artifact/bandwidth/deployment measurements, final human production-preservation signoff and confirmed production deployment remain missing. The historical WordNet/synset audit and project-wide named-entity/homonym audit remain open.

This run wrote only to `cefr-5000-bilingual-qa-staging`: the review-task source metadata, research packet/note, read-only auditor/tests, staging workflow and release-preflight script. The frozen shortlist was not edited. No merge, publication or deployment occurred. The 54 lessons, separate IELTS 1,000-word bank, established George/Emma production audio and privacy assets were not changed.

**Disposition: STAGING ONLY — no public release until every independent review, audio/listening, browser/mobile, physical iPhone Safari, hosting, production-preservation and confirmed-live deployment gate is genuinely evidenced.**


## C1 exact-sense and cross-publisher challenge batch — consistently, naval, popularity — 2026-12-01

This update adds three source-bound author-side research records for existing C1 provisional rows. It does not change the frozen shortlist, any CEFR level, bilingual field, example, review status, reviewer identity or approval.

### Publisher findings

| Task | Frozen target | Publisher evidence observed | Editorial disposition |
|---|---|---|---|
| CEFR1000-C1-0806 | **consistently — adverb**, same way / same standard over time | Cambridge Dictionary search extract labels the adverb C2. Oxford search extract shows three adverb senses and an Opinion and argument B2 topic tag, but the captured extract does not establish which numbered sense the tag attaches to. | C1 challenged. Do not overstate Oxford B2 as an exact-sense label; direct inspection remains needed. |
| CEFR1000-C1-0814 | **naval — adjective**, connected with a country's navy | Cambridge Advanced Learner's Dictionary search extract labels the adjective C2. Oxford's directly inspected page defines the same adjective sense and shows War and conflict C1. | Clear publisher disagreement: C1 vs C2 for the same POS and closely matching sense. Hold for independent adjudication. |
| CEFR1000-C1-0816 | **popularity — noun**, the state/quality of being liked by many | Cambridge Learner's Dictionary labels the matching noun sense B2. Oxford confirms the noun meaning and collocations but no CEFR band was visible in the captured extract. | C1 challenged by Cambridge B2. Oxford is meaning evidence only, not C1 evidence. |

Source URLs and retrieval provenance (all observed 2026-12-01):
- Cambridge consistently adverb: https://dictionary.cambridge.org/dictionary/english/consistently — C2 search-indexed extract; direct open HTTP 403.
- Oxford consistently adverb: https://www.oxfordlearnersdictionaries.com/us/definition/english/consistently — B2 Opinion and argument tag in search-indexed extract; direct open HTTP 403; tag-to-sense attachment ambiguous.
- Cambridge naval adjective: https://dictionary.cambridge.org/dictionary/english/naval — C2 search-indexed extract; direct open HTTP 403.
- Oxford naval adjective: https://www.oxfordlearnersdictionaries.com/us/definition/english/naval — direct HTTP 200 inspection; adjective definition and War and conflict C1 tag at lines 88–107.
- Cambridge popularity noun: https://dictionary.cambridge.org/dictionary/learner-english/popularity — B2 search-indexed extract; direct open HTTP 403.
- Oxford popularity noun: https://www.oxfordlearnersdictionaries.com/definition/english/popularity — matching noun definition/collocations, no CEFR label observed; direct open HTTP 403.

The packet records 6 publisher source rows, 5 visible CEFR-label records (4 exact headword/POS labels and 1 ambiguous Oxford topic tag), 1 unlabelled Oxford meaning record, and 1 direct publisher-page inspection. Search-indexed extracts are not represented as direct inspection. Publisher tags are not treated as automatic universal CEFR decisions.

### English, Myanmar and example triage — not approval

- **consistently:** the frozen example “The factory consistently meets its quality targets.” is grammatical and idiomatic. The Myanmar gloss is understandable but may be repetitive; a possible context rendering is “စက်ရုံသည် ၎င်း၏ အရည်အသွေးစံနှုန်းများကို အမြဲတမ်း တစ်သမတ်တည်း ပြည့်မီသည်။”
- **naval:** the frozen example “The port hosts an annual naval exercise.” is grammatical and natural. “ရေတပ်ဆိုင်ရာ” is concise; “ရေတပ်နှင့် သက်ဆိုင်သော” is a more explicit alternative.
- **popularity:** the frozen example “The programme grew in popularity.” is grammatical and uses a natural collocation. “လူကြိုက်များမှု” is a concise noun gloss. An optional original example for human review is “The programme's popularity grew after a new presenter joined.” A possible Myanmar rendering is “တင်ဆက်သူအသစ် ပါဝင်လာပြီးနောက် အစီအစဉ်၏ လူကြိုက်များမှု ပိုမိုမြင့်တက်လာခဲ့သည်။”

No bilingual or example text was changed. These suggestions are author-side triage, not fluent-Myanmar, English or grammar signoff.

### Files, safeguards and commits

- Evidence JSON: `draft/CEFR-1000-EVIDENCE-2026-12-01-C1-CONSISTENTLY-NAVAL-POPULARITY-CONFLICTS.json` — create commit `38156645167df52533809f75553e8c38ef953bf2`.
- Research note: matching `.md` file — create commit `1b6f9826df5545116edbb399b9c12f2705299f08`.
- Read-only auditor: `tools/audit_cefr1000_c1_consistently_naval_popularity.py` — create commit `c1375ff2a6ec118ee0c28304cff75d1f3d33e74e`.
- Adversarial tests: `tests/test_cefr1000_c1_consistently_naval_popularity.py` — create commit `042a26dae1438bf43284e92b338c5db3ac8bae0f`; 20 test methods.
- Parallel staging workflow integration: `.github/workflows/cefr1000-staging-structural.yml` — update commit `ca35da97f32f361be032ea5c8387ee1627f166c3`. The existing A1/A2/B1/B2/C1 parallel structural matrix remains; the new auditor and test suite were added to the evidence/provenance job and push path filters.
- Default-deny release preflight integration: `scripts/cefr1000_release_preflight.py` — update commit `48c6e2c89cf269f438efab96a6f903a0f0b6a981`. Missing or failing C1 cross-publisher auditor now adds a blocking preflight error.

The auditor pins the frozen shortlist and review-task blob SHAs, exact C1 task IDs and source indexes, source-batch SHA, POS, source URLs, CEFR labels, direct-open state and line range. It rejects forged approvals, changed holds, source URL/label tampering, false direct-inspection claims, ambiguous topic-tag promotion, unlabelled-source promotion, and WordNet-based CEFR claims. The review-task file itself was deliberately not changed in this batch, avoiding invalidation of the existing task-blob pins in earlier packets; the new source URLs, date and provenance are retained in the dedicated evidence packet and note.

### CI freshness boundary for this batch

The new code/evidence commit is `48c6e2c89cf269f438efab96a6f903a0f0b6a981`. The available combined-status query returned no status contexts for this commit, and the available commit-workflow-run query returned no run records (it exposes only PR-triggered runs, not the required push-triggered staging runs). Therefore **no run ID, job conclusion or successful execution of the new 20-test suite is claimed**. Previous successful Actions runs in this report validate earlier commits only and must not be reused for this batch. The new workflow is committed and configured to run on matching staging pushes, but actual execution remains unverified here.

### Inventory and release state unchanged

| CEFR | Written | Independent English | Independent Myanmar | Independent examples | Independent exact-sense/CEFR | Fully checked / approved |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| A2 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| B1 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| B2 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| C1 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| **Total** | **1,000/1,000** | **0/1,000** | **0/1,000** | **0/1,000** | **0/1,000** | **0/1,000** |

All 1,000 remain on editorial hold. The shortlist blob remains `475e68ae17ab97bd937e73e5ce4794e0dcd76551`; the review-task blob remains `f8bb730fedb04b0611b312a1815fff224cda8bd1`. All 1,000 review tasks remain pending; no independent approval was created.

British George/Emma headword/example audio remains 0 generated and 0 real listening signoffs. Browser/mobile regression, physical iPhone Safari evidence, actual GitHub Pages hosting measurements, final human production-preservation signoff and confirmed production deployment remain missing. The historical WordNet/synset audit and project-wide named-entity/homonym audit remain open.

The 54 lessons, separate IELTS 1,000-word bank, established George/Emma production audio and privacy assets were not changed. No main-branch change, merge, publication or deployment occurred.

**Disposition: STAGING ONLY — no public release until every independent review, audio/listening, browser/mobile, physical iPhone Safari, hosting, production-preservation and confirmed-live deployment gate is genuinely evidenced.**


## C1 POS/sense and cross-level challenge batch — 2026-12-01

This batch adds six source-bound records for existing C1 provisional entries. It does not alter the frozen shortlist, any bilingual field, example, provisional CEFR level, editorial hold, review status, reviewer identity or approval.

### Publisher evidence

| Task | Headword / intended lexical unit | Evidence observed | Editorial disposition |
|---|---|---|---|
| CEFR1000-C1-0804 | **signature — noun**, handwritten name | Cambridge Learner's Dictionary B1; Oxford confirms the same noun sense but no CEFR label was visible in the captured extract | Strong C1 challenge; do not confuse the noun with signature adjective/style |
| CEFR1000-C1-0809 | **diverse — adjective**, including many different types | Cambridge Advanced Learner's Dictionary B2; Oxford 3000/5000 wordlist B2 | Strong C1 challenge |
| CEFR1000-C1-0803 | **racism — noun**, unfair treatment / belief in racial superiority | Cambridge Learner's Dictionary B2; directly inspected Oxford noun entry has Social issues B2 and People in society B2 topic tags | Strong C1 challenge; frozen English definition omits the belief component |
| CEFR1000-C1-0823 | **upgrade — verb**, software/technology improvement | Cambridge B2; Oxford technology verb sense has Computers C1 topic tag | Publisher tension; similar but not identical scope, retain hold |
| CEFR1000-C1-0808 | **copyright — noun**, legal right over use of a work | Cambridge confirms noun meaning without a visible band; Oxford Law and justice topic list gives noun C2 and adjective C1 | C1 challenged; noun/adjective label must not be transferred |
| CEFR1000-C1-0819 | **noble — adjective**, admirable moral qualities | Cambridge C1 and Oxford Personal qualities C1 | Positive alignment control, still not approval |

Source URLs (all observed 2026-12-01):
- Cambridge signature noun: https://dictionary.cambridge.org/us/dictionary/learner-english/signature — B1 search extract; direct open HTTP 403.
- Oxford signature noun: https://www.oxfordlearnersdictionaries.com/definition/english/signature — matching definition, no CEFR band observed; direct open HTTP 403.
- Cambridge diverse adjective: https://dictionary.cambridge.org/dictionary/english/diverse — B2 search extract; direct open HTTP 403.
- Oxford diverse wordlist: https://www.oxfordlearnersdictionaries.com/wordlists/oxford3000-5000?dataset=english&level=b2&list=ox3000 — B2 headword/POS list evidence, not a numbered-sense mapping.
- Cambridge racism noun: https://dictionary.cambridge.org/dictionary/learner-english/racism — B2 search extract; direct open HTTP 403.
- Oxford racism noun: https://www.oxfordlearnersdictionaries.com/definition/english/racism?q=racism — direct HTTP 200 inspection, lines 88–144; exact noun meanings and B2 topic tags.
- Cambridge upgrade verb: https://dictionary.cambridge.org/us/dictionary/english/upgrade — B2 search extract; direct open HTTP 403.
- Oxford upgrade verb: https://www.oxfordlearnersdictionaries.com/definition/english/upgrade_1 — technology sense and Computers C1 topic tag in search extract; direct open HTTP 403.
- Cambridge copyright noun: https://dictionary.cambridge.org/dictionary/learner-english/copyright — noun meaning, no visible band; direct open HTTP 403.
- Oxford Law and justice list: https://www.oxfordlearnersdictionaries.com/topic/law-and-justice — noun C2, adjective C1; search extract only.
- Cambridge noble adjective: https://dictionary.cambridge.org/dictionary/english/noble — moral adjective C1 search extract; direct page not attempted.
- Oxford noble adjective: https://www.oxfordlearnersdictionaries.com/definition/english/noble_1 — moral adjective / Personal qualities C1 search extract; direct open HTTP 403.
- Oxford CEFR methodology: https://www.oxfordlearnersdictionaries.com/about/wordlists/cefr — observed note that CEFR describes learner ability and Oxford's core lists are aligned to CEFR.

The evidence packet stores publisher, URL, observation date, retrieval method, direct-open status, line range where directly inspected, CEFR label and POS/sense relation. Oxford topic and wordlist tags remain publisher-specific guidance, not universal lexical truth. Cambridge/Oxford search extracts are not represented as direct inspection.

### English, Myanmar and example triage — not approval

- **signature:** “Please add your signature at the bottom of the form.” is grammatical and idiomatic. “လက်မှတ်” is the simpler everyday gloss; “လက်မှတ်ရေးထိုးချက်” is more formal. Cambridge B1 is a strong level challenge.
- **diverse:** “The conference brought together a diverse group of researchers.” is natural; “အမျိုးမျိုးကွဲပြားသော” is understandable, but a context-specific Myanmar phrase may read more fluently. Both publishers point to B2.
- **racism:** “challenge racism” is a natural collocation. The frozen definition omits the belief component present in both publishers' definitions. “လူမျိုးရေးခွဲခြားဆက်ဆံမှု” captures discriminatory treatment but may not cover the belief sense.
- **upgrade:** the frozen software example is natural. The broad definition combines technology improvement with wider improvement/replacement senses; Cambridge B2 and Oxford Computers C1 tags disagree.
- **copyright:** the frozen noun definition and “owns the copyright to” example are sound. “မူပိုင်ခွင့်” is concise. Oxford's C1 adjective label must not be borrowed for the noun.
- **noble:** “noble cause” is idiomatic. “မြင့်မြတ်သော” may sound elevated or religious; “မွန်မြတ်သော” or “ဂုဏ်သိက္ခာရှိသော” may fit different contexts and need fluent Myanmar review.

These are author-side triage notes only. No independent English, Myanmar or example signoff was created.

### Safeguards and commits

- Evidence JSON: draft/CEFR-1000-EVIDENCE-2026-12-01-C1-SIGNATURE-DIVERSE-RACISM-UPGRADE-COPYRIGHT-NOBLE.json — af31028b1b678f5288df58b0df922717f1c7faf6.
- Research note: matching .md — 77aa094a69ff17ef12fd9e7625a078f8e52558e8.
- Read-only evidence auditor: tools/audit_cefr1000_c1_signature_diverse_racism_upgrade_copyright_noble.py — 0d89f343454eb245df387b6296c9ffb953056506.
- Adversarial test suite: tests/test_cefr1000_c1_signature_diverse_racism_upgrade_copyright_noble.py — initial 90e6ef286bdc11af0692dfa6e92cbf8c00052d21, then corrected targeted-task mutations in 346dda5dc2e0310ad946a30f3e3e8a8565e8e21b; 30 test methods.
- Parallel A1–C1 structural workflow integration: .github/workflows/cefr1000-staging-structural.yml — 36b6ffedbccf4472a404dbe60d280349afa4a5f9. The five-level parallel matrix remains; new auditor/test paths and commands are included.
- Release preflight integration: scripts/cefr1000_release_preflight.py — d5a3d253ae752257960f5b07c7c502cdf56b7abf. Added the new auditor and fixed the missing ROOT repository-path constant so author-side research auditors are actually invoked rather than caught as an unavailable-auditor error.

A compare from prior report commit e362b430e23625bb7d8b93b8eff6334e8a29112b to latest C1 guard/test commit 346dda5dc2e0310ad946a30f3e3e8a8565e8e21b reports **7 commits ahead, 0 behind**, with only the new evidence/note/auditor/tests and the staging workflow/preflight changed.

### CI freshness boundary

Combined-status queries for the evidence JSON, evidence note, auditor, corrected test commit, workflow and preflight commits returned **no status contexts**. The available commit-workflow-run connector only exposes PR-triggered runs and did not return push-triggered staging runs. Therefore the new 30-test suite and updated workflow/preflight execution are **not yet verified by an actual Actions run**. Historical successful run IDs in earlier sections validate earlier commits only and are not reused here.

### Exact inventory and release gates unchanged

| CEFR | Written | Independent English | Independent Myanmar | Independent examples | Independent exact-sense/CEFR | Fully checked / approved |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| A2 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| B1 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| B2 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| C1 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| **Total** | **1,000/1,000** | **0/1,000** | **0/1,000** | **0/1,000** | **0/1,000** | **0/1,000** |

All 1,000 remain on editorial hold. British George/Emma CEFR headword/example audio remains 0 generated and 0 real listening signoffs. Browser/mobile regression, physical iPhone Safari evidence, actual GitHub Pages hosting measurements, final human production-preservation signoff and confirmed production deployment remain missing. Historical WordNet/synset and project-wide named-entity/homonym audits remain open.

All writes in this batch used only cefr-5000-bilingual-qa-staging. No merge, publication, deployment or main modification occurred. The 54 lessons, separate IELTS 1,000-word bank, established George/Emma production audio and privacy assets were not changed.

**Disposition: STAGING ONLY — no public release until all independent review, full audio/listening, browser/mobile, physical iPhone Safari, hosting, production-preservation and confirmed-live deployment gates are genuinely evidenced.**


---

## Automation run 9 — CI repair and verified staging checks (2026-12-01, 10:31–10:42 Singapore time)

### Source and fail-closed repairs

The current staging branch was inspected before editing. The frozen shortlist and review-task files remain unchanged at blob SHAs `475e68ae17ab97bd937e73e5ce4794e0dcd76551` and `f8bb730fedb04b0611b312a1815fff224cda8bd1`.

Repairs made after reading actual failed GitHub Actions job logs:

- `a33f0c680c9188f097e9f9cb5bc1efd4d1ec8de9`: added an explicit observation date and explicit non-independent research disclaimer to the C1 six-word note. This resolved the evidence-note validator failures seen in runs `46555904495` and `46561951788`.
- `fc208d84dbed8664368311d937026e8ecb48263b`: re-pinned the A1 pronoun/determiner auditor to the verified current packet blob `9a27f28d73f09f042ef099a678002368867e173f`, after the prior task-provenance repair commit `5b8a43845214ebb7b1e43ae4e4365ce8a4ecdad8`.
- `e217ed853a17792058ae831f3bd6ea3ca6a93687`: added the A1 pronoun/determiner auditor and its test file to the parallel staging structural workflow's path filters and provenance job.
- `cd7c6bcdb54c68dd7f3f4c21fa8f194059a28ea0` and `e173004840c7768ea0df6ad028408a0cdb33c34b`: corrected C1 auditors so author-side publisher receipts remain in their separate evidence packets and are not copied into pending independent-review task records.
- `c826acbdbed0cae52749aa9cca0f710244cbccef`: moved the full 1,000-row requirement to the repository-level audit while allowing deliberately small unit-test fixtures; the production audit still fails closed unless both frozen files contain exactly 1,000 rows.
- `a83eb63303558eea00bd1c0c9d3080bb79d145e8` and `bf53e30fc785d883cd8af1c53e4409dc5168d854`: made the three C1 records' “no WordNet / no named-entity inference” boundary explicit and added a negative test.
- `a41cae0305f48e48971833cc479543c68ad6e10b`: repaired the new adversarial test to mutate a copied packet rather than a helper method.
- `62e3e61f308a066c542197ae8328f2858c582eea`: corrected C1 packet indexing. Its `shortlist_index` is zero-based within the 200-entry C1 slice, not the global 1,000-row array; the auditor now checks the C1 slice and enforces exactly 200 C1 rows.
- `09c6f3617a2b8276a37fb1470ae7d4d61b144848`: corrected the corresponding adversarial fixtures to mutate the C1 row at its global offset.

No reviewer identity, signature, reviewed flag, approval, audio signoff, device signoff or deployment field was created by these repairs.

### Actual GitHub Actions verification

**Current code-under-test commit:** `09c6f3617a2b8276a37fb1470ae7d4d61b144848`.

- [Run 46562972887 — CEFR-1000 staging structural checks](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46562972887): **success, 8/8 jobs**. A1, A2, B1, B2 and C1 structural jobs each reported exactly 200 provisional entries and zero structural errors. The provisional-review provenance job passed, reporting 95 dated author-side evidence notes and 443 canonical task IDs referenced; the A1 and C1 packet auditors and their adversarial tests passed. The fail-closed staging tests and release-preflight adversarial tests passed. The preflight still correctly blocked release because the independently signed release manifest, independent evidence file and release-QA evidence file are absent.
- [Run 46562972861 — CEFR-1000 five-level structural QA](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46562972861): **success, 11/11 jobs**. All five level-specific structural jobs passed, all five level-specific adversarial regression jobs passed (455 tests in each level job), and the provisional corruption/release-refusal regression passed.
- [Run 46561955602 — go-live evidence QC, staging only](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46561955602): **success as a documentary QC run only**, on earlier commit `fc208d84dbed8664368311d937026e8ecb48263b`; this does not mean the release passed. Its actual log reported 0/1,000 independent review packets, 0 fully checked, 0 George/Emma both-voice listening signoffs and production confirmation false. It explicitly blocked the missing independent manifest/evidence/QA files, missing real physical-iPhone and British-audio evidence, and missing measured Pages usage. It also passed the production-preservation check. The blocker artifact is [artifact 15446565742](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46561955602/artifacts/15446565742), SHA-256 `04fcea7a8b523dbf548fee8e84611e4c19c1112dda80612dbce4d4ee0da5acf0`.

Earlier failed runs were not hidden: `46562118275`, `46562287197`, `46562410004`, `46562500929`, `46562666257` and `46562765356` exposed the successive provenance, task-source separation, WordNet-disclosure, fixture and C1-indexing defects above. Each was inspected at job-log level and repaired before the two current structural workflows passed.

### Exact inventory and release status

A fresh read of both frozen JSON files confirms 1,000 shortlist rows and 1,000 unique task IDs; 1,000 unique headwords; exactly 200 entries and 200 tasks at each of A1, A2, B1, B2 and C1; all 1,000 tasks still pending, unapproved and unassigned; and zero true English, Myanmar, example, CEFR, pronunciation or release-reviewed flags.

| CEFR | Written | Independent English | Independent Myanmar | Independent examples | Independent exact-sense/CEFR | Fully checked / approved |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| A2 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| B1 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| B2 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| C1 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| **Total** | **1,000/1,000** | **0/1,000** | **0/1,000** | **0/1,000** | **0/1,000** | **0/1,000** |

- George/Emma British headword/example audio: 0 generated; 0 real listening signoffs.
- Browser/mobile regression: no current-branch full regression run evidenced; the go-live QC checked browser UI syntax only.
- Physical iPhone Safari review: no evidence.
- GitHub Pages: policy limits were checked mechanically (1 GB site size, 100 GB monthly bandwidth, 600-second deployment and native 10 builds/hour); actual measured production usage remains absent.
- Final human production-preservation signoff: absent.
- Confirmed production deployment: false.

The current `main` head remains `dca0db7aa30118ecc18350db8dc406e6cac91554`; staging head at this verification point is `09c6f3617a2b8276a37fb1470ae7d4d61b144848`. No merge, publication, production deployment or main-branch edit occurred. The 54 lessons, separate IELTS 1,000-word bank, established George/Emma production audio and privacy assets remain protected.

**Disposition: STAGING ONLY.** Structural CI is now green on the current code-under-test commit, but that is not independent linguistic approval or release readiness. All 1,000 remain on editorial hold.


## Post-report revalidation on report commit 8c655058ecc2bdfb276df04e946b2b6a4261299c

The report-only commit triggered a fresh set of staging workflows. Actual run/job conclusions:

- [46563336943 — staging structural checks](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46563336943): success, 8/8 jobs.
- [46563336944 — staging structural QA](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46563336944): success, 14/14 jobs, including five level-specific structural checks, five Node cross-level checks, corrupted-provisional-data rejection, audio-evidence adversarial checks and explicit release denial.
- [46563336853 — five-level structural QA](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46563336853): success, 10/10 jobs, including A1 and C1 author-side packet audits and five CEFR level-specific structural jobs.
- [46563336835 — independent evidence gate](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46563336835): success, 1/1 job; it confirms authenticated independent evidence is missing and does not grant approval.
- [46563336866 — go-live evidence QC, staging only](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46563336866): success as a documentary gate run (85/85 steps), **not** release approval or deployment. The actual log reports 0 independent word-review packets, 0 independent English/Myanmar/example/exact-sense CEFR checks, 0 George/Emma both-voice listening signoffs, no real audio listening receipts, no matched desktop/mobile Chromium and WebKit regression evidence, no physical iPhone Safari evidence, no measured Pages usage, no final human preservation evidence and no formal release-candidate approval. It separately confirms that the staging migration did not modify protected production assets.

Latest blocker artifact: [15446916694](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46563336866/artifacts/15446916694), SHA-256 `8dda8c7568a29146befe1dace1791abe74e56598be752c8ad35ee91c835a1c31`.

These fresh green structural/documentary runs confirm that the safeguards execute; they do not change any of the 1,000 editorial holds or turn absent human/device/audio/hosting evidence into approvals. **STAGING ONLY.**


---

## Automation run 10 — four-word B2 exact-sense research and source-lead update (2026-12-01)

### New source research

Added [draft/CEFR-1000-EVIDENCE-2026-12-01-B2-SOMEWHAT-TO-CALM-EXACT-SENSE-AND-MYANMAR-TRIAGE.md](draft/CEFR-1000-EVIDENCE-2026-12-01-B2-SOMEWHAT-TO-CALM-EXACT-SENSE-AND-MYANMAR-TRIAGE.md) for B2 tasks CEFR1000-B2-0606 somewhat, CEFR1000-B2-0607 surely, CEFR1000-B2-0611 prepare and CEFR1000-B2-0612 calm. The note records the frozen shortlist/task/starter provenance, official Cambridge and Oxford source URLs, observation date 2026-12-01, exact selected senses, source-access limitations, English/example grammar, Myanmar editorial suggestions, and the historical WordNet/named-entity boundary. All findings are author-side leads only.

Key conflicts retained without changing the shortlist:
- **somewhat:** Cambridge English C1; Oxford 3000 PDF/current combined-list B2; the Oxford entry's embedded word-list metadata surfaced A2. The Oxford surfaces are internally inconsistent.
- **surely:** Cambridge B2 versus Oxford 3000 by CEFR PDF B1. The selected example is agreement-seeking, not an unqualified claim of certainty.
- **prepare:** Cambridge A2 for the GET READY sense; Oxford 3000 by CEFR PDF A1, while the current combined Oxford list surfaced B2. This is an unresolved Oxford version/list conflict as well as a challenge to provisional B2.
- **calm:** Cambridge and Oxford both show B1 for the person-state adjective, challenging provisional B2.

Cambridge direct entry opens returned HTTP 403. The Oxford evidence is a mixture of official search-indexed PDF/list extracts and one directly retrieved Oxford American entry for surely that did not show a CEFR level. No direct-page verification or independent reviewer signoff is claimed.

### Review-task source leads and frozen counts

The four tasks' source_evidence_urls and source_observed_on fields now contain dated author-side leads only. Current task source-lead coverage is:
- A1: 2/200 tasks
- A2: 2/200 tasks
- B1: 5/200 tasks
- B2: 6/200 tasks
- C1: 18/200 tasks
- Total: 33/1,000 tasks; 65 retained URL entries.

Updated review-task blob: b1ddf387c34b8e0075e85ad87dab8dec099b5989. Updated review-task commit: c9fca1de3f1bb58e964c660210252cea196dc009. New evidence-note commit: 51c8c46fb68845105efc38bb67d4ed13b17369b5. The 1,000-row provisional shortlist blob remains 475e68ae17ab97bd937e73e5ce4794e0dcd76551.

### Exact editorial and release status

| CEFR | First-pass written | Independent English | Independent Myanmar | Independent examples | Independent exact-sense/CEFR | Fully checked / approved |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| A2 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| B1 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| B2 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| C1 | 200/200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 |
| **Total** | **1,000/1,000** | **0/1,000** | **0/1,000** | **0/1,000** | **0/1,000** | **0/1,000** |

All 1,000 tasks remain pending, unassigned and unapproved. All 1,000 shortlist entries remain on editorial hold. No reviewed flag, reviewer identity, signature, approval, CEFR level, English definition, Myanmar meaning, example, audio or production field was changed. The source register remains a separate 16-record author-side register; the new four-word note is not counted as independent evidence.

### Protected release gates

No audio was generated or listened to; George/Emma both-voice listening remains 0/1,000. No matched desktop/mobile Chromium and WebKit regression, physical iPhone Safari evidence, measured production Pages usage, final human production-preservation signoff or confirmed production deployment was added. The 54 lessons, separate IELTS 1,000-word bank, established George/Emma production audio and privacy assets remain protected.

**Disposition: STAGING ONLY — the new research improves the reviewer queue but does not approve or release any entry.**


---

## Automation run 10 — provenance repair and actual CI verification (2026-12-01)

### Provenance repair after the dated source-lead update

The review-task inventory remains bound to the frozen 1,000-row shortlist, but its Git blob changed when four B2 author-side source URL/date fields were added. The resulting current review-task blob is **b1ddf387c34b8e0075e85ad87dab8dec099b5989**. CI correctly rejected older source packets whose recorded task-file blob pins still pointed to the prior snapshot.

The following author-side research packets were re-pinned to the current review-task blob without changing their researched words, source observations, shortlist rows or review decisions:
- A1 pronouns/determiners (10 records)
- C1 tenth Oxford topic/C2 conflict (4 records)
- C1 Cambridge 0801–0810 level conflicts (10 records)
- C1 morphology conflicts
- C1 consistently/naval/popularity conflicts
- C1 naval/treasury exact-sense and named-entity triage
- C1 four unlabelled CEFR triage
- C1 invasion/terrorism B2 conflicts
- C1 signature/diverse/neutral conflicts
- C1 signature/diverse/racism/upgrade/copyright/noble triage
- C1 spy/sacred/legendary POS/sense triage

Five audit-script task-blob pins were also updated. The A1 pronoun/determiner auditor's shortlist, task, prior Oxford packet and packet blob pins were separately reconciled; its prior Oxford packet SHA remains 58f3e5f786c86f16979c562249c1688c63f5f2e1 and its current A1 research packet SHA is 15fafd165a5461b518bff4ae3a0f0bc3790c5fdc. This was a provenance-only repair. No reviewer or approval fields were added.

### Verified GitHub Actions runs

All three final verification runs below checked staging commit **cf721bc197c18e5ac52458ad5e68648f80b384fb**:

- [Five-level structural QA — run 46566429700](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46566429700): **success**. Actual A1, A2, B1, B2 and C1 job logs each reported exactly 200 provisional entries and 200 review tasks, with 0 independently verified and release BLOCKED.
- [Staging structural checks — run 46566429757](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46566429757): **success**. All five level checks, fail-closed provisional provenance and adversarial/default-deny tests passed. The release preflight explicitly remained blocked because the separately approved manifest, independent evidence ledger and release-QA artifact are absent.
- [Go-live evidence QC, staging only / no deployment — run 46566429677](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46566429677): **success, 85/85 steps**. The 96-note provenance validator passed; the C1 and A1 research-packet audits passed; all configured adversarial research/approval-forgery tests passed; the Pages-limit negative tests passed; and the protected-production-path diff guard passed. This is a successful QC run that records blockers, not a successful release.

The go-live run uploaded artifact **cefr-1000-go-live-blocker-report**, artifact ID **15449180264**, size **1,578 bytes**, SHA-256 **7c5aefaee4f00b563cb06eaae6d3b084ce946c78a778038c63e10b3094a9b0a6**. [Blocker report artifact](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46566429677/artifacts/15449180264).

The launch-readiness audit in that run reported:
- provisional written: A1/A2/B1/B2/C1 = **200 each**
- independent English: **0 each**
- independent Myanmar: **0 each**
- independent examples: **0 each**
- independent exact-sense CEFR: **0 each**
- fully checked: **0 each**
- both-voice George/Emma listening complete: **0 each**
- actual production confirmed: **false**

### Current source-lead coverage

The separate review-task inventory now has dated author-side source leads on:
- A1: 2/200 tasks
- A2: 2/200 tasks
- B1: 5/200 tasks
- B2: 6/200 tasks
- C1: 18/200 tasks
- Total: **33/1,000 tasks**, with **65 retained URL entries**.

These remain research leads, not independent approvals. The separate source evidence register remains 16 records. The four new B2 tasks remain PENDING_INDEPENDENT_REVIEW.

### Exact remaining release blockers

The actual launch-readiness audit reported:
1. No separately independently approved 1,000-entry release manifest.
2. Only 0/1,000 independent word-review packets.
3. No complete 200-per-level independent English, fluent Myanmar, original-example and exact-sense/CEFR signoffs.
4. No real George/Emma headword-and-example listening receipts.
5. No matched final-manifest desktop/mobile Chromium and WebKit regression evidence.
6. No verified physical iPhone Safari and British-audio evidence.
7. No measured GitHub Pages size/bandwidth/deployment-limit receipt.
8. No final independently signed preservation receipt for the 54 lessons, separate IELTS 1,000-word bank, established George/Emma production audio and privacy assets.
9. No approved release candidate and no independently confirmed live production deployment.

The separate staging diff guard did pass: protected production paths were untouched by this staging migration. That does not replace the missing final preservation signoff. The current main head observed during this run is **dca0db7aa30118ecc18350db8dc406e6cac91554**; no main-branch write, merge, production publish or deployment was performed.

**Disposition remains STAGING ONLY.** The 1,000-word scope, five 200-word quotas and branch name are unchanged. All 1,000 shortlist entries remain on editorial hold; all 1,000 review tasks remain pending, with 0 independent approvals. No audio was generated or listened to, no physical iPhone test was claimed, no hosting measurement was claimed, and no production deployment was attempted.


---

## Automation run 11 — C1 batch 58–59 publisher evidence and repaired provenance gate (2026-12-01)

### New author-side C1 research packet

Added a paired Markdown/JSON evidence packet:

- `draft/CEFR-1000-EVIDENCE-2026-12-01-C1-BATCH58-59-EXACT-SENSE-CEFR-MYANMAR-TRIAGE.md`
- `draft/CEFR-1000-EVIDENCE-2026-12-01-C1-BATCH58-59-EXACT-SENSE-CEFR-MYANMAR-TRIAGE.json`

The packet is pinned to frozen shortlist blob **475e68ae17ab97bd937e73e5ce4794e0dcd76551**, unchanged review-task blob **b1ddf387c34b8e0075e85ad87dab8dec099b5989**, and source batches 58/59:
- batch 58: **da7df62123acfac89a0acedad4652ec499c7ed3d**
- batch 59: **228c772697e4879f6b8a30f85709d188a1df266c**

It adds exact-sense publisher observations and unapproved English/Myanmar/example triage for eight held C1 tasks: `abstruse`, `acrimonious`, `adulation`, `acquiescence`, `assiduous`, `arbitrariness`, `culpability` and `salience` (task IDs CEFR1000-C1-0996, 0997, 0998, 0968, 0972, 0971, 0978 and 0995).

Material CEFR findings:
- Oxford topic metadata shows C2 for **acrimonious**, **acquiescence** and **assiduous**. These are C1-placement challenges requiring independent adjudication; no automatic retiering was made.
- The consulted exact-entry extracts did not show an explicit CEFR band for **abstruse**, **adulation**, **arbitrariness**, **culpability** or **salience**.
- Exact-text searches of the opened Oxford 5000 PDF returned no match for these eight headwords. Oxford 5000 is a curated B2–C1 core list, not an exhaustive CEFR inventory; omission is not proof that a word is outside C1.
- The Cambridge Advanced vocabulary index includes `abstruse`, but advanced-resource inclusion is not a CEFR label.
- Two page-layout traps were explicitly recorded: the Oxford `arbitrariness` page's adjacent C1 `mobilize` widget is not a level label for `arbitrariness`; the Oxford `culpability` page's adjacent B1 `moonlight` widget is not a label for `culpability`.
- English and Myanmar prompts cover over-narrow definitions, blame/reluctance nuance and collocation; examples were checked for grammar only as author-side triage, not independently approved.

Publisher-access limitation is retained: Cambridge direct opens returned HTTP 403, while publisher search-indexed extracts were available. Some Oxford pages were also search-indexed only; `arbitrariness` and `culpability` were directly opened. URLs, observation date and access limitations are retained in both packets. No WordNet version/synset was used; the historical WordNet ancestry audit for batches 58/59 and the wider project remains unresolved. The eight headwords are treated as common lexical forms, not proper names; this is not a project-wide named-entity audit.

The review-task JSON was deliberately **not changed**, preserving its current blob SHA and existing audit pins. Consequently, the task inventory still has dated `source_evidence_urls` on **33/1,000 tasks** (A1 2, A2 2, B1 5, B2 6, C1 18) with **65 URL entries**. The additional eight records are retained in the paired research packet and are not counted as task-file source-lead fields.

### Evidence-note validation failure and repair

The first packet version retained source URLs in JSON but omitted literal URLs from the Markdown note. The fail-closed evidence-note validator correctly rejected it with “no retained source URL”; this caused the initial staging structural/go-live runs **46571505335**, **46571505343**, **46571505388** and **46571508502** to fail. No approval or release was inferred from those failures.

The Markdown note was repaired by adding the publisher URL list and shared Oxford word-list methodology URL. On final staging commit **4b3a198e91bb66e7fb3273a4740384670ceed7fc**, the evidence-note validator passed:
- **97** author-side evidence notes validated
- **449** canonical task IDs referenced
- dates, source URLs, provenance SHAs and non-independent scope present

### Verified GitHub Actions on final research commit

All five runs below checked final staging commit **4b3a198e91bb66e7fb3273a4740384670ceed7fc**:

- [Five-level structural QA — run 46571749068](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46571749068): **success**. Actual A1, A2, B1, B2 and C1 jobs all completed successfully; each log reported 200 provisional entries, 200 review tasks, 0 independently verified and release BLOCKED.
- [Staging structural checks — run 46571749083](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46571749083): **success**. A1/A2/B1/B2/C1 structural jobs, fail-closed review provenance, adversarial tests and release-preflight negative tests all passed. The preflight correctly remained blocked because the approved manifest, independent evidence ledger and release-QA artifact are absent.
- [Staging structural QA — run 46571748996](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46571748996): **success**. Node cross-level and structural checks, corrupted-data rejection, audio-evidence adversarial checks and default-deny checks passed.
- [Independent evidence gate — run 46571749019](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46571749019): **success**. Its actual job confirmed authenticated independent evidence is missing; this is a successful denial check, not an independent-review pass.
- [Go-live evidence QC, staging only / no deployment — run 46571749050](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46571749050): **success, 167 steps** (the conditional final-release enforcement step was skipped because there is no approved release candidate). The 97-note validator passed; all configured research/provenance and synthetic forgery checks passed; Pages-limit negative tests passed; and the protected-production-path guard passed. The run is a successful blocker audit, not a release.

The go-live run uploaded artifact **cefr-1000-go-live-blocker-report**, artifact ID **15450258588**, size **1,578 bytes**, SHA-256 **d68d0ab041fceeef4fdca5c5a97ec26f2f1e61f0978beb5a007020ba03744aa0**. [Blocker report artifact](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46571749050/artifacts/15450258588).

### Current frozen inventory and independent-review counts

The current shortlist and task inventory were re-read and counted:
- **1,000** provisional entries, **1,000** review tasks
- **200** entries/tasks in each of A1, A2, B1, B2 and C1
- **1,000 unique headwords** and **1,000 unique level/headword/POS keys**; no cross-level headword duplicates detected in this snapshot

| Level | Written | Tasks | Independent English | Independent Myanmar | Independent examples | Exact-sense CEFR | Pronunciation | Fully approved |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 200 | 0 | 0 | 0 | 0 | 0 | 0 |
| A2 | 200 | 200 | 0 | 0 | 0 | 0 | 0 | 0 |
| B1 | 200 | 200 | 0 | 0 | 0 | 0 | 0 | 0 |
| B2 | 200 | 200 | 0 | 0 | 0 | 0 | 0 | 0 |
| C1 | 200 | 200 | 0 | 0 | 0 | 0 | 0 | 0 |
| **Total** | **1,000** | **1,000** | **0** | **0** | **0** | **0** | **0** | **0** |

The launch-readiness audit independently echoed 0/1,000 English, Myanmar, example, exact-sense/CEFR, fully checked and both-voice listening signoffs; actual production confirmed remained **false**.

### Exact remaining release blockers

The actual run 46571749050 reported:
1. No separately independently approved 1,000-entry release manifest.
2. Only 0/1,000 independent word-review packets.
3. No complete 200-per-level independent English, fluent Myanmar, original-example and exact-sense/CEFR signoffs.
4. No real George/Emma headword-and-example listening receipts.
5. No matched final-manifest desktop/mobile Chromium and WebKit regression evidence.
6. No verified physical iPhone Safari and British-audio evidence.
7. No evidence of actual measured GitHub Pages hosting usage/limits. The automated check only tested the documented 1 GB size, 100 GB bandwidth, 600-second deployment and native 10-builds/hour constraints; it did not measure actual production usage.
8. No final independently signed preservation receipt for the 54 lessons, separate IELTS 1,000-word bank, established George/Emma production audio and privacy assets.
9. No formally approved release candidate and no confirmed live production deployment.

The protected-production-path diff guard **did pass** on this staging commit: protected production assets were untouched by this migration. This is not the missing final human preservation signoff. The observed main head remains **dca0db7aa30118ecc18350db8dc406e6cac91554**; no main write, merge, publish or deployment was performed.

**Disposition remains STAGING ONLY.** The 1,000-word scope, five 200-word quotas and branch name are unchanged. All 1,000 shortlist entries remain on editorial hold; all 1,000 review tasks remain pending, with 0 independent approvals. No audio was generated or listened to, no mobile/iPhone QA was claimed, no production hosting usage was measured, and no production deployment was attempted.


## Latest 2026-12-01 evidence refresh — C1 exact sense and CEFR risks

Added the author-side packet and note:

- `draft/CEFR-1000-EVIDENCE-2026-12-01-C1-CIVILIAN-COALITION-CONTROVERSIAL-TRIAGE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-01-C1-CIVILIAN-COALITION-CONTROVERSIAL-TRIAGE.md`

The packet contains 3 shortlist tasks and 10 publisher source records, plus one Oxford CEFR methodology source. All were captured as search-result extracts on **2026-12-01**; no direct publisher page was inspected in this pass. Direct opens attempted on publisher pages returned HTTP 403. No CEFR level was inferred from WordNet or from word rarity.

| Task | Frozen POS and sense | New source finding | Editorial risk / hold reason |
|---|---|---|---|
| CEFR1000-C1-0830 — coalition | Noun; alliance/coalition | Oxford's Politics C1 tag is attached to sense 1 (government formed by political parties). Cambridge Learner's confirms the political-party sense but shows no CEFR label. | The example selects the political-party sense, but the frozen definition is broader and closer to Oxford sense 2. C1 support is conditional on aligning the definition with the example's sense. |
| CEFR1000-C1-0829 — civilian | Noun; person outside armed forces/police | Cambridge labels the exact noun sense C2. Oxford's C1 tag is for the adjective, not the noun. | The C1 adjective tag cannot be transferred to the noun. The frozen example “civilian families” uses the adjective although the shortlist POS is noun; example/POS mismatch requires correction. |
| CEFR1000-C1-0831 — controversial | Adjective; causing disagreement | Cambridge Learner's and Advanced Dictionary label the sense B2; Oxford shows Opinion and argument B2 and Feelings B2 topic tags. | Strong publisher challenge to provisional C1; no automatic retiering. |

The task rows now retain their publisher URLs and observation date. The source-task counts above were re-read from the live branch after the update. All three tasks remain `PENDING_INDEPENDENT_REVIEW`; reviewer identity/signature remain null and approval remains false. The first-pass shortlist itself was not edited.

### Review-task pin repair and CI verification

Changing the review-task blob to retain the new source URLs invalidated several historical packet pins. The fail-closed workflows correctly rejected the stale provenance instead of silently accepting it. The following were repaired without changing any review decision:

- Re-pinned nine C1 evidence packets to the current review-task blob.
- Re-pinned the A1 pronoun/determiner research packet and its audit constants.
- Re-pinned the remaining C1 author-side packets and four audit scripts whose task-blob constants were stale.

The repaired current staging commit is `28848c3da4e8df22c6e77a1e835fbd0c59dc4fd3`. Actual run conclusions and job results:

- [Staging structural QA — run 46574768933](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46574768933): **success**. All five Node cross-level structural lanes (A1, A2, B1, B2, C1), structural integrity and release-denial checks completed successfully.
- [Staging structural QA — run 46574769020](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46574769020): **success**. All five provisional structural lanes and all five adversarial structural regression lanes completed successfully.
- [Staging structural checks — run 46574769032](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46574769032): **success**. Fail-closed review provenance, adversarial tests, A1/A2/B1/B2/C1 structural checks and release-preflight denial all completed successfully.
- [Five-level structural QA — run 46574424750](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46574424750): **success** on commit `585030dcef845f76c5fd8c04364996a75bd8a5be`; A1/A2/B1/B2/C1 jobs and the A1 source-packet audit all passed.
- [Go-live evidence QC, staging only / no deployment — run 46574424847](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46574424847): **success** on commit `585030dcef845f76c5fd8c04364996a75bd8a5be`. Actual job steps passed the inventory, evidence-note, source-packet, release-gate, browser syntax, adversarial mutation, Pages documented-limit and protected-production-path checks. The conditional final-release enforcement step was skipped because there was no approved release candidate. The run uploaded blocker artifact ID `15451208784` (1,578 bytes; SHA-256 `dffb0c6bf6dc8b7212ea558c08ffb42a89377a36a47a39344a68f615ffa721ae`).

The go-live job explicitly reported:
- First-pass written: 200 at each level; independent English, Myanmar, example, exact-sense/CEFR and fully checked counts: **0 at every level**.
- Both-voice George/Emma listening signoffs: **0**; actual production confirmed: **false**.
- No independently approved 1,000-entry manifest or independent word-review packets.
- No real George/Emma headword-and-example listening receipts.
- No matched final-manifest desktop/mobile Chromium and WebKit regression evidence.
- No verified physical iPhone Safari and British-audio evidence.
- No measured actual GitHub Pages usage. The documented 1 GB size, 100 GB bandwidth, 600-second deployment and native 10-builds/hour checks passed, but actual production usage was not measured.
- No final independently signed preservation receipt for the 54 lessons, separate IELTS 1,000-word bank, established George/Emma production audio and privacy assets.
- No confirmed production deployment.

The same go-live job's protected-production-path diff guard passed: protected production assets were untouched by the staging work. This is not a substitute for the missing final preservation receipt. The current main head remains `dca0db7aa30118ecc18350db8dc406e6cac91554`; no main write, merge, publish or deployment was performed.

**Current disposition remains STAGING ONLY.** The 1,000-word scope, branch name and five 200-word quotas remain unchanged. All 1,000 entries remain on editorial hold and all 1,000 review tasks remain pending, with **0 independently approved**. No audio was generated or listened to, no physical iPhone QA was claimed, no production hosting usage was measured, and no production deployment was attempted.


### GitHub Pages limits — official documentation rechecked 2026-12-01

The official [GitHub Pages limits documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) was opened directly on 2026-12-01. It states: source repositories have a **recommended 1 GB** limit; the published site may be no larger than **1 GB**; a deployment times out after **10 minutes**; bandwidth has a **soft 100 GB/month** limit; and builds have a **soft 10/hour** limit, with the 10/hour limit not applying when a custom GitHub Actions workflow builds and publishes the site. GitHub also notes that rate limits may apply.

The automated Pages negative-test step checked the documented thresholds and custom-Actions exception. **Actual site artifact size, bandwidth consumption, build/deployment usage and production usage were not measured in this run.** Hosting readiness therefore remains blocked pending measured evidence; the documentation check is not a hosting-capacity signoff.

---

## 2026-12-01 continuation — publisher sense triage, browser regression repair and latest gate results

**Code/workflow head before this report append:** `8e66dc3548b4fc97c1551ffbf5cbc4645f3213a8`  
**Branch:** `cefr-5000-bilingual-qa-staging` (name retained)  
**Frozen shortlist blob:** `475e68ae17ab97bd937e73e5ce4794e0dcd76551`  
**Frozen review-task blob:** `55d893c5ca5eb597e88264ce9b682349e046d7cc`  
**Main head observed:** `dca0db7aa30118ecc18350db8dc406e6cac91554` (unchanged)

### Frozen inventory and review state

The 1,000-word first-pass shortlist still contains exactly 1,000 unique headwords: 200 each at A1, A2, B1, B2 and C1. The separate review-task file still contains 1,000 matching pending tasks.

| Level | Written | Review tasks | Tasks with publisher URLs | URL entries | Independent English | Independent Myanmar | Independent examples | Exact-sense/CEFR signoffs | Fully approved |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 200 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| A2 | 200 | 200 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| B1 | 200 | 200 | 5 | 5 | 0 | 0 | 0 | 0 | 0 |
| B2 | 200 | 200 | 6 | 21 | 0 | 0 | 0 | 0 | 0 |
| C1 | 200 | 200 | 21 | 46 | 0 | 0 | 0 | 0 | 0 |
| **Total** | **1,000** | **1,000** | **36** | **76** | **0** | **0** | **0** | **0** | **0** |

All 1,000 tasks remain `PENDING_INDEPENDENT_REVIEW`; reviewer identity/signature fields remain unset. The 76 URL entries are author-side publisher leads, not 76 independent checks. The new C1 research packet below is separately pinned to the same frozen shortlist/task blobs and does not modify either frozen file.

### New C1 exact-sense and CEFR research packet

Added:

- `draft/CEFR-1000-EVIDENCE-2026-12-01-C1-RACISM-SPY-TREASURY-TRIAGE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-01-C1-RACISM-SPY-TREASURY-TRIAGE.md`
- `tools/audit_cefr1000_c1_racism_spy_treasury.py`
- `tests/test_cefr1000_c1_racism_spy_treasury.py`

The packet binds five existing C1 tasks and records 12 dated publisher search-result extracts:

- **racism** — Cambridge Learner's Dictionary labels the exact noun B2. This directly challenges the provisional C1 assignment; the frozen definition covers unfair treatment but omits the belief/ideology component in the publisher definition.
- **spy** — Cambridge Learner's Dictionary and Cambridge Dictionary both label the exact noun B1. Oxford's C1 War and conflict / Jobs labels are topic tags, not an exact word-level CEFR label, and must not be used to override the B1 evidence.
- **abortion** — Cambridge labels the frozen intentional-ending noun sense C1. Oxford's Life stages C1 and Healthcare C1 markers are sense/topic tags, not a universal word-level band.
- **noble** — Cambridge labels the selected moral adjective sense C1; Oxford's Personal qualities C1 marker is attached to the corresponding sense. The example “a noble cause” selects that moral sense rather than the social-rank sense.
- **treasury** — the captured Cambridge entries show no explicit CEFR band. Oxford's Money C2 marker is a topic tag on the government-department sense, not a C2 word-level label. The publishers present the institution as “the Treasury”; the frozen lowercase headword/example therefore retain a capitalization/canonical-form and possible named-entity issue for human adjudication.

The packet separates **5 exact headword/POS CEFR labels**, **4 publisher topic-tag records** and **3 records with no explicit CEFR label**. It records two direct cross-level challenges (racism and spy) and one treasury institutional-form warning. All 12 publisher entry URLs were directly attempted on 2026-12-01 and returned HTTP 403; the recorded evidence is search-result extracts, not direct page inspection. The Oxford CEFR methodology search extract is retained separately to prevent topic tags being promoted into word-level CEFR judgements.

The packet remains author-side only: all five tasks stay on hold; no English, Myanmar, example, CEFR or approval flags were changed; no reviewer was invented; no WordNet version/synset was used to assign CEFR. Historical WordNet ancestry and project-wide named-entity/homonym review remain unresolved. The treasury named-institution question is explicitly left for independent adjudication.

### Browser regression and CI repairs

The Playwright 1.55.0 browser matrix initially encountered an unsupported Ubuntu 26.04 image when `ubuntu-latest` rolled forward. The browser-regression matrix is now pinned to `ubuntu-24.04`, which supports the pinned Playwright runner. The next browser run exposed two genuine test/UI issues: an unscoped “Lessons” locator matched duplicate links, and the desktop top bar exceeded a 1440-pixel viewport by 46 pixels. The locator now scopes to the named Main navigation landmark, and a responsive desktop rule reduces header spacing/side padding at common laptop widths.

The staging browser workflow now also triggers when CEFR evidence Markdown notes or `tools/audit_cefr1000*.py` audits change, so evidence changes cannot silently bypass the regression workflow.

Latest complete browser/structural run:

- [Staging structural QA — run 46582341786](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46582341786): **success** on commit `8e66dc3548b4fc97c1551ffbf5cbc4645f3213a8`. All five provisional level structural lanes, all five adversarial structural lanes, the corruption/release-refusal checks and all four Playwright projects completed successfully: desktop Chromium, desktop WebKit, mobile Chromium and mobile WebKit.
- [Five-level structural QA — run 46582115079](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46582115079): **success** on commit `2b1444717a386b13ff60193249263f794fc02234`. A1/A2/B1/B2/C1 lanes and the new five-task C1 racism/abortion/spy/noble/treasury audit passed; all 13 adversarial tests for that packet passed.
- [Staging structural checks — run 46582115123](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46582115123): **success**. Five-level structural, fail-closed provenance, adversarial and release-preflight checks passed.
- [Staging structural QA — run 46582115087](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46582115087): **success**. Node cross-level structural lanes, structural integrity and explicit release-denial checks passed.
- [Independent evidence gate — run 46582115117](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46582115117): **success as a fail-closed gate**. This is a mechanical refusal/readiness check, not independent human review.
- [Go-live evidence QC — run 46582115124](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46582115124): **success as a staging-only diagnostic report; no deployment**. The job validated 100 author-side evidence notes referencing 449 canonical task IDs and passed the Pages documented-limit and protected-production-path checks. Its report explicitly keeps release blocked.

The Playwright result is a staging browser simulation/regression pass, **not** a final-approved-manifest release signoff and **not** physical iPhone Safari evidence. The Go-live diagnostic still reports no matched final-manifest browser evidence because no independently approved release manifest exists.

### Current release blockers — unchanged

The latest go-live diagnostic still reports:

- 0 independently approved words and no separate independently signed 1,000-entry release manifest.
- 0 independent English, Myanmar, original-example and exact-sense/CEFR signoffs at every level.
- 0 actual George/Emma headword-and-example listening receipts; 0 both-voice listening signoffs.
- No real physical iPhone Safari review or British-audio evidence. Playwright mobile emulation is not a physical iPhone test.
- No measured actual GitHub Pages site size, bandwidth, build/deployment usage or production hosting consumption. Documented limits were checked only.
- No final signed preservation receipt for the existing 54 lessons, separate IELTS 1,000-word bank, established George/Emma production audio and privacy assets.
- No formally approved release candidate and no confirmed production deployment.

The protected-production-path diff guard passed; the existing production asset paths were untouched. The main head remains `dca0db7aa30118ecc18350db8dc406e6cac91554`. No main write, merge, publication or deployment was performed.

**Disposition: STAGING ONLY.** The browser/structural test improvements and the new publisher research packet are useful author-side progress, but they do not constitute independent word approval, real audio listening, physical-device QA, measured hosting signoff or a production release. All 1,000 words remain on editorial hold.



## Latest source conflict, exact counts and CI revalidation — 2026-12-01 (current staging snapshot)

This addendum supersedes earlier source-pointer totals in this report. It was recalculated from the current shortlist blob `475e68ae17ab97bd937e73e5ce4794e0dcd76551` and review-task blob `d9b5dc04b3632ee263a6332b53f9c0d7b5990726`.

### New C1 exact-sense / CEFR conflict: misconstrue

Added the author-side packet and note:

- `draft/CEFR-1000-EVIDENCE-2026-12-01-C1-MISCONSTRUE-OXFORD-B2-EXACT-SENSE-CONFLICT.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-01-C1-MISCONSTRUE-OXFORD-B2-EXACT-SENSE-CONFLICT.md`

Task `CEFR1000-C1-0990`, source batch 58 index 44, remains provisional C1. Oxford's directly inspected [Advanced Learner's Dictionary entry](https://www.oxfordlearnersdictionaries.com/definition/english/misconstrue) identifies the verb sense as understanding someone's words or actions wrongly and displays an **Oxford 5000 B2** tag on that same headword entry (observation 2026-12-01; direct page lines 88–140; HTTP 200). This is a strong publisher-list challenge to the provisional C1 placement, but the word-list tag is page-level evidence, not a separate independent sense adjudication; no automatic retiering was made.

Cambridge's two search extracts corroborate the same transitive verb sense, but both direct page opens returned HTTP 403. The US extract's “Intermediate English” heading is **not a CEFR label** and was not mapped to B1 or B2. The frozen English meaning is sense-aligned. The Myanmar candidate `တစ်စုံတစ်ဦး၏ စကား သို့မဟုတ် လုပ်ရပ်ကို မှားယွင်းစွာ အဓိပ္ပာယ်ကောက်ယူသည်` is only a prompt for a fluent reviewer. The original example “Please do not misconstrue my question as criticism of your work.” is grammatical: negative imperative + base verb, with the pattern `misconstrue X as Y`. No shortlist field was changed.

A fail-closed auditor and 15 adversarial tests were added to the five-level workflow. The audit binds the source packet to the frozen shortlist/task/source blobs, exact task/headword/POS, direct-page line range, Oxford B2 tag, Cambridge 403 provenance, and the still-pending review row. It rejects mapping “Intermediate English” to CEFR, forged page access, changed task/source pointers, reviewer identities, approvals, WordNet-derived CEFR and altered frozen examples.

**Important task boundary:** the separate review-task row was not modified. Its `source_evidence_urls` remains empty and `source_observed_on` remains null. The new URLs and observation date are retained in the separate evidence packet; they are not counted as task-level source pointers and do not constitute an independent review. The historical WordNet audit and project-wide named-entity/homonym audit remain NOT PERFORMED.

### Recomputed exact inventory and independent review counts

| CEFR level | Written shortlist | Editorial hold | Independent English | Independent Myanmar | Independent examples | Independent exact-sense/CEFR | Fully checked / approved | Review tasks with dated source pointers | Task-level source URLs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A1 | 200/200 | 200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 | 2 | 2 |
| A2 | 200/200 | 200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 | 2 | 2 |
| B1 | 200/200 | 200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 | 5 | 5 |
| B2 | 200/200 | 200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 | 6 | 21 |
| C1 | 200/200 | 200 | 0/200 | 0/200 | 0/200 | 0/200 | 0/200 | 42 | 99 |
| **Total** | **1,000/1,000** | **1,000** | **0/1,000** | **0/1,000** | **0/1,000** | **0/1,000** | **0/1,000** | **57** | **129** |

The 1,000 shortlist entries have 1,000 unique lowercase headwords and 1,000 unique level/POS/English-sense keys. All 1,000 remain on editorial hold; all review dimensions remain pending; all task approvals are false; all shortlist review/release flags remain false. The 129 task-level URLs above exclude the separate author-side source packets for misconstrue and invasion/terrorism; these packets intentionally preserve their source URLs and observation dates without changing the review-task blob.

### CI runs, actual conclusions and repair history

- [46613388413 — five-level structural QA](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46613388413), commit `c8e9ae5ff50888f87a5ca2a949a6f4510189faf6`: **13/13 jobs succeeded**. All A1/A2/B1/B2/C1 structural lanes passed; the new C1 misconstrue research job passed and its log reports **15 tests passed**. The log explicitly says the B2 conflict audit passed while editorial hold and zero approval were preserved.
- [46613388933 — staging structural QA](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46613388933), the same commit: **15/15 jobs succeeded**. All five provisional structural lanes and five adversarial lanes passed. Desktop Chromium, desktop WebKit, mobile Chromium and mobile WebKit each ran five Playwright tests successfully. The mobile-WebKit log confirms the provisional CEFR route stays fail-closed, navigation works at mobile/desktop breakpoints, there is no horizontal overflow, skip navigation is keyboard reachable, and the page makes no third-party requests. This is browser emulation on staging, not physical iPhone Safari and not final-release-candidate signoff.
- [46613206711 — go-live documentary QC](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46613206711), commit `160877f964c875b8df233c8be165d3167a32efb8`: **1/1 job succeeded as a report-only blocker audit**. Its log reports 200 written per level; 0 independent English, Myanmar, example, exact-sense/CEFR or fully checked entries; 0 both-voice listening signoffs; and actual production confirmation `False`. It explicitly blocks the missing approved manifest, 0/1,000 independent review packets, real George/Emma listening, matched release browser/mobile evidence, physical iPhone Safari, measured Pages limits, final 54-lesson/IELTS/audio/privacy preservation receipt and formal release approval. It confirms protected production paths were untouched. It did not deploy.
- [46613206751 — independent evidence gate](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46613206751): **1/1 job succeeded as a controlled denial**; the log verifies 1,000 provisional, zero independently approved and no release permission.

The first misconstrue audit commit `160877f964c875b8df233c8be165d3167a32efb8` had a genuine implementation error: its Git blob hash helper used an incorrectly escaped separator, so the new audit reported shortlist, task and source SHA mismatches. This was not treated as a pass. Runs [46613206862](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46613206862) and [46613206775](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46613206775) failed on that defect; their logs show the new baseline audit test failing on the three SHA checks. Commit `c8e9ae5ff50888f87a5ca2a949a6f4510189faf6` corrected the Git blob NUL separator and added a dedicated regression test; the subsequent five-level and staging runs above passed. The failed runs remain visible in Actions history.

### Audio, device, hosting and production gates — still blocked

- `cefr-audio-manifest.js` remains `UNVERIFIED_DRAFT_DO_NOT_PUBLISH` with an empty `clips` object: **0 CEFR-1000 headword clips and 0 example clips** in that manifest. There are no George or Emma final-shortlist listening receipts and no real listening signoffs. The protected production `audio-manifest.js` and existing audio remain untouched.
- The passing Playwright desktop/mobile matrix is staging regression only. It does not replace testing against an independently approved release manifest or a real physical iPhone Safari review. No physical-device evidence is recorded.
- `draft/CEFR-1000-RELEASE-GATE-EVIDENCE.json` still records every mandatory gate as `NOT_VERIFIED`. GitHub Pages documented limits are recorded, but actual repository/published artifact size, monthly bandwidth, build rate and deployment duration have not been measured and signed off.
- No final preservation receipt is supplied for all 54 lessons, the separate IELTS 1,000-word bank, established George/Emma production audio and privacy assets. The staging go-live diff check did pass and reported that protected production paths were untouched; this is not a final signed preservation receipt.
- No approved release candidate, production deployment run, live-site HTTP 200 confirmation or production manifest verification exists.

**Disposition remains STAGING ONLY.** No shortlist retiering, task approval, merge, main-branch write, publication or deployment was performed. All 1,000 words remain on editorial hold.


## Partial GitHub Pages size measurement — 2026-12-01

A fresh GitHub API snapshot of the staging branch at `f17d88fe8cc7fc2f7b7cda7099611af22088f3d0` measured:

- Recursive staging Git-tree blob sum: **157,214,760 bytes (149.93 MiB)** across 6,227 blobs. This is a source-tree snapshot only; it excludes Git history and is not the published Pages artifact.
- Repository API metadata: **127,163 KiB (approximately 124.18 MiB)**. The repository's default branch is `main`; this repository-level figure is not a branch-specific staging measurement.
- These partial values are below the documented 1 GiB repository/site size figures, but they do **not** verify the total source repository including history or the final published artifact.
- Published CEFR-1000 artifact bytes, real monthly bandwidth, Pages build/deployment duration and production build rate remain unmeasured. No final production deployment exists from which to obtain those measurements.

Therefore the `github_pages_hosting` gate remains `NOT_VERIFIED`; this partial measurement is recorded as context only and is not a hosting signoff.


## Latest fail-closed CI revalidation — 2026-12-01

The report-only snapshot `ffa31a6e2b4ec12bea235b28bfaa2e493e882ea1` was rechecked by the following actual Actions runs, all with successful overall conclusions:

- [46614501103 — staging structural QA](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46614501103): **14/14 jobs succeeded**, including A1/A2/B1/B2/C1 structural integrity, Node cross-level structural checks, corrupt-data rejection, audio-evidence adversarial checks and explicit unverified-release denial.
- [46614501447 — five-level structural QA](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46614501447): **13/13 jobs succeeded**, including all five CEFR lanes and the C1 misconstrue audit. Its job log reports **15 tests passed** and preserves the editorial hold / zero-approval boundary.
- [46614501275 — independent evidence gate](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46614501275): **1/1 job succeeded** by confirming that authenticated independent evidence is still missing.
- [46614501163 — go-live documentary QC](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46614501163): **1/1 job succeeded as a report-only blocker audit**. Its actual log again reports 200 written per level, zero independent English/Myanmar/example/exact-sense/CEFR checks, zero fully checked, zero both-voice listening signoffs and production confirmation false. It blocks release for the missing approved manifest, independent reviews, real George/Emma listening, final-manifest browser/mobile evidence, physical iPhone Safari, measured Pages limits, final production-preservation receipt and formal approval. It also confirms protected production paths remain untouched. This successful job is not a deployment.

The staging browser matrix on the preceding code commit `c8e9ae5ff50888f87a5ca2a949a6f4510189faf6` remains [46613388933](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46613388933), **15/15 jobs succeeded** with four browser projects (desktop Chromium/WebKit and mobile Chromium/WebKit), five tests each. It is still staging emulation, not physical iPhone Safari or final-release-candidate signoff.


## Additional Oxford 5000 B2 corroboration — 2026-12-01

The invasion/terrorism research packet was strengthened with two direct Oxford 5000 PDF observations. The opened [Oxford 5000 by CEFR level PDF](https://www.oxfordlearnersdictionaries.co.uk/external/pdf/wordlists/oxford-3000-5000/The_Oxford_5000_by_CEFR_level.pdf) places `invasion n.` at line 294 and `terrorism n.` at line 449 within the B2 section (heading lines 3–5). These are additional publisher word-list observations alongside the Cambridge learner-dictionary extracts and Oxford War and conflict topic list; they do not constitute independent CEFR adjudication.

The packet now contains seven dated publisher source records: three Cambridge records, two Oxford topic-list records and two Oxford 5000 PDF records. Cambridge direct-page access remains HTTP 403; the Oxford topic page and Oxford 5000 PDF were directly opened. Both C1 provisional entries remain unchanged and held. The review-task blob currently observed on the staging branch is `d9b5dc04b3632ee263a6332b53f9c0d7b5990726`; all 1,000 review tasks remain pending and independently approved count remains zero.


## New source-conflict CI safeguard — 2026-12-01

The staging-only workflow `.github/workflows/cefr-1000-structural-qa.yml` now includes a dedicated `C1 invasion/terrorism B2 source audit (author-side only)` job. It runs the read-only publisher-evidence auditor and the adversarial packet tests on the staging branch. The path filter includes the audit/test files and excludes report-only Markdown updates so refreshing this report does not recursively trigger the structural suite.

The workflow change was committed as `5459eebe92b45d5bf4724dbaf4d0aba0183521dc`. The final packet update is `dd916cb4e66fd2d0f4f8268922e5d8d972054714`, the corrected note provenance is `99b07038f0962a2b0a95fab0c7167f0c4618ee5f`, the final auditor safeguard is `4e6329d65adf7c201bad32e7456452a781f85cf2`, and the final adversarial tests are `47356101fb47f536ed06702f2de39f8d971d1656`; all are on `cefr-5000-bilingual-qa-staging`. The GitHub connector returned no commit status checks and no PR-triggered workflow runs for that direct-push commit, and no push-run ID/job log was available in this verification. Therefore this newly added job is **not yet counted as CI-passed**. The last independently retrieved completed Actions evidence remains runs `46614501103`, `46614501447`, `46614501275` and `46614501163` on the preceding verified staging snapshot. No new run conclusion is inferred.

The last retrieved completed source-audit job for these two rows was job `142527949185` in run [46614501447](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46614501447), on earlier staging commit `ffa31a6e2b4ec12bea235b28bfaa2e493e882ea1`. Its actual log shows the packet audit passed and **18/18 tests passed**. That run predates the Oxford 5000 PDF additions and the new note-hash regression test; it does **not** validate the current 21-test version. The current version remains uncounted as CI-passed until its own completed run and logs are retrieved.

The review-task blob remains `d9b5dc04b3632ee263a6332b53f9c0d7b5990726`; the shortlist remains `475e68ae17ab97bd937e73e5ce4794e0dcd76551`. The two C1 rows remain held and no approval, retiering, merge, publication or deployment occurred.


## Second-pass C1 cross-publisher triage — 2026-12-01

Added `draft/CEFR-1000-EVIDENCE-2026-12-01-C1-CROSS-PUBLISHER-TRIAGE-02.json` and its human-readable companion note. The packet maps 11 provisional C1 headwords to their frozen shortlist records and pending task IDs, retains publisher URLs, source capture methods, 2026-12-01 observation dates, exact-sense comparisons, Myanmar wording prompts and example-grammar observations.

| Evidence group | Items | Finding |
|---|---:|---|
| Cross-publisher label disagreement | 3 | **subsequently** (Cambridge C1 / Oxford B2), **sustainable** (Cambridge C1 / Oxford B2), **probability** (Cambridge C1 / Oxford B2). |
| Exact-sense publisher label below/above C1 challenging the candidate | 8 | **controversial** (B2), **vulnerable** (C2), **implement** (B2), **precisely** (B2 exactness sense; Cambridge C1 is a separate agreement response), **identical** (B2), **disability** (B2), **additionally** (B2), **accommodate** (Oxford B2 headword/POS only; Cambridge search extract showed no CEFR label). |

All 11 records contain at least one non-C1 publisher label; the three disagreements are preserved for human adjudication rather than resolved by majority vote. Oxford 5000 evidence is a headword/POS band, not a definition-level sense label. Cambridge observations are publisher search-index extracts; several attempted direct page opens returned HTTP 403, so the packet does not claim direct Cambridge page inspection.

Editorial risks surfaced for independent review:
- **vulnerable:** the shortlist's “limited protection” wording is narrower than Cambridge's broader hurt/influence/attack sense; Myanmar alternatives should be assessed without conflating vulnerability with lack of protection.
- **implement:** the Myanmar first pass omits the “system” nuance from the English definition.
- **precisely:** the frozen example selects the B2 exactness sense, not Cambridge's separate C1 agreement-response sense.
- **subsequently:** “ထို့နောက်” may fit the sequential example better than “နောက်ပိုင်းတွင်”.
- **sustainable:** the frozen definition blends generic continuity and environmental/resource senses.
- **identical:** the current example says the documents looked identical but one lacked a signature; grammatically correct, but semantically self-undermining without “at first glance”.
- **disability:** review the Myanmar wording for respectful, person-centred phrasing.
- **additionally:** “ထို့အပြင်” is the concise connective gloss to assess.
- **probability:** “ဖြစ်နိုင်ခြေ” may be more idiomatic than “ဖြစ်ပေါ်နိုင်ခြေ”.
- **accommodate:** the frozen definition combines the provide-space and adjust-to-needs verb senses; the current example illustrates only the first.

Added `scripts/qa/audit_cefr1000_c1_second_pass.py` and `tests/test_cefr1000_c1_second_pass.py`, with a new author-side research-integrity job in `.github/workflows/cefr-1000-release-readiness.yml`. The tests explicitly reject fabricated reviewers/signoffs, approval flags, changed task IDs, altered source pointers, missing URLs and changed CEFR labels. Initial runs exposed a missing literal non-signoff statement and a stale test mutation target; both were corrected in subsequent commits. Verified in [run 46632925879](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46632925879): the C1 and A2 second-pass research-integrity jobs both passed, all five CEFR level structural jobs passed, and whole-manifest structural checks passed. The overall run is red only because the human-evidence/production release job correctly exits non-zero while required human signoffs, audio, device, hosting and deployment evidence are absent. This is an intentional fail-closed denial, not an unexamined test failure.

The review-task JSON itself was not changed by this second-pass packet. All 1,000 shortlist entries remain on editorial hold; independent English, Myanmar, example and exact-sense/CEFR checks remain 0/1,000 and approvals remain 0/1,000.


## A2 exact-sense and cross-level triage — 2026-12-01

Added `draft/CEFR-1000-EVIDENCE-2026-12-01-A2-EXACT-SENSE-TRIAGE.json` and the companion Markdown note. Ten A2 candidate entries were checked against Cambridge publisher search-index sense labels, with exact URLs, observation date, per-sense CEFR labels, frozen shortlist/task pointers, Myanmar prompts and original-example observations retained.

| Triage outcome | Count | Headwords |
|---|---:|---|
| Challenged or ambiguous for the A2 lane | 7 | **world** (current planet sense A1), **team** (work-team example B1), **actually** (A2 truth / B1 surprise / B2 polite-correction senses blended), **public** (B1 noun), **system** (B1 noun), **power** (B2 control sense), **life** (A1/B1/B2 senses; example most naturally B1). |
| Selected sense aligns with A2 | 3 | **company** (business sense), **must** (necessity/obligation sense), **however** (contrast sense). |

Important Myanmar/example prompts: **team**'s Monday meeting example cues a B1 work team rather than A2 sports team; **power**'s အာဏာ and စွမ်းအား may conflate authority with physical strength; **life**'s ဘဝ gloss is broad and the example cues experience/way of living; **actually** blends two discourse functions. The packet is author-side research only. The review-task JSON was not modified and no independent approval was recorded.

Across the A2 and C1 supplemental packets there are 21 author-side research records (10 A2 and 11 C1), with 22 unique publisher URLs retained. A third B1 packet adds 10 records and 11 unique publisher URLs. Its ten source URL/date updates increase the review-task file from 57 tasks/129 URLs to 67 tasks/141 URLs (A1 2/2; A2 2/2; B1 15/17; B2 6/21; C1 42/99). These are author-side research leads only and do not count as independent checks.

## B1 foundational exact-sense and cross-level triage — 2026-12-01

Added the ten-record machine-readable packet `draft/CEFR-1000-EVIDENCE-2026-12-01-B1-FOUNDATIONAL-EXACT-SENSE-TRIAGE.json` and companion note `draft/CEFR-1000-EVIDENCE-2026-12-01-B1-FOUNDATIONAL-EXACT-SENSE-TRIAGE.md`. The packet maps to ten existing B1 review-task IDs, retains 11 unique official publisher URLs, exact CEFR labels, POS/sense alignment, Myanmar prompts, example-grammar observations, observation date and provenance.

| Triage outcome | Count | Headwords |
|---|---:|---|
| Challenged lower-level exact sense in B1 lane | 9 | **weekend** (A1 noun), **rich** (A2 money adjective), **machine** (A2 equipment noun), **band** (A1 music noun), **worst** (A2 adjective; keep B1 noun and B2 adverb separate), **cash** (A2 notes-and-coins sense; separate B1 “money in any form” sense), **trip** (A2 journey noun), **ship** (A2 boat noun), **grow** (A2 plant-growth sense selected by the example). |
| B1 exact-sense alignment lead | 1 | **basic** (B1 main/necessary/simple adjective sense). |

The Oxford wordlist search-index extract independently shows **weekend noun A1** and **worst adjective A2**. Its POS-level bands are not treated as sense-level labels. Cambridge extracts show the other exact sense labels; direct page inspection was not confirmed. The note records the distinction between **worst** adjective/noun/adverb, **cash** physical cash vs money in any form, **rich** wealth vs other uses, and **grow** plant/increase/hair/gradual-change senses. Myanmar prompts distinguish physical cash, wealth, plant growth, and the music-group sense. Example observations confirm the frozen sentences are generally grammatical, while warning that grammatical naturalness does not justify B1 placement.

The task file was updated only for the ten existing B1 tasks' `source_evidence_urls` and `source_observed_on`; the current task blob is `d359cbe47e4ea334fa931efe3fbdde0fa1214928`. No shortlist entry, level, definition, Myanmar gloss, example, reviewer field, review dimension, editorial hold or approval flag was changed. All ten remain pending, and the packet records 0 independent approvals.

Added `scripts/qa/audit_cefr1000_b1_foundational_exact_sense.py` and `tests/test_cefr1000_b1_foundational_exact_sense.py` (17 adversarial tests), and added a B1 research-integrity job to `.github/workflows/cefr-1000-release-readiness.yml`. The job validates frozen source pointers, task/source URL alignment, official domains, capture method, exact-sense labels, and all pending/no-signoff boundaries. The workflow push commit is `28a4834829929a84722b07ed02010df83847e3e5`. The audit was then hardened to pin the expected CEFR label for each publisher/headword observation (commit `2b1d302ad7af947fbb4b58575d6735899115b493`). Its Git object hash implementation was corrected to use Git's NUL-delimited blob header (commit `422475598390f1e3dc822c6a16aa2e73cefb989a`), and a regression test now checks the canonical SHA-1 for a known blob (commit `592d573adace64e535b1d0a14ea6f16eedf863d5`). The tamper suite rejects a forged A1/A2/B1 publisher label, a swapped but still-official publisher URL, Git blob-hash regressions, and false WordNet mapping/source claims. The packet also records official Princeton WordNet context inspected directly on 2026-12-01: WordNet is no longer developed; its reference docs use WordNet 3.0 as the default installation path, separate POS-specific synsets, and describe sense order as a small-corpus frequency estimate. This is a versioning/sense-disambiguation warning only—no per-headword synset ID or legacy mapping is claimed, and named-entity/instance screening remains pending. The connected commit-run lookup returns only PR-triggered runs and returned no run for the staging push; therefore the new B1 research job is **NOT VERIFIED**. Do not infer a pass from the workflow file or older CI runs.

## Verified CI snapshot — staging commit `dde40989d4307fdbfd93e3de5b3b86254b115bc6`

| Run | Result | Actual job evidence |
|---|---|---|
| [46632925879](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46632925879) | Overall failure by design | C1 and A2 source-packet integrity passed; A1/A2/B1/B2/C1 structural jobs and whole-manifest structural job passed. Human-evidence/production release job failed closed because all 1,000 remain unapproved and required external gates are missing. |
| [46633015330](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46633015330) | Success | 8/8 structural, adversarial and provenance jobs passed. |
| [46633015452](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46633015452) | Success | 15/15 jobs passed, including 5 Playwright tests each in desktop Chromium, mobile Chromium, desktop WebKit and mobile WebKit, plus structural/adversarial jobs. These are CI browser simulations, not physical iPhone Safari testing. |
| [46633015563](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46633015563) | Success | 15/15 five-level and cross-level structural/adversarial jobs passed, including the explicit staging-only release-denial job. |
| [46633015468](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46633015468) | Success | Controlled Node.js evidence gate verified `BLOCKED`, independent approvals A1–C1 all 0, and more than 1,009 task/external blockers. |
| [46633015397](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46633015397) | Success | Documentary launch-gate report completed in report-only mode; 0/1,000 independent checks, no George/Emma listening receipts, no physical iPhone Safari evidence, no measured hosting evidence, no production deployment, and no formal preservation receipt. Protected production assets were reported untouched by the staging migration. |
| [46633739588](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46633739588) | Success (pre-current-B1-tranche documentary gate) | Actual `documentary-launch-gate` job completed. Its log reports 0/1,000 independent approvals, 0 real George/Emma listening signoffs, no physical iPhone Safari evidence, no measured hosting, no production deployment, and no formal preservation receipt. It explicitly reports `PASS: protected production assets untouched by staging migration`. This was report-only and predates the ten-record B1 packet; it does not verify the new B1 audit job. |

The run 46633015452 logs show five tests passed in each of the four simulated browser engines. They cover fail-closed provisional routing, navigation at desktop/mobile breakpoints, horizontal overflow, keyboard skip navigation and same-origin/no-third-party loading. They do not attest to an actual iPhone or human audio listening.

## GitHub Pages size and usage review — 2026-12-01

The official [GitHub Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) currently state: source repositories have a **recommended 1 GB** limit; the published site may not exceed **1 GB**; deployments time out after **10 minutes**; bandwidth has a **100 GB/month soft limit**; and builds have a **10/hour soft limit**, except that the 10/hour limit does not apply when using a custom GitHub Actions workflow.

A recursive Git tree snapshot of staging commit `dde40989d4307fdbfd93e3de5b3b86254b115bc6` was complete (not truncated): **6,235 files, 157,345,930 bytes (150.06 MiB)**. GitHub repository metadata reported **127,762 KiB (124.77 MiB)**. These are source-tree/repository measurements, not the final published Pages artifact size or full historical storage. The actual published artifact bytes, real deployment duration, forecast/observed bandwidth and builds-per-hour remain unmeasured, so the hosting gate is **NOT VERIFIED**.

The main branch head remained `dca0db7aa30118ecc18350db8dc406e6cac91554`; all changes in this run were pushed only to `cefr-5000-bilingual-qa-staging`. A path-SHA comparison between main and staging found no changed or missing paths among the 2,326 George-named, 2,326 Emma-named and one IELTS-named paths inspected. The documentary workflow also reported protected production assets untouched. This is not the missing formal preservation receipt for exactly 54 lessons, the IELTS bank, all production audio and privacy assets; that gate remains open.

## B2 core exact-sense and bilingual triage — 2026-12-01

**Status:** AUTHOR-SIDE RESEARCH ONLY — NOT INDEPENDENTLY REVIEWED. Ten existing B2 entries were investigated; no shortlist level, definition, Myanmar meaning, example or review/approval flag was changed.

Added:
- `draft/CEFR-1000-EVIDENCE-2026-12-01-B2-CORE-EXACT-SENSE-TRIAGE.json` — ten frozen exact-sense records with source URLs, CEFR scope, provenance and bilingual/example QA prompts.
- `draft/CEFR-1000-EVIDENCE-2026-12-01-B2-CORE-EXACT-SENSE-TRIAGE.md` — reviewer-facing summary.
- `scripts/qa/audit_cefr1000_b2_core_exact_sense.py` and `tests/test_cefr1000_b2_core_exact_sense.py` — fail-closed source/task/label/hold/signoff integrity checks and 19 adversarial test cases.
- A parallel `b2-core-exact-sense-research-integrity` job in `.github/workflows/cefr-1000-release-readiness.yml`, included in the release-readiness dependency set.

### Main B2 findings

| Headword | Observed evidence | Triage |
|---|---|---|
| personality | Cambridge B2 exact character sense | B2 alignment lead |
| relief | Cambridge B2 exact emotional-relief sense; Oxford B2 noun headword/POS | B2 alignment lead |
| resistance | Cambridge/Oxford exact definitions but no explicit CEFR label; Oxford “Preferences and decisions C1” is a topic tag, not CEFR | Provisional B2 unsubstantiated |
| retail | Oxford B2 noun headword/POS; Cambridge exact Business English sense but no CEFR label | B2 alignment lead with limited exact-sense CEFR evidence |
| shame | Cambridge C1 guilt/shame sense; Oxford B2 noun headword/POS; Cambridge separately labels “a shame” (disappointment) A2 | Cross-publisher/scope tension |
| somewhat | Cambridge C1 “to some degree”; Oxford entry nearby-word label A2; separate Oxford search-index extract surfaced B2 without stable locator | Major unresolved publisher/index conflict |
| surely | Cambridge B2 certainty/near-certainty sense; Oxford B1 topic label is not CEFR | B2 lead; pragmatic nuance matters |
| absolute | Cambridge B2 complete/total sense; Oxford B2 adjective headword/POS | B2 alignment lead |
| advertising | Cambridge B2 commercial-activity sense; Oxford A2 noun headword/POS | Cross-publisher tension |
| constant | Cambridge B2 frequent/persistent sense vs C2 unchanged-level sense | Example selects B2; frozen definition conflates senses |

The source extracts were observed on **2026-12-01**. Cambridge and Oxford direct page access was not confirmed; direct opens returned HTTP 403. Oxford word-list tags are retained as headword/POS evidence only. “Intermediate English”, Oxford topic taxonomy labels and OPAL tags are not treated as CEFR labels. No publisher disagreement was resolved by majority vote.

### Myanmar and example QA prompts

Priority issues for a fluent independent reviewer:
- **resistance:** `ခုခံဆန့်ကျင်မှု` may imply physical defence; the target is opposition to a proposal.
- **shame:** the current gloss may understate guilt; distinguish shame from embarrassment and guilt.
- **somewhat:** `တစ်စိတ်တစ်ပိုင်း` may mean “partly”, not “to some degree”.
- **surely:** `သေချာပေါက်၊ ဧကန်မုချ` may overstate certainty and miss the speaker's expectation of agreement.
- **constant:** `အဆက်မပြတ်ဖြစ်သော` fits the example; `တည်မြဲသော` belongs to the separate unchanged-level sense.
- The other six entries have sense-aligned first-pass Myanmar glosses, but still require fluent independent signoff.

All ten examples are grammatically sound at first-pass review. This is an author-side observation only, not an independent grammar review.

### Review-task source inventory — supersedes earlier totals

The task file was updated only in `source_evidence_urls` and `source_observed_on` for eight additional B2 tasks (0601–0605 and 0608–0610). The existing somewhat/surely task source leads were retained. No reviewer, review dimension, hold or approval field was changed.

- Review-task blob: `bc21f1d56331bc6bd691a91c36e87336333b4e95`
- Task update commit: `02d921916e67776dec038277320e8cb84a5186cf`
- Total dated source-lead tasks: **75**
- Total task-level URL entries: **159**

| Level | Tasks with author-side source leads | Task-level URL entries |
|---|---:|---:|
| A1 | 2 | 2 |
| A2 | 2 | 2 |
| B1 | 15 | 17 |
| B2 | 14 | 39 |
| C1 | 42 | 99 |
| **Total** | **75** | **159** |

These are author-side research leads, not direct publisher verification, independent checks or approvals.

### B2 integrity and CI status

Key commits:
- Research packet JSON (corrected counts): `292ed2a8c346350a81c5d60cdbe84dae8a7425ed`
- Research note: `2f92049e08f3d9d13f9703996476b5c742d8ba35`
- B2 adversarial tests: `7fa170f1b04f29498e8a46638c2d068c663116ce`
- B2 audit Git-blob NUL-separator repair: `efa649f52cf6cdc4106c6eb65ad3f31e54bb20b4`
- B2 workflow job: `26365533772f1431ad0ab970e29ab3ff403a6600`

The workflow now runs B2 provenance tests and the audit in parallel with the existing five level-structure jobs and other research-integrity jobs. **The new B2 job is NOT VERIFIED:** the connected commit-run lookup returned no PR-triggered runs for the workflow push, and the commit combined-status endpoint returned no status records. No B2 run ID, job conclusion or log was available; no CI pass is claimed. The 19 tests are authored but their GitHub Actions execution remains unverified.

The previous verified staging/browser runs listed above remain evidence for their earlier commits only; they do not verify this B2 addition. Physical iPhone Safari and real audio listening are still not evidenced.

WordNet synset mapping remains unperformed; no synset IDs are claimed. Named-entity/canonical-form screening remains pending. All ten B2 entries remain editorially held, all review dimensions remain pending, and independent approvals remain 0.

## Current release decision

**STAGING ONLY — NO MERGE, NO MAIN CHANGE, NO PUBLISH, NO DEPLOY.** Written shortlist counts remain A1 200, A2 200, B1 200, B2 200, C1 200. Independent English, Myanmar, example and exact-sense/CEFR checks remain 0/1,000; independent approvals remain 0/1,000. The complete British George/Emma CEFR audio set and real listening signoff, approved-manifest browser evidence, physical iPhone Safari review, final Pages hosting measurements, formal 54-lesson/IELTS/audio/privacy preservation receipt and confirmed production deployment are still missing.
