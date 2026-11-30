# CEFR-1000 staging report — 2026-11-30

**Release status: STAGING ONLY — DO NOT PUBLISH.** This report covers only the user-approved 1,000-entry CEFR A1–C1 project. The superseded 5,000-word plan is out of scope.

## Repository and frozen inventory

- Repository: `burmeseenglishacademy/burmeseenglishacademy.github.io`
- Working branch: `cefr-5000-bilingual-qa-staging`
- Research-note commit at this report snapshot: `5e45b38ee18ce66631be77f8f88bf99a5bbc1e61`
- Production `main` observed at: `dca0db7aa30118ecc18350db8dc406e6cac91554`
- Provisional shortlist blob: `475e68ae17ab97bd937e73e5ce4794e0dcd76551`
- Independent-review task blob: `77abf35146825f05e3e58cfdd7a73b3c7302c967`
- Release-evidence register blob: `cb126183b6814f510a3eb01148eeb122812998c0`

The complete shortlist and task JSON were parsed on 2026-11-30. Exact per-level inventory:

| CEFR level | Written | Unique headwords | Editorial holds | Pending tasks | Independently checked / approved |
|---|---:|---:|---:|---:|---:|
| A1 | 200 | 200 | 200 | 200 | **0** |
| A2 | 200 | 200 | 200 | 200 | **0** |
| B1 | 200 | 200 | 200 | 200 | **0** |
| B2 | 200 | 200 | 200 | 200 | **0** |
| C1 | 200 | 200 | 200 | 200 | **0** |
| **Total** | **1,000** | **1,000** | **1,000** | **1,000** | **0** |

All English definitions, Myanmar meanings and original examples remain first-pass/unverified. The shortlist still has 1,000 editorial holds and 0 release approvals. Every independent-review task remains pending with no reviewer identity or signed decision. The frozen shortlist and task JSON were not edited in this run.

## New C1 source and bilingual triage

Added [C1 third ten-word exact-sense and CEFR triage](CEFR-1000-EVIDENCE-2026-11-30-C1-THIRD-10-EXACT-SENSE-AND-CEFR-TRIAGE.md), covering existing tasks:

- `CEFR1000-C1-0872` identical
- `CEFR1000-C1-0873` legally
- `CEFR1000-C1-0874` usage
- `CEFR1000-C1-0877` demonstrate
- `CEFR1000-C1-0878` nonetheless
- `CEFR1000-C1-0879` cease
- `CEFR1000-C1-0880` thereby
- `CEFR1000-C1-0881` threshold
- `CEFR1000-C1-0882` verdict
- `CEFR1000-C1-0885` aesthetic

Key exact-sense findings:

- **Convergent C1 publisher signals:** `nonetheless` and `thereby` have Cambridge C1 sense labels and Oxford 5000 C1 word/POS entries.
- **Lower-level placement challenges:** Cambridge labels the selected `identical` sense B2, the selected `demonstrate` prove/evidence sense B2, and `legally` B2; Oxford 5000 lists `identical` and `usage` at B2 word/POS level.
- **Publisher disagreements:** `cease` is Cambridge B2 / Oxford C1; `threshold` is Cambridge C2 / Oxford C1 for the level sense; `verdict` is Cambridge C2 / Oxford C1 for the court/jury decision sense.
- **Granularity caution:** Cambridge's C1 label for the show-how sense of `demonstrate` must not be transferred to the selected prove-with-evidence sense. Oxford's C1 listing for `aesthetic` is word/POS evidence; the inspected Cambridge extract showed no matching CEFR label.
- The note also records Myanmar refinements and example concerns for `identical`, `legally` and `threshold`.

Oxford's official 5000 PDF was opened and checked on 2026-11-30. Cambridge search-indexed extracts were retrieved on that date, but direct Cambridge page opens returned HTTP 403. Those extracts are research leads for a human reviewer to reopen; they are not independent source inspection or approval. The note retains URLs, observation date, exact task IDs and source-blob provenance. No review task, source receipt, reviewer identity, approval or CEFR field was changed.

## Exact-head CI evidence

For commit `5e45b38ee18ce66631be77f8f88bf99a5bbc1e61`:

- [Staging structural QA run 46284405231](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46284405231): **14/14 jobs successful**. All five Python level checks and all five Node cross-level/task-ID checks completed; corrupted-provisional-data rejection, audio/release adversarial tests and release-denial checks also passed.
  - C1 Python job `141413634908` completed successfully and logged `independent_approval_inferred: false`.
  - C1 Node job `141413634889` logged `provisional_written: 200`, `review_tasks: 200`, `independently_verified: 0`, `release: BLOCKED`; its canonical task-ID swap negative test was rejected.
  - Audio/release adversarial job `141413634835` passed synthetic negative tests for wrong-commit deployment evidence, missing live URL, changed 54-lesson hash, wrong-manifest browser evidence, simulator-as-iPhone evidence, Pages limits, author self-review, pending/conflicting CEFR receipts and mismatched George/Emma audio. The log explicitly says no real review or audio evidence was created.
- [Independent evidence gate run 46284405184](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46284405184): controlled-denial job `141413634460` completed successfully. Its assertions/logs confirm 200 written and 0 independently verified at each level, with 0 unverified approval claims. A successful denial check is not approval.

## Audio, browser, device, hosting and production blockers

The current release-evidence register remains `BLOCKED_PENDING_INDEPENDENT_QC_DO_NOT_PUBLISH`:

- Approved release manifest: not present as a verified independent manifest; approved dataset SHA-256 is null.
- Independent English, fluent Myanmar, original-example and exact-sense CEFR review receipts: **0**.
- George/Emma final-approved-manifest audio listening receipts: **0**. No final-shortlist audio has been listened to and signed off. Earlier generated candidate recordings, where present, are unreviewed candidates and do not satisfy final headword/example mapping or human listening.
- Approved-manifest desktop/mobile browser regression evidence: empty.
- Physical iPhone Safari evidence: null; no physical-device listening or QA is claimed.
- Measured GitHub Pages hosting/build-limit evidence: null.
- Final preservation evidence for all 54 lessons, the separate IELTS 1,000-word bank, established George/Emma production audio and privacy: null in the release-evidence register.
- Production deployment confirmation: null. No production deployment is claimed.

The latest completed go-live documentary QC available at this report snapshot is [run 46277068470](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46277068470), on earlier commit `09b94fc9f26095d592eab997c92e383c00453a1a`. It completed 79/79 steps as a report-only QC run; the evidence-note validator accepted 58 author-side notes / 306 canonical task IDs at that earlier snapshot. Its actual launch-readiness output still reported 0/1,000 source-reviewed, 0/1,000 both-voice listened and production not confirmed. It blocked for the missing independent manifest/reviews, real audio listening, matched desktop/mobile regression, physical iPhone Safari, measured Pages limits, final preservation/privacy evidence and release approval. The conditional full-QC step was skipped because no approved release candidate existed. This older go-live run is not represented as a run on the 2026-11-30 research-note commit.

## Decision

All five levels remain 200 written / 200 unique / 200 pending tasks / **0 independently checked or approved**. The new C1 evidence note is author-side research only. Human-independent English, Myanmar, example and exact-sense CEFR signoff, final George/Emma audio and real listening, browser/mobile regression, physical iPhone Safari QA, measured hosting limits, preservation/privacy evidence and confirmed production deployment remain mandatory.

**STAGING ONLY — DO NOT MERGE, PUBLISH OR DEPLOY.** Production `main` remains at `dca0db7aa30118ecc18350db8dc406e6cac91554`; no production files were changed by the research-note commit.


## Post-report exact-head refresh — 2026-11-30

The report file was created at `03ae9d28300cdeb67582866883f12f07f4666fb0`. The go-live workflow was then hardened in commit `7e4ba4ec5f84d50afd450292e5ddaf423e372295`: its push path filter now includes the independent-review task JSON, approved-release manifest, independent release-evidence file and dated staging reports, in addition to the existing provisional shortlist and author evidence notes. Changes to these gate inputs and reports will now trigger documentary go-live QC on the staging branch.

For workflow commit `7e4ba4ec5f84d50afd450292e5ddaf423e372295`:

- [Go-live documentary QC run 46284710129](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46284710129) concluded **success**. The job had 79 steps: 78 succeeded and the conditional “Explicitly enforce ALL evidence if release candidate manually checked” step was **skipped**, because there is no independently approved release candidate. The evidence-note validator accepted **59 author-side notes / 316 canonical task IDs**, with dates, source URLs, provenance SHAs and explicit non-independent scope.
- The actual report-only launch audit logged source-reviewed **0/1,000**, both-voice George/Emma listening **0/1,000**, and actual production confirmed `False`. It explicitly blocked the missing approved manifest, 0/1,000 independent word-review packets, incomplete per-level signoffs, absent real audio listening receipts, absent matched desktop/mobile Chromium and WebKit regression, absent physical iPhone Safari/British-audio evidence, absent measured Pages-limit evidence, absent final 54-lesson/IELTS/audio/privacy preservation evidence and absent formal release approval.
- The production-protection step passed and logged `PASS: protected production assets untouched by staging migration`. This is a preservation guard check, not a substitute for final content-hash and privacy attestations.
- The synthetic adversarial checks passed, including wrong-commit deployment evidence, wrong-manifest browser evidence, simulated-device-as-physical-iPhone evidence, Pages threshold failures, author self-review, stale content-hash receipts, source-level conflicts and mismatched George/Emma audio. No real review, listening or device evidence was created.

A repository-metadata snapshot returned `size=126189` KiB (about 123.2 MiB) for the source repository. This is a partial repository-size observation only; it is **not** a measured published Pages site, Pages artifact, monthly bandwidth or build-rate result. The release register's hosting evidence remains null, and the go-live audit correctly continues to report no actual measured Pages-limit evidence.

At this refresh, production `main` remains `dca0db7aa30118ecc18350db8dc406e6cac91554`. The shortlist/task/evidence-register blobs remain unchanged. The report refresh itself is covered by the new staging-report path trigger; no merge, publication or deployment occurred.

**Decision remains: STAGING ONLY — DO NOT PUBLISH.**


## Exact-head verification of the report refresh — 2026-11-30

The report refresh commit `6b586af8080c8d4fe5e0584fbb964dcb0a603666` was checked before this final report append:

- [Go-live documentary QC run 46284950262](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46284950262), exact head `6b586af8080c8d4fe5e0584fbb964dcb0a603666`: **success**, 78/79 steps successful; the only skipped step was the conditional full-evidence enforcement step, skipped because no approved release candidate exists. Its log again accepted **59 author-side notes / 316 canonical task IDs** and explicitly recorded source-reviewed **0/1,000**, both-voice listening **0/1,000**, production confirmed `False`, and the release blockers listed above. The production-protection step passed.
- [Independent evidence gate run 46284950302](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46284950302), exact same head: controlled-denial job concluded **success**. Its actual log asserts `written={A1:200,A2:200,B1:200,B2:200,C1:200}`, `independently_verified={A1:0,A2:0,B1:0,B2:0,C1:0}` and zero unverified approval claims.
- [Parallel structural QA run 46284663908](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46284663908) on the report-creation commit `03ae9d28300cdeb67582866883f12f07f4666fb0`: **14/14 jobs successful**. The inventory itself was unchanged after the exact-head five-level structural run 46284405231 on the research-note commit.

This final report append is another staging-only documentation change. Because the go-live path filter now includes dated staging reports, this commit should trigger another report-only go-live run and controlled-denial evidence run; their actual conclusions must be checked rather than assumed. No merge, production edit, publication or deployment is authorized by successful CI.


## Final exact-head verification — report append commit 784be315fde1312544e432ed414724952be2dcb2

The report append at commit `784be315fde1312544e432ed414724952be2dcb2` triggered all three expected staging workflows:

- [Parallel five-level structural QA run 46285151022](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46285151022): **14/14 jobs successful**. The C1 Python check logged `errors: []` and `independent_approval_inferred: false`. The C1 Node cross-level check logged 200 provisional entries / 200 review tasks / 0 independently verified / `BLOCKED`, and rejected a canonical task-ID swap. All five level-specific and five cross-level jobs, corrupted-data rejection, audio adversarial tests and release denial completed successfully.
- [Independent evidence gate run 46285150989](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46285150989): controlled-denial job concluded **success**; its assertions require 200 written and 0 independently verified at every level, with zero unverified approval claims.
- [Go-live documentary QC run 46285150962](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46285150962): **success**, 78/79 steps successful; only the conditional full-evidence enforcement step was skipped because there is no independently approved release candidate. The validator again accepted **59 author-side evidence notes / 316 canonical task IDs**. The report-only audit logged source-reviewed **0/1,000**, both-voice listening **0/1,000**, production confirmed `False`, and the missing manifest, human reviews, real audio listening, desktop/mobile regression, physical iPhone Safari, measured Pages limits, preservation/privacy evidence and formal approval blockers. The production-protection step passed.

The current production `main` SHA was rechecked as `dca0db7aa30118ecc18350db8dc406e6cac91554`. No merge, production edit, publication or deployment occurred. This report append itself is staging documentation and is covered by the dated-report trigger; its resulting workflow runs must be checked separately.


## Post-append CI verification — report commit baac882058b5c1ef53d2cc26d0e734939fb866c5

The final report commit `baac882058b5c1ef53d2cc26d0e734939fb866c5` was verified by:

- [Parallel structural QA run 46285340684](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46285340684): **14/14 jobs successful**. The five level-specific structural jobs, five Node cross-level jobs, corrupted-data rejection, audio adversarial tests and release-denial jobs all concluded successfully. C1 Python logged `independent_approval_inferred: false`; C1 Node logged 200 provisional / 200 tasks / 0 independently verified / `BLOCKED` and rejected a canonical task-ID swap.
- [Independent evidence gate run 46285340719](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46285340719): controlled-denial job concluded **success**, with assertions for 200 written and 0 independently verified at all five levels.
- [Go-live documentary QC run 46285340696](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46285340696): **success**, 78/79 steps successful; only the conditional full-evidence enforcement step was skipped because no approved release candidate exists. The validator accepted 59 author-side notes / 316 canonical task IDs. The actual report-only gate continued to show 0/1,000 source-reviewed, 0/1,000 both-voice listening and production confirmed `False`; all missing manifest, independent review, audio, browser/mobile, physical iPhone, hosting, preservation/privacy and formal-approval blockers remain. The protected-production-assets check passed.

The branch remains staging-only. Production `main` remains `dca0db7aa30118ecc18350db8dc406e6cac91554`; shortlist, review-task and release-evidence blobs remain unchanged. This report append will itself trigger the dated-report workflows; no release action is taken.


## C1 fourth ten-word source research and exact-head verification — 2026-11-30

Added the author-side research packet [C1 fourth ten-word exact-sense and CEFR triage](CEFR-1000-EVIDENCE-2026-11-30-C1-FOURTH-10-EXACT-SENSE-AND-CEFR-TRIAGE.md) at commit `83d288a888747dad7147ca3e2892fb40af05c90f`, then indexed its dated provenance summary in `draft/CEFR-1000-RELEASE-EVIDENCE.json` at commit `f1e5395329aa6ecdebf834592161c4eab0e4888e`. The research covers C1 task IDs `CEFR1000-C1-0883`–`CEFR1000-C1-0892` and records exact dictionary sense, POS, Oxford 5000 word/POS position, Cambridge sense-level labels where visible, Myanmar gloss issues, example grammar and source-access limitations.

Key findings (all ten remain held):
- Cambridge C1 exact-sense leads: `abandon` in its STOP sense (not its separate B2 LEAVE sense), `inclusion`, and `isolation` only in its loneliness/social-isolation sense.
- Oxford 5000 C1 word/POS signals: `aesthetic`, `algorithm`, `complexity`, `dignity`, `ideology`, `inclusion`, `isolation`.
- Discrepancies needing independent adjudication: `complexity` (Cambridge C2 / Oxford C1), `dignity` (Cambridge C2 / Oxford C1), `accommodate` (Oxford B2), and `deliberately` (Cambridge B2). `abandon` and `deliberately` were absent from the inspected Oxford 5000 PDF; absence is not a level.
- Bilingual/example issues: narrow `accommodate` to the hall-capacity sense; clarify the algorithm gloss as instructions/rules rather than merely a method; make the noun gloss for `inclusion` more direct; separate loneliness from physical/social separation for `isolation`; refine the collocation in the `complexity` example. No shortlist text or level was edited.
- Oxford 5000 was opened directly on 2026-11-30. Cambridge entries were retrieved as search-indexed publisher extracts; direct page opens returned HTTP 403. The packet preserves URLs and observation date and does not treat those extracts as independent human review.

### Frozen shortlist and task inventory audit

The current shortlist and separate review-task files were re-read and parsed. Counts below are exact for the frozen shortlist blob `475e68ae17ab97bd937e73e5ce4794e0dcd76551` and task blob `77abf35146825f05e3e58cfdd7a73b3c7302c967`.

| Level | Written | Unique headwords | Unique headword/POS | Review tasks | Independently checked | Approved |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 200 | 200 | 200 | 0 | 0 |
| A2 | 200 | 200 | 200 | 200 | 0 | 0 |
| B1 | 200 | 200 | 200 | 200 | 0 | 0 |
| B2 | 200 | 200 | 200 | 200 | 0 | 0 |
| C1 | 200 | 200 | 200 | 200 | 0 | 0 |
| **Total** | **1,000** | **1,000** | **1,000** | **1,000** | **0** | **0** |

There are no cross-level duplicate headwords in the frozen 1,000-entry shortlist. This is a structural inventory result only; it does not establish sense suitability, CEFR correctness or human approval. All 1,000 remain on editorial hold.

### Actual Actions verification

The actual workflow job conclusions and logs were inspected, not inferred from workflow names:

- On research-note commit `83d288a888747dad7147ca3e2892fb40af05c90f`, [parallel structural QA run 46291002146](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46291002146) completed **14/14 jobs successfully**; [independent-evidence controlled-denial run 46291002161](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46291002161) completed **1/1 job successfully** and logged written `{A1:200,A2:200,B1:200,B2:200,C1:200}`, independently verified `{A1:0,A2:0,B1:0,B2:0,C1:0}`, and zero unverified approval claims. [Go-live documentary QC run 46291002183](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46291002183) completed successfully with the conditional full-evidence enforcement step skipped because there is no approved release candidate.
- On evidence-index commit `f1e5395329aa6ecdebf834592161c4eab0e4888e`, [parallel structural QA run 46291022278](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46291022278) completed **14/14 jobs successfully**, and the additional [legacy structural QA run 46291022350](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46291022350) completed **11/11 jobs successfully**. C1 Python logged `errors: []` and `independent_approval_inferred: false`; C1 Node logged 200 provisional / 200 review tasks / 0 independently verified / `BLOCKED` and rejected a canonical task-ID swap.
- [Go-live documentary QC run 46291022249](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46291022249) completed with overall **success** and **78/79 steps successful**; the one skipped step was the conditional full-evidence enforcement step. The provenance validator accepted **60 author-side evidence notes and 324 canonical task IDs**. Its actual report-only gate logged source-reviewed **0/1,000**, both-voice listening **0/1,000**, and production confirmed `False`. It explicitly blocked on the missing independently approved 1,000-entry manifest, 0 independent word-review packets, missing stage signoffs, absent real George/Emma listening receipts, missing matched desktop/mobile Chromium and WebKit regression, missing physical iPhone Safari/British-audio evidence, missing measured Pages limits, missing 54-lesson/IELTS/audio/privacy preservation evidence and missing formal release approval. The protected-production-assets check passed.

The same go-live log tests the **policy thresholds** for the 1 GB published-site/repository recommendation, 10 GB Pages artifact, 600-second deployment, 100 GB monthly bandwidth soft limit and native 10-builds/hour limit (with the custom Actions exception scoped). These are passing safeguard tests, **not actual measurements** of the production site or a completed hosting gate. The release-evidence register still has zero independent-review receipts, zero audio-listening receipts, zero browser-check receipts, and null physical-iPhone, measured-hosting, preservation and deployment confirmations.

The staging branch head at the end of this verification was `f1e5395329aa6ecdebf834592161c4eab0e4888e`. Production `main` remains `dca0db7aa30118ecc18350db8dc406e6cac91554`. No merge, production edit, publication or deployment occurred.

**Decision: STAGING ONLY — DO NOT PUBLISH.** The next report append will trigger the staging workflows again; their actual run conclusions must be checked before recording final exact-head CI status.


## Post-report exact-head refresh — 2026-11-30 (C1 fifth ten-word research)

The working branch was verified as `cefr-5000-bilingual-qa-staging`. Immediately before this update, `compare_commits(main...branch)` showed the branch at `0d8aac1d3df9ce59040d85bcfa63faa452175654` (identical to the branch head), with production `main` still at `dca0db7aa30118ecc18350db8dc406e6cac91554`. The shortlist and independent-review task blobs remain unchanged at `475e68ae17ab97bd937e73e5ce4794e0dcd76551` and `77abf35146825f05e3e58cfdd7a73b3c7302c967`.

Added the author-side note [C1 fifth ten-word exact-sense and CEFR triage](CEFR-1000-EVIDENCE-2026-11-30-C1-FIFTH-10-EXACT-SENSE-AND-CEFR-TRIAGE.md) in commit `70974a318ac68f86f78a3e7228a71804c8429b1e`. It covers `CEFR1000-C1-0893`–`CEFR1000-C1-0902`: premises, probability, adaptation, harassment, evaluate, consecutive, preliminary, inevitable, emphasis and census. The earlier fourth ten-word note is also present at [C1 fourth ten-word triage](CEFR-1000-EVIDENCE-2026-11-30-C1-FOURTH-10-EXACT-SENSE-AND-CEFR-TRIAGE.md), covering `CEFR1000-C1-0883`–`CEFR1000-C1-0892`.

Key fifth-pass results:
- **Convergent C1 publisher signals:** adaptation, harassment and preliminary (Cambridge exact-sense C1 plus Oxford 5000 C1 word/POS).
- **Cambridge C1 exact-sense leads without matching Oxford 5000 entries:** premises and evaluate. Oxford's singular `premise` entry is not transferable to the plural property sense `premises`.
- **Publisher-level challenges:** probability and inevitable (Cambridge C1 vs Oxford B2 word/POS); consecutive (Cambridge C2 vs Oxford C1 word/POS); emphasis (Cambridge B2 for the selected noun sense).
- **Unsubstantiated C1 placement:** census had no displayed Cambridge CEFR label in the retrieved extracts and no Oxford 5000 entry.
- Cambridge direct page opens returned HTTP 403; search-indexed Cambridge extracts were retained as research leads, not direct-page verification. The Oxford 5000 PDF was opened directly and its word/POS positions recorded. No WordNet, frequency-only, historical lexicon or named-entity inference was used.
- The note records Myanmar and example refinements, exact URLs, observation date, task IDs and frozen source-blob provenance. All ten entries remain held; no review or approval flags changed.

**Task/source join caution:** source index alone is not a sufficient key when entries originate from different starter files. This pass matched each task to the shortlist using task ID, level, headword, POS, source path and source index. The canonical review-task inventory remains unchanged.

## Exact-head CI verification before the new research/report commits

The latest completed runs verified against the then-current staging head `0d8aac1d3df9ce59040d85bcfa63faa452175654` (not the later research/report commits) were inspected through their actual job conclusions, steps and decoded logs:

- [Structural QA run 46291344767](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46291344767): **14/14 jobs successful**. All five Python structural jobs and all five Node level-specific structural jobs concluded success. Each Node log reported 200 provisional entries, 200 matching review tasks, 0 independently verified and `release: BLOCKED`; all five canonical task-ID swap negative regressions were rejected. The Python logs included `independent_approval_inferred: false`.
- [Independent evidence gate run 46291344803](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46291344803): controlled-denial job successful. The log asserted `BLOCKED`, 0 independently verified at every level and 0 unverified claimed approvals.
- [Go-live documentary QC run 46291344857](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46291344857): job conclusion success; **78 of 79 steps succeeded and the conditional full-evidence enforcement step was skipped** because no independently approved release candidate exists. The decoded log reported source-reviewed 0/1,000, both-voice George/Emma listening 0/1,000 and production confirmed false. It explicitly blocked the missing approved manifest, independent review packets and per-level signoffs, real listening receipts, physical iPhone Safari/British-audio evidence, measured Pages limits and formal release approval. The protected-production-assets check passed. These are report-only/no-deploy checks, not launch approval.

The complete provisional inventory remains:

| CEFR level | Written | Unique headwords | Pending tasks | Independently checked / approved |
|---|---:|---:|---:|---:|
| A1 | 200 | 200 | 200 | **0** |
| A2 | 200 | 200 | 200 | **0** |
| B1 | 200 | 200 | 200 | **0** |
| B2 | 200 | 200 | 200 | **0** |
| C1 | 200 | 200 | 200 | **0** |
| **Total** | **1,000** | **1,000** | **1,000** | **0** |

All 1,000 entries remain on editorial hold. The fifth research pass is author-side evidence collection only and does not change independent-check counts.

The structural and go-live runs above predate the new C1 fifth-note and report commits; no post-update workflow conclusion is claimed here. Their push-triggered exact-head reruns must be checked separately. No merge, publication, production edit or deployment occurred. Production `main` remains `dca0db7aa30118ecc18350db8dc406e6cac91554`.

**Decision remains: STAGING ONLY — DO NOT PUBLISH.**


## Structural workflow trigger coverage improvement — 2026-11-30

Updated `.github/workflows/cefr-1000-five-level-structural-qa.yml` in commit `4ad0118402543316d7abb4fb69032c0dc8298d18`. The push path filter now also includes `draft/CEFR-1000-EVIDENCE-*.md` and `draft/CEFR-1000-STAGING-REPORT-*.md`, while retaining the exact staging-branch restriction and the five-level parallel matrix. This closes a coverage gap: author-side research notes and dated staging-report updates now trigger the same five-level structural checks and adversarial task-ID regressions, rather than relying only on the earlier shortlist/task/script changes. The workflow remains structural-only and does not grant approval or deployment authority.

The latest verified structural run before this trigger change remains [46291344767](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46291344767), with 14/14 job conclusions successful and 200 written / 200 tasks / 0 independently verified for every level. The latest verified documentary gate remains [46291344857](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46291344857), which reported blockers and skipped the conditional full-evidence enforcement step. These runs predate the new C1 fifth-note, report refresh and workflow-trigger commit. No post-change push-run conclusion or log is asserted here; the new report commit below will match both workflow path filters, and its exact-head runs still require inspection.

## Current branch state before final report commit

- C1 fifth research note commit: `70974a318ac68f86f78a3e7228a71804c8429b1e`.
- Research/report refresh commit: `367c923972897aa75078b5c978024895e187a539`.
- Structural workflow trigger-coverage commit: `4ad0118402543316d7abb4fb69032c0dc8298d18`.
- Production `main` remains `dca0db7aa30118ecc18350db8dc406e6cac91554`; no merge, production edit, publication or deployment occurred.

All 1,000 provisional entries remain on editorial hold: A1/A2/B1/B2/C1 each 200 written, 200 unique, 200 pending tasks, 0 independently checked and 0 approved. The new research is author-side only. Audio listening, matched browser/mobile regression, physical iPhone Safari, measured Pages hosting, final preservation/privacy evidence and confirmed production deployment remain unverified blockers.

**Decision: STAGING ONLY — DO NOT PUBLISH.**


## C1 sixth ten-word source triage and exact-head workflow evidence — 2026-11-30

Added [C1 sixth ten-word exact-sense and CEFR triage](CEFR-1000-EVIDENCE-2026-11-30-C1-SIXTH-10-EXACT-SENSE-AND-CEFR-TRIAGE.md), commit `df3b16d393545956b55205af83f5cf3a51c7a4d0`, covering `CEFR1000-C1-0961`–`CEFR1000-C1-0970`: scrutinize, stringent, tenacious, ubiquitous, vindicate, vilify, whimsical, acquiescence, ameliorate and antagonistic. The release-evidence register's author-side notes index was updated in commit `9470f4ea64ff848637197ff800b53ab8c4e63b01`; no receipt arrays, approval fields or evidence attestations were populated.

Key findings:
- Cambridge indexed English-entry extracts support the selected senses for all ten; direct Cambridge opens returned HTTP 403, so these remain source leads for an independent reviewer, not direct-page verification.
- The inspected official Oxford 5000 PDF has no matching word/POS entry for any of the ten. Absence from a curated B2–C1 list is not a CEFR downgrade, but it cannot support a C1 claim.
- A Cambridge C1 marker appeared for `acquiescence` in translated-dictionary search extracts; the English definition extract did not itself display a CEFR code. Treat it as a C1 lead only, pending exact-sense human reconciliation.
- Cambridge “Intermediate English” subentries for `ubiquitous`, `vilify` and `whimsical` are down-level challenges but are not CEFR codes and must not be mechanically mapped to B1/B2.
- Cambridge explicitly says UK usually `scrutinise` for `scrutinize`; British headword spelling must be resolved before British voice production.
- The note records bilingual and example suggestions, including the reluctance nuance in `acquiescence`, the positive/negative range of `whimsical`, and a more natural object phrase for `ameliorate`. These are author suggestions only.

The latest actual workflow runs inspected before the sixth-note and register commits were all on exact staging head `e1cd364547b718426a8344ad182a8d222944296f`:
- [Five-level structural QA run 46296072328](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46296072328): **7/7 jobs successful**. The five parallel Python level jobs each logged 200 provisional entries, 200 review tasks, 0 independently verified and `BLOCKED`; the intake/adversarial and release-denial jobs also passed.
- [Staging structural QA run 46296072353](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46296072353): **14/14 jobs successful**. Five Node cross-level checks logged 200/200/0 and rejected canonical task-ID swaps; five level-specific structural checks, corrupted-data rejection, audio adversarial checks and release denial passed.
- [Independent evidence gate run 46296072428](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46296072428): controlled-denial job successful. Its log asserted 200 written and 0 independently verified for each level, with zero unverified claimed approvals.
- [Go-live documentary QC run 46296072268](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46296072268): job conclusion **success**, 78/79 steps successful and the conditional full-evidence enforcement step **skipped** because there is no independently approved release candidate. Its actual log reported source-reviewed 0/1,000, George/Emma both-voice listening 0/1,000 and actual production confirmed `False`. It blocked the missing approved manifest, independent review packets and per-level signoffs, real listening receipts, matched desktop/mobile regression, physical iPhone Safari, measured Pages limits, final 54-lesson/IELTS/audio/privacy preservation evidence and formal approval. The protected-production-assets step passed. Synthetic negative tests rejected wrong-commit deployment evidence, changed lesson hashes, mismatched privacy/browser/mobile receipts, simulator-as-iPhone evidence, Pages-limit breaches, author self-review, changed-example receipts, pending/conflicting CEFR receipts and mismatched George/Emma audio. These are safeguards, not real QA or release evidence.

The sixth-note and register commits, followed by this report update, match the staging workflow path filters. Their new exact-head run conclusions must be inspected separately; the preceding runs above are not represented as runs on those later commits.

The frozen shortlist/task inventory remains unchanged: A1/A2/B1/B2/C1 each 200 written, 200 unique, 200 pending tasks, 0 independently checked and 0 approved. All 1,000 remain on editorial hold. Final George/Emma listening, browser/mobile regression, physical iPhone Safari, measured hosting, final production-asset/privacy evidence and confirmed deployment remain unverified.

**Decision: STAGING ONLY — DO NOT PUBLISH.**


## Exact-head verification after sixth C1 research — 2026-11-30

This section records actual completed GitHub Actions runs on staging head `4ed26271f13828bff676135988224b111e208e12` (after the sixth C1 note, evidence-register index and report update):

- [Five-level structural QA run 46302517071](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46302517071): **7/7 jobs successful**. The five parallel Python A1/A2/B1/B2/C1 logs each report `provisional_written: 200`, `review_tasks: 200`, `independently_verified: 0`, `release: BLOCKED`, and `STRUCTURAL_ONLY_NOT_APPROVAL`. Intake/adversarial refusal and release-denial jobs also succeeded.
- [Staging structural QA run 46302517066](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46302517066): **14/14 jobs successful**. All five Node cross-level jobs and five Python level-integrity jobs succeeded; the C1 Node log reports 200/200/0 and confirms a canonical task-ID swap was rejected. Corrupted provisional data, audio adversarial and unverified-release denial jobs passed.
- [Independent evidence gate run 46302517079](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46302517079): controlled-denial job **success**. The actual log asserted 200 written and 0 independently verified for each of A1/A2/B1/B2/C1, zero unverified approval claims, and `BLOCKED`.
- [Go-live documentary QC run 46302517072](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46302517072): job conclusion **success**, **78/79 steps succeeded**, and the conditional “Explicitly enforce ALL evidence if release candidate manually checked” step was **skipped** because no independently approved release candidate exists. The evidence-note validator accepted **62 author-side notes / 341 canonical task IDs**, including the new sixth C1 note, with dates, source URLs, provenance SHAs and explicit non-independent scope. The report-only launch audit logged source-reviewed **0/1,000**, George/Emma both-voice listening **0/1,000**, and actual production confirmed `False`. It explicitly blocked the missing approved 1,000-entry manifest, 0/1,000 independent review packets, incomplete per-level signoffs, absent real George/Emma listening receipts, absent matched desktop/mobile regression, absent physical iPhone Safari/British-audio evidence, absent measured Pages-limit evidence, absent final 54-lesson/IELTS/production-audio/privacy preservation evidence and absent formal release approval. The protected-production-assets step passed. Synthetic adversarial checks passed, including author self-review, changed-example receipts, CEFR/source conflicts, wrong-commit deployment evidence, changed 54-lesson hash, mismatched privacy/browser/mobile evidence, simulator-as-physical-iPhone evidence, Pages thresholds and mismatched George/Emma audio. These are fail-closed test results, not real human/device/audio/hosting evidence.

The frozen shortlist and task JSON were re-read after these runs. Exact inventory and flags:

| CEFR level | Written | Unique | Editorial hold | Pending tasks | English / Myanmar / example / level / pronunciation reviewed | Release-approved |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 200 | 200 | 200 | 0 / 0 / 0 / 0 / 0 | 0 |
| A2 | 200 | 200 | 200 | 200 | 0 / 0 / 0 / 0 / 0 | 0 |
| B1 | 200 | 200 | 200 | 200 | 0 / 0 / 0 / 0 / 0 | 0 |
| B2 | 200 | 200 | 200 | 200 | 0 / 0 / 0 / 0 / 0 | 0 |
| C1 | 200 | 200 | 200 | 200 | 0 / 0 / 0 / 0 / 0 | 0 |
| **Total** | **1,000** | **1,000** | **1,000** | **1,000** | **0 / 0 / 0 / 0 / 0** | **0** |

All 1,000 review tasks remain pending, with no reviewer assignment, signed timestamp or task approval. The release-evidence register remains `BLOCKED_PENDING_INDEPENDENT_QC_DO_NOT_PUBLISH`; its 32 author-side notes are not approval receipts. Independent word-review receipts: 0; audio listening receipts: 0; browser checks: 0; physical iPhone Safari: null; measured hosting: null; preservation attestation: null; production deployment confirmation: null.

The branch at this exact-head check was `4ed26271f13828bff676135988224b111e208e12`; production `main` remains `dca0db7aa30118ecc18350db8dc406e6cac91554` (staging 2,806 commits ahead). No merge, production edit, publication or deployment occurred.

This report append itself matches the staging-report path filters and will trigger another staging-only verification set. Its actual run conclusions must be checked separately; the four runs above are not represented as runs on the next report commit.

**Decision remains: STAGING ONLY — DO NOT PUBLISH.**


## Final exact-head CI check after the report append — 2026-11-30

The preceding report commit `64aff207a9a50d17aa3dbd057f5d1061bbaf920e` was checked against its actual Actions runs and decoded job logs:

- [Five-level structural QA run 46302787965](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46302787965): **7/7 jobs successful**. A1/A2/B1/B2/C1 each logged 200 provisional entries, 200 review tasks, 0 independently verified and `release: BLOCKED`.
- [Staging structural QA run 46302787883](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46302787883): **14/14 jobs successful**. Five level-specific integrity checks and five cross-level checks passed; C1 reported 200/200/0 and rejected a canonical task-ID swap. Corrupted-data, audio adversarial and release-denial jobs passed.
- [Independent evidence gate run 46302787855](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46302787855): controlled-denial job successful; actual log confirms 1,000 provisional entries and 0 independently approved.
- [Go-live documentary QC run 46302787905](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46302787905): **78/79 steps successful**; the conditional full-evidence enforcement step was skipped because no independently approved release candidate exists. The validator accepted 62 author-side notes / 341 canonical task IDs. Actual launch log again reported source-reviewed 0/1,000, both-voice George/Emma listening 0/1,000 and production confirmed false. Missing independent manifest/reviews, real audio listening, matched desktop/mobile regression, physical iPhone Safari, measured Pages limits, final production-preservation/privacy evidence and formal release approval remain blockers. The protected-production-assets check passed.

The four runs above were triggered by and verified against `64aff207a9a50d17aa3dbd057f5d1061bbaf920e`, not against the next report append. Inventory, pending-review state and release-evidence register remain exactly as recorded in the preceding section. This final report append also matches the staging report path filters; the next exact-head run set must be inspected separately.

**Decision remains: STAGING ONLY — DO NOT PUBLISH.**


## Seventh C1 ten-word source triage and CI traceability update — 2026-11-30

Author-side research note added: draft/CEFR-1000-EVIDENCE-2026-11-30-C1-SEVENTH-10-EXACT-SENSE-AND-CEFR-TRIAGE.md (commit 975d096c5c81c2838cbf098e587cf4cc4af9fe31; note blob 903f6c8d70661756211c5f65e47be3c0502e4636). It covers CEFR1000-C1-0971, 0972, 0974-0976 and 0978-0982 with original source-batch indices, source URLs, 2026-11-30 observation date, exact POS/sense findings, fluent-Myanmar proposals and original example-grammar proposals. The release-evidence register now indexes this note (update commit 89a9abe0829e4a8112b808195df02238353b8f28; notes array 33). The shortlist and independent-review-task files were not modified.

Key publisher findings from the seventh batch:
- Exact Cambridge C1 headword/POS evidence surfaced for arbitrariness (noun), coalesce (verb) and culpability (noun).
- Cambridge B1 exact-headword evidence surfaced for circumvent (verb) and elucidate (verb); these materially challenge C1 placement.
- Oxford topic C2 evidence challenges assiduous and conjecture; circumvent has a Cambridge B1 versus Oxford topic C2 conflict.
- Dissonance is especially nuanced: the live Oxford entry shows OPAL written words C1 and the selected formal “lack of agreement” sense at C2 in Opinion and argument. A stale indexed A2 snippet was not reproduced on the live page. Human reconciliation is required.
- C1 tags for assiduously, disparagement and disproportionately belong to different POS/headwords and were not transferred to the selected entries.
- No named-entity issue surfaced; no WordNet synset was used as CEFR proof. Suggested Myanmar and examples remain author proposals only.

### Workflow safeguard improvement

The pre-update five-level run logs showed Node 20 deprecation warnings from actions/checkout@v4 and actions/setup-node@v4. The staging-only workflows were updated:
- .github/workflows/cefr-1000-five-level-structural-qa.yml: checkout/setup-node/setup-python upgraded to v7; npm/package-manager caching disabled for the read-only Node test; each checkout now logs the exact git SHA and asserts the event is the staging branch. Commit 6384bedbeab72464953b3caa17a6d916c320d201.
- .github/workflows/cefr-1000-structural-qa.yml: all six checkout jobs now log the exact SHA and fail if the event ref is not cefr-5000-bilingual-qa-staging. Commit 5fb619a1c9b54e431fa3f2899e20022017a7d674.
- .github/workflows/cefr-1000-go-live-qc-gate.yml: documentary gate logs the exact SHA and asserts the staging branch before running any checks. Commit 640519a22cc76ab67177c456f2ba1b232610e81f.

### Actual pre-update Actions evidence checked

These runs were inspected through job conclusions and decoded logs. They are the pre-workflow-update baseline, not proof that the new trace steps have already passed:
- [Five-level structural QA run 46303053759](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46303053759): 7/7 jobs successful. A1/A2/B1/B2/C1 each logged 200 provisional entries, 200 review tasks, 0 independently verified, release BLOCKED, scope STRUCTURAL_ONLY_NOT_APPROVAL.
- [Staging structural QA run 46303053745](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46303053745): 14/14 jobs successful. Five Python level-integrity jobs, five Node cross-level jobs, mutation tests, audio adversarial checks and release denial all succeeded. C1 logged 200/200/0 and rejected a canonical task-ID swap.
- [Independent evidence gate run 46303053733](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46303053733): controlled-denial job successful.
- [Go-live documentary QC run 46303053849](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46303053849): job conclusion success; 78/79 steps succeeded and one conditional full-evidence enforcement step was skipped because no independently approved release candidate exists. Actual log: source-reviewed 0/1,000; George/Emma both-voice listening 0/1,000; production confirmed false. Synthetic Pages thresholds and adversarial forgeries were checked, and the protected-production-assets check passed. These are test-logic results, not real hosting, listening, device or preservation evidence.

### Frozen inventory recheck

| Level | Written | Unique | Editorial hold | Pending tasks | Independently checked | Approved |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 200 | 200 | 200 | 0 | 0 |
| A2 | 200 | 200 | 200 | 200 | 0 | 0 |
| B1 | 200 | 200 | 200 | 200 | 0 | 0 |
| B2 | 200 | 200 | 200 | 200 | 0 | 0 |
| C1 | 200 | 200 | 200 | 200 | 0 | 0 |
| **Total** | **1,000** | **1,000** | **1,000** | **1,000** | **0** | **0** |

The release-evidence status remains BLOCKED_PENDING_INDEPENDENT_QC_DO_NOT_PUBLISH. Independent word-review receipts remain 0; real George/Emma listening receipts 0; browser/mobile checks 0; physical iPhone Safari evidence null; measured Pages hosting evidence null; final 54-lesson/IELTS/production-audio/privacy preservation attestation null; production deployment confirmation null.

Before this update, staging head was 1456fd529a89edc8847aa70431a1127eedcb6394 and production main was dca0db7aa30118ecc18350db8dc406e6cac91554. The branch was 2,808 commits ahead of main. This run changed only the staging branch. The new workflow changes trigger fresh Actions runs; those post-update exact-head runs must be inspected separately and must not be inferred from the pre-update runs above.

**Decision remains: STAGING ONLY — DO NOT PUBLISH.**


## Final staging-file and safeguard verification — 2026-11-30

A fresh read of the frozen shortlist and task inventory confirms the original files are unchanged:
- Shortlist blob: 475e68ae17ab97bd937e73e5ce4794e0dcd76551
- Independent-review task blob: 77abf35146825f05e3e58cfdd7a73b3c7302c967
- Release-evidence register blob: 39aa6b1746c1953ded6bb2b16433dd141cf2285e; 33 author-side notes; status BLOCKED_PENDING_INDEPENDENT_QC_DO_NOT_PUBLISH.
- Independent word-review receipts: 0; real audio-listening receipts: 0; browser checks: 0; physical iPhone Safari, measured hosting, production-preservation and deployment attestations: null.

The final inventory read remains exactly 200 unique written entries, 200 held entries and 200 pending tasks per level A1/A2/B1/B2/C1; all English, Myanmar, example, CEFR and pronunciation review flags remain false; release approvals remain 0/1,000.

Workflow source checks after the edits:
- Five-level structural workflow: 3/3 checkout steps have exact-commit logging and staging-ref assertions; checkout/setup-node/setup-python all use v7; no checkout/setup-node/setup-python v4/v5 references remain.
- Parallel structural workflow: 6/6 checkout steps have exact-commit logging and staging-ref assertions; no legacy v4/v5 references remain.
- Go-live documentary workflow: 1/1 checkout has exact-commit logging and staging-ref assertion; no legacy v4/v5 references remain.

These are static source checks only. The actual 46303053759, 46303053745, 46303053733 and 46303053849 Actions runs recorded above are pre-workflow-edit baseline runs. Post-edit exact-head run IDs, job conclusions and logs have not yet been verified, so the new commit-trace steps are not claimed to have passed.

Immediately before this report-only append, the staging branch compared 2,814 commits ahead of main, with main still at dca0db7aa30118ecc18350db8dc406e6cac91554. No main or production files were changed.

**Decision remains: STAGING ONLY — DO NOT PUBLISH.**


## Cross-level deduplication verification — 2026-11-30

The frozen provisional shortlist blob 475e68ae17ab97bd937e73e5ce4794e0dcd76551 was re-read without modification. It contains 1,000 entries; each level has exactly 200 entries and 200 unique headwords. Across all five levels there are **0 duplicate headwords** and **0 duplicate normalized headword + part-of-speech + English-definition sense keys**. This is a structural deduplication result only; it does not establish CEFR suitability, exact-sense approval, English/Myanmar quality approval or independent review.

Immediately before this report append, the verified branch head was 5300b2f23416f9332d672a90d9fcbce895571e72 and staging was 2,815 commits ahead of unchanged production main dca0db7aa30118ecc18350db8dc406e6cac91554. This report-only append changes no shortlist, task, production or release-evidence fields.

**Decision remains: STAGING ONLY — DO NOT PUBLISH.**


## C1 eighth ten-word source triage — 2026-11-30

Added author-side note [C1 eighth ten-word exact-sense and CEFR triage](CEFR-1000-EVIDENCE-2026-11-30-C1-EIGHTH-10-EXACT-SENSE-AND-CEFR-TRIAGE.md), file commit `79d9b930023e861e542d9cc5b89b68ddbec22ca8`, covering `CEFR1000-C1-0983`–`CEFR1000-C1-0992`: entrench, equanimity, equivocate, extrapolate, fortitude, inadvertent, irrevocable, misconstrue, obfuscate and perpetuate. The source-batch provenance is `draft/A2-C1-SOURCE-RECOVERY-EDITORIAL-BATCH58.json`, blob `da7df62123acfac89a0acedad4652ec499c7ed3d`, source indices 36–46 excluding 42. The frozen shortlist/task blobs remain `475e68ae17ab97bd937e73e5ce4794e0dcd76551` and `77abf35146825f05e3e58cfdd7a73b3c7302c967`. The author-side note index was updated separately in `draft/CEFR-1000-RELEASE-EVIDENCE.json`, commit `e3352953e66b702bf08aee759bcd7aec14233c36`; notes array 34, with no receipt arrays populated.

### Main exact-sense / CEFR findings

- Cambridge translated-entry views show C1 markers for **entrench**, **extrapolate** and **misconstrue**. Their English dictionary extracts support the selected modern verb senses. These remain publisher-indexed leads because direct Cambridge English-entry opens returned HTTP 403.
- Cambridge translated-entry views show B1 markers for **equanimity**, **fortitude**, **inadvertent**, **irrevocable**, **obfuscate** and **perpetuate**. These are material lower-level challenges to their provisional C1 placement and require independent adjudication, not automatic retiering.
- **Equivocate**: the retrieved C1 marker belonged to the related noun **equivocation**, not the shortlisted verb. It was deliberately not transferred across POS; no reliable Cambridge CEFR marker for the verb was established in this pass.
- The official Oxford 5000 PDF was opened directly and exact-text searches returned no match for all ten. Absence from the curated B2–C1 core list is not a CEFR level or proof of lower level.
- Oxford topic C2 labels for **extrapolate** (Opinion and argument) and **fortitude** (Personal qualities) are topic tags, not headword CEFR labels. A nearby Transport topic C2 tag shown alongside **inadvertent** belonged to the adjacent headword **bollard**, not inadvertent.
- **Irrevocable** needs special reconciliation: a search-indexed Oxford 3000 result showed A2, while the directly opened OALD page showed an OPAL spoken-words B2 tag. These are different list labels and the direct page did not corroborate the Oxford 3000 A2 snippet. The note records both without selecting a final level.
- The note distinguishes modern senses from etymology: **entrench**'s older trench sense and **equivocate**'s older “use a word in more than one sense” sense are not the selected modern meanings. No WordNet synset or named-entity inference was used.

### English / Myanmar / example handoff

The note records author-side proposals only. Main points:
- refine **equanimity** to calmness in difficult/upsetting situations without making “self-control” mandatory;
- retain the deliberate truth-avoidance nuance for **equivocate**;
- remove “patience” as a required part of **fortitude**;
- clarify **irrevocable** as “cannot be changed or reversed”; the existing “after the final deadline” example is ambiguous, with “Once signed, the agreement becomes irrevocable” proposed;
- preserve the usual-deliberate nuance for **obfuscate** and propose an example that makes intentionality explicit;
- preserve uncountable noun use for **equanimity** and **fortitude**, and the transitive/intransitive patterns for the verbs.
No shortlist text, source field, review task, reviewed flag or approval was changed.

### Frozen inventory and release-gate state

The shortlist and task JSON were re-read. Exact per-level inventory remains:

| Level | Written | Unique | Editorial hold | Pending tasks | Independently checked / approved |
|---|---:|---:|---:|---:|---:|
| A1 | 200 | 200 | 200 | 200 | 0 |
| A2 | 200 | 200 | 200 | 200 | 0 |
| B1 | 200 | 200 | 200 | 200 | 0 |
| B2 | 200 | 200 | 200 | 200 | 0 |
| C1 | 200 | 200 | 200 | 200 | 0 |
| **Total** | **1,000** | **1,000** | **1,000** | **1,000** | **0** |

All English, Myanmar, example, CEFR and pronunciation review flags remain false. The author-side note count is 34; independent word-review receipts 0, audio-listening receipts 0, browser checks 0; physical iPhone Safari, measured hosting, protected-production attestation and production deployment confirmation remain null.

A fresh source check of `scripts/cefr-1000-release-readiness-gate.cjs` confirms the gate requires both `draft/CEFR-1000-APPROVED-RELEASE-MANIFEST.json` and `draft/CEFR-1000-INDEPENDENT-RELEASE-EVIDENCE.json`, and explicitly records a blocker if either is missing. Both files are currently absent on the staging branch. They were not created as placeholders. The legacy `CEFR-1000-RELEASE-EVIDENCE.json` file is only an author-note index; it is not the canonical approved manifest or independent release-evidence file. The gate also requires 1,000 exact manifest entries, per-entry source-backed CEFR evidence and four separate content-hash-bound independent signoffs.

The new research note matches both staging workflow path filters. The note and report changes will trigger the five-level structural workflow and report-only go-live QC. Their post-update run IDs, actual job conclusions and decoded logs must be inspected before claiming exact-head CI success; no result is inferred from a previous commit.

**Decision remains: STAGING ONLY — DO NOT PUBLISH.** Production `main` is not modified; no merge, publication or deployment occurred.


## C1 final-eight source triage and exact staging inventory — 2026-11-30

Added the author-side research packet [C1 final-eight exact-sense and CEFR triage](CEFR-1000-EVIDENCE-2026-11-30-C1-NINTH-8-EXACT-SENSE-AND-CEFR-TRIAGE.md), commit `b4dea5dafb757747c88bfed5c6bee69cb68d76fb`, covering the final eight canonical C1 tasks `CEFR1000-C1-0993`–`CEFR1000-C1-1000`: relinquish, superfluous, salience, abstruse, acrimonious, adulation, affable and alacrity. The note index was updated separately in `draft/CEFR-1000-RELEASE-EVIDENCE.json`, commit `7d1a79f3cb029f3190ac27098dfb6ed0872c0a46`; the author-side notes array now contains 35 entries, with all independent receipt arrays still empty.

### Main exact-sense / CEFR findings

- Cambridge English entries support the selected modern senses and POS for all eight.
- Cambridge translated-entry results surface C1 leads for **abstruse** and **salience**, but the English-entry pages themselves do not display an explicit CEFR label in the retrieved extracts. These remain indexed publisher leads requiring human reopening.
- **superfluous** has a material Cambridge discrepancy: the English adjective page labels the selected sense **C2**, while a translated-entry result surfaces **C1**. It remains unresolved; no automatic retiering was made.
- Oxford OALD explicitly labels **alacrity** as Oxford 3000 **A2**, a strong challenge to the provisional C1 placement. The source batch already marks this entry for reversible quarantine; its shortlist editorial hold remains true.
- Oxford OALD topic tags **Feelings C2** for acrimonious and **Personal qualities C2** for affable are topic classifications, not headword CEFR labels.
- Cambridge C1 markers for **affably** (adverb) and **affability** (noun), and Oxford 5000 C1 for **adulatory** (adjective), do not transfer to the shortlisted headwords/POS **affable** (adjective) or **adulation** (noun).
- Cambridge's “Intermediate English” subentry for adulation is not an explicit CEFR code.
- The official Oxford 5000 PDF was opened and searched for all eight exact headwords; none matched. Absence is not a CEFR level.
- **relinquish**, **acrimonious**, **adulation** and **affable** have no exact headword/POS CEFR support established by the inspected word-list evidence. Formal register, related forms, topic tags and etymology were not treated as level evidence.
- The note records Myanmar gloss and original-example grammar refinements for all eight, including removal of the over-specific “unusually complex ideas” condition from abstruse and the excessive “cheerful” requirement from alacrity. No shortlist wording or level was changed.

Oxford sources were opened directly; Cambridge English entries and translated-entry results were retrieved from publisher-owned pages/search results. Source URLs, observation date 2026-11-30, task IDs, POS/senses, original batch blob SHAs and frozen shortlist/task blob SHAs are retained in the note. This is author-side research, not independent review.

### Fresh frozen-inventory audit

The original shortlist and separate task JSON were fetched again and parsed. Their blobs are unchanged: shortlist `475e68ae17ab97bd937e73e5ce4794e0dcd76551`; review tasks `77abf35146825f05e3e58cfdd7a73b3c7302c967`.

| Level | Written | Unique | Editorial hold | Pending tasks | Reviewed flags (all five dimensions) | Independently approved |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 200 | 200 | 200 | 0 | 0 |
| A2 | 200 | 200 | 200 | 200 | 0 | 0 |
| B1 | 200 | 200 | 200 | 200 | 0 | 0 |
| B2 | 200 | 200 | 200 | 200 | 0 | 0 |
| C1 | 200 | 200 | 200 | 200 | 0 | 0 |
| **Total** | **1,000** | **1,000** | **1,000** | **1,000** | **0** | **0** |

Cross-level duplicate headwords: **0**. Duplicate normalized headword/POS/English-definition sense keys: **0** in the frozen shortlist. These are structural counts only, not evidence of semantic or CEFR correctness.

The release-evidence register remains `BLOCKED_PENDING_INDEPENDENT_QC_DO_NOT_PUBLISH`: author-side notes 35; independent word-review receipts 0; real George/Emma listening receipts 0; browser checks 0; physical iPhone Safari evidence null; measured Pages hosting evidence null; protected-asset/privacy attestations null; production deployment confirmation null.

### Workflow trigger and exact-head CI limitation

The new note and evidence-register update are included in the go-live documentary workflow's path filters. The five-level structural and independent-evidence workflows are triggered by their configured shortlist/task/report paths; the dated staging report is included in those filters, so this report append requests a fresh run of all three.

After commit `7d1a79f3cb029f3190ac27098dfb6ed0872c0a46`, the GitHub combined-status endpoint returned an empty status list and the connector's commit-workflow-runs endpoint (which exposes PR-triggered runs only) returned no runs. No exact-head Actions run ID, job conclusion or decoded log was therefore available to verify at that point. This is **not** reported as a pass or as a failure. The actual run results after this report append must be inspected if GitHub exposes them; no result is inferred from older baseline runs.

Before this report append, staging was 2,821 commits ahead of production main `dca0db7aa30118ecc18350db8dc406e6cac91554`. This run changes only the staging branch and author-side research/evidence documentation. The provisional shortlist, independent-review tasks and production files remain untouched.

**Decision remains: STAGING ONLY — DO NOT PUBLISH.**


## Additional actual GitHub Actions baseline log audit — 2026-11-30

Fetched the job lists, step summaries and decoded logs for the previously cited branch runs rather than relying only on their green badges:

- [Run 46303053759](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46303053759): **7/7 jobs successful**. All five level jobs (A1, A2, B1, B2, C1) logged 200 provisional entries, 200 review tasks, 0 independently verified and `release: BLOCKED`. The job logs show the staging branch was checked out. This older run used `actions/checkout@v4` and `actions/setup-node@v4`; it is not evidence that the current v7 workflow revision ran.
- [Run 46303053745](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46303053745): **14/14 jobs successful**. The C1 Node cross-level job logged 200 provisional / 200 tasks / 0 independently verified and rejected a canonical task-ID swap. The C1 structural job succeeded. The audio/release adversarial job rejected wrong-commit deployment evidence, missing live URL, changed 54-lesson hash, wrong-manifest browser evidence, simulator-as-physical-iPhone evidence, Pages-limit violations, author self-review, pending/conflicting CEFR receipts and mismatched George/Emma audio. These were synthetic negative tests; the log explicitly states no real review or audio evidence was created.
- [Run 46303053733](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46303053733): controlled-denial job concluded **success**. Its artifact metadata identifies branch `cefr-5000-bilingual-qa-staging` and head SHA `1456fd529a89edc8847aa70431a1127eedcb6394`.
- [Run 46303053849](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46303053849): documentary go-live job concluded **success**, with **78/79 steps successful** and only the conditional full-evidence enforcement step skipped because no approved release candidate exists. Artifact metadata identifies the same branch and head SHA `1456fd529a89edc8847aa70431a1127eedcb6394`. The decoded log reports source-reviewed **0/1,000**, both-voice listening **0/1,000**, actual production confirmed `False`; the production-protection step logged `PASS: protected production assets untouched by staging migration`. That guard pass is not a substitute for final preservation hashes or privacy attestations.

The above runs are historical baseline evidence on SHA `1456fd529a89edc8847aa70431a1127eedcb6394`, before this run's research, evidence-index and report commits. They are not represented as exact-head checks for the current report commit. No failures were present in the inspected jobs, so no rerun was needed.

Static inspection of the current workflow sources confirms the five-level workflow still defines a non-fail-fast A1/A2/B1/B2/C1 matrix and now uses `actions/checkout@v7`, `actions/setup-node@v7` and `actions/setup-python@v7`; the independent evidence gate uses checkout/setup-node v7. This is workflow-source verification, not a claim that these current revisions have completed on the latest commit.

After the report commit immediately preceding this section, the combined-status endpoint returned no statuses and the connector's commit-workflow-runs endpoint returned no PR-triggered runs for SHA `7eadcc1d3c078f0c86849266d7191cceb594eff6`. Therefore exact-head Actions conclusions for that SHA remain unverified. The dated report append below is intended to trigger the configured staging workflows; their results must be inspected separately.

**Decision remains: STAGING ONLY — DO NOT PUBLISH.**


## Final audit before this staging report refresh — 2026-11-30

Immediately before this append, staging head was `4b6e8e9ce80daad9671d1ed95c4cdfc4771df0ad`; production main remained `dca0db7aa30118ecc18350db8dc406e6cac91554`, with staging 2,823 commits ahead and 0 behind. The combined-status endpoint returned an empty list and the connector's commit-workflow-runs endpoint returned no PR-triggered runs for that staging SHA; therefore no exact-head Actions result is claimed.

A fresh read of the frozen inputs still returns shortlist blob `475e68ae17ab97bd937e73e5ce4794e0dcd76551` and task blob `77abf35146825f05e3e58cfdd7a73b3c7302c967`. All five levels remain exactly 200 written / 200 unique / 200 editorial holds / 200 pending tasks / 0 approved. The evidence register blob is `f0103d056ed27a2d623d217cb189ce6b10046655`, with 35 author-side notes, 0 independent word-review receipts, 0 real audio-listening receipts and 0 browser checks; iPhone, hosting, preservation and production-deployment fields remain null.

The canonical approved-release manifest and canonical independent release-evidence file were both checked at their required paths and returned GitHub 404 / NOT_FOUND. They were not created as placeholders. The release-evidence status remains `BLOCKED_PENDING_INDEPENDENT_QC_DO_NOT_PUBLISH`.

This append is staging documentation only. It does not modify the shortlist, task inventory, production main or protected production assets.

**Decision remains: STAGING ONLY — DO NOT PUBLISH.**


## C1 tenth ten-word evidence triage and current staging verification — 2026-11-30

Added [C1 tenth ten-word exact-sense, publisher-level and Myanmar triage](CEFR-1000-EVIDENCE-2026-11-30-C1-TENTH-10-EXACT-SENSE-AND-CEFR-TRIAGE.md), covering `CEFR1000-C1-0811`–`CEFR1000-C1-0820`: functional, divine, municipal, naval, neutral, popularity, sacred, spy (noun), noble and suspension. The note records the frozen shortlist/task SHAs, original `A2-C1-EDITORIAL-STARTER.json` blob SHA, source URLs, observation date, exact POS/sense, Myanmar and example triage, and access/version limitations. It is author-side research only.

Key publisher conflicts and sense risks:
- `functional`: Cambridge B2 practical/useful adjective sense vs Oxford 5000 C1 word/POS.
- `naval`: Cambridge C2 vs Oxford 5000 C1 on the navy-related adjective.
- `neutral`: Cambridge C1 for the non-partisan sense vs Oxford 5000 B2; a separate Oxford 3000 live-list extract surfaced A2, requiring list/version reconciliation.
- `popularity`: Cambridge B2 vs Oxford 3000 B1; no matching entry was found in the opened Oxford 5000 additional-word PDF.
- `spy`: Cambridge noun B1, while its C1 marker is for the verb; Oxford 5000 lists the noun/verb at C1. Do not transfer the verb label to the noun.
- `suspension`: the shortlist definition mixes senses. Oxford's Education C1 topic tag is attached to disciplinary suspension, not automatically to the shortlisted classes-stopped sense.
- `municipal`, `sacred` and `noble` have convergent Cambridge/Oxford C1 leads for the selected senses. `divine` has Oxford C1 word/POS support, while the retrieved Cambridge definition extract did not show a CEFR marker.

Oxford 5000 PDF was opened directly; its indexed copy is several years old and should be reconciled against the current live Oxford word list. Cambridge pages were retrieved as official publisher search-result extracts, not independently reopened in a second review. Oxford topic tags are not interchangeable with Oxford 3000/5000 CEFR labels. No WordNet-derived level or named entity was used. All ten tasks remain pending; no shortlist/task/reviewer/approval flags changed.

### Commits and frozen inventory

- Research note commit: `a42f7b1b4700576545208711accde8d70951e6ee`
- Author-side evidence-register update commit: `516ce7fdbba8881d04ae4123a0d5197ec13774e3`
- At the time of this report refresh, staging head was `516ce7fdbba8881d04ae4123a0d5197ec13774e3`; production `main` was `dca0db7aa30118ecc18350db8dc406e6cac91554` (staging 2,826 ahead, 0 behind).
- Frozen shortlist blob remains `475e68ae17ab97bd937e73e5ce4794e0dcd76551`; independent-review tasks blob remains `77abf35146825f05e3e58cfdd7a73b3c7302c967`.
- Release-evidence register blob is now `50d4555bbef419be8a1bb94433edf120f581b0bc`, with 36 author-side notes.

Exact current inventory from freshly fetched JSON:

| Level | Written | Unique | Editorial hold | Pending tasks | Independently approved |
|---|---:|---:|---:|---:|---:|
| A1 | 200 | 200 | 200 | 200 | 0 |
| A2 | 200 | 200 | 200 | 200 | 0 |
| B1 | 200 | 200 | 200 | 200 | 0 |
| B2 | 200 | 200 | 200 | 200 | 0 |
| C1 | 200 | 200 | 200 | 200 | 0 |
| **Total** | **1,000** | **1,000** | **1,000** | **1,000** | **0** |

All entries remain first-pass/unverified. Independent word-review receipts: 0; real George/Emma listening receipts: 0; browser checks: 0; physical iPhone Safari evidence: null; measured Pages hosting evidence: null; protected-asset/privacy attestation: null; production deployment confirmation: null. The canonical approved-release manifest and canonical independent release-evidence file remain absent (GitHub 404) and were not created as placeholders.

### Actual GitHub Actions runs and decoded job logs

These are the actual push-triggered runs on the pre-research staging SHA `543e7eb259da1cc113ab8945a404e77a4835e948`, not runs on the newer research/evidence commits above:

- [Five-level structural QA run 46319646203](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46319646203): **7/7 jobs successful**. Decoded level-job logs show A1, A2, B1, B2 and C1 each `provisional_written: 200`, `review_tasks: 200`, `independently_verified: 0`, `release: BLOCKED`; each logged the staging ref and exact checked-out SHA. The intake-refusal and release-veto jobs also succeeded.
- [Staging structural QA run 46319646254](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46319646254): **14/14 jobs successful**. The five level-specific structural jobs, five cross-level Node checks, corrupted-provisional-data rejection, audio/release adversarial checks and staging release-denial checks all concluded success.
- [Independent evidence gate run 46319646287](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46319646287): controlled-denial job **successful**. Its decoded log asserts independently verified counts of zero at all five levels and zero unverified approval claims.
- [Go-live documentary QC run 46319646241](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46319646241): job conclusion **success**, 78/79 steps successful and one conditional full-evidence enforcement step skipped because no approved release candidate exists. The decoded log reports source-reviewed 0/1,000, both-voice listening 0/1,000 and actual production confirmed false. It explicitly blocks the missing approved manifest, 0/1,000 independent packets, incomplete per-level signoffs, absent George/Emma listening, absent desktop/mobile regression, absent physical iPhone Safari evidence, absent measured Pages hosting evidence, missing final 54-lesson/IELTS/audio/privacy preservation evidence and missing formal release approval. The protected-production-assets comparison passed for this staging snapshot; that is not final preservation/privacy attestation.

The research-note path, release-evidence JSON and this report path are configured in the relevant workflow path filters. The new commits after SHA `543e7eb...` were not included in the runs listed above. A push of this report refresh is expected to trigger the configured checks; their exact-head runs must be checked separately. Do not infer a pass for SHA `516ce7f...` or for this report commit from the successful older baseline.

**Decision remains: STAGING ONLY — DO NOT PUBLISH.**


## Exact-head Actions verification after the report append — SHA 0c0f8b8a4da4bb8ad1e8e03d0c195db6d78d7bd7

The four configured push workflows were fetched after they completed and their actual job lists, conclusions, selected decoded logs and go-live step summaries were inspected. All four runs were triggered on the exact report-append SHA `0c0f8b8a4da4bb8ad1e8e03d0c195db6d78d7bd7`:

- [Five-level structural QA run 46322668304](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46322668304): **7/7 jobs successful**. Each A1, A2, B1, B2 and C1 level log records 200 provisional entries, 200 review tasks, 0 independently verified and `release: BLOCKED`; the intake refusal and staging release-veto jobs also succeeded.
- [Staging structural QA run 46322668258](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46322668258): **14/14 jobs successful**. All five structural integrity jobs, all five Node cross-level jobs, corrupted-provisional-data rejection, audio/release adversarial checks and release-denial checks concluded success.
- [Independent evidence gate run 46322668314](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46322668314): **1/1 job successful**. The decoded log confirms independently verified counts remain zero at every level and no unsupported approval claim is present.
- [Go-live documentary QC run 46322668278](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46322668278): **1/1 job successful; 79/80 steps successful; one conditional step skipped**. The skipped step is “Explicitly enforce ALL evidence if release candidate manually checked”; no release candidate exists. The decoded log reports source-reviewed 0/1,000, both-voice listening 0/1,000, actual production confirmed false; it blocks the missing approved manifest, independent packets/signoffs, real George/Emma listening, desktop/mobile regression, physical iPhone Safari evidence, measured Pages hosting evidence, final 54-lesson/IELTS/audio/privacy preservation evidence and formal release approval. Synthetic Pages-limit and adversarial-evidence tests passed; these are not real hosting measurements or real device/listening checks. The production-protection comparison logged `PASS: protected production assets untouched by staging migration`; this is not a final privacy/preservation attestation.

All jobs and steps that were not conditionally skipped concluded success; no failure was found and no rerun was needed. The workflow source uses checkout/setup-node/setup-python v7 as applicable. These are CI/mechanical integrity results only, not human linguistic approval or launch authorization.

At this exact-head verification, the report-append commit under test was `0c0f8b8a4da4bb8ad1e8e03d0c195db6d78d7bd7`; production main remained `dca0db7aa30118ecc18350db8dc406e6cac91554`. The following report-only refresh is another staging commit and will trigger the configured push checks again; its runs must be inspected separately.

**Decision remains: STAGING ONLY — DO NOT PUBLISH.**


## Exact-head CI on the preceding report commit and GitHub Pages source-limit evidence — 2026-11-30

The preceding report commit `553fbb78931b64098c2daf8991b2febeda588b27` was checked against the actual push-triggered runs and decoded logs:

- [Five-level structural QA run 46322877725](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46322877725): **7/7 jobs successful**. A1, A2, B1, B2 and C1 each logged 200 provisional entries, 200 review tasks, 0 independently verified and `release: BLOCKED`; intake refusal and staging release-veto jobs succeeded.
- [Staging structural QA run 46322877702](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46322877702): **14/14 jobs successful**. All five structural integrity jobs, all five cross-level Node checks, corrupted-data rejection, audio/release adversarial tests and release-denial checks succeeded.
- [Independent evidence gate run 46322877691](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46322877691): **1/1 job successful**; no authenticated independent evidence was present.
- [Go-live documentary QC run 46322877705](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46322877705): **1/1 job successful; 79/80 steps successful; one conditional step skipped** because no approved release candidate exists. Its log again records source-reviewed 0/1,000, both-voice listening 0/1,000 and actual production confirmed false. All required release blockers remain; the production-protection comparison passed. No failures or reruns were needed.

### Official GitHub Pages limits — source checked 2026-11-30

GitHub's official [GitHub Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) page states:
- source repositories have a **recommended** 1 GB limit;
- a published Pages site may be **no larger than 1 GB**;
- deployments time out after **10 minutes**;
- bandwidth has a **soft 100 GB/month** limit;
- native Pages builds have a **soft 10 builds/hour** limit, with an exception when a custom GitHub Actions workflow builds and publishes the site;
- Pages must not be used as free hosting for an online business/e-commerce/SaaS site or for sensitive transactions.

GitHub repository metadata on this date reports the entire source repository at **127,367 KiB (about 124.4 MiB)**, below the recommended 1 GB source-repository size. This is repository metadata only; it is **not** the generated/published Pages artifact size. The fetched workflow filenames on `main` were `academy-production-qa.yml`, `kokoro-full-audio.yml` and `kokoro-smoke.yml`; no Pages deployment workflow was identified by filename. The staging branch contains CEFR QA/audio workflows but no workflow named for Pages deployment. Therefore the custom-Actions 10-build exception is **not assumed** to apply; the actual Pages publishing configuration must be verified.

Still missing: measured published-site artifact size, measured deployment duration, actual monthly bandwidth/traffic evidence, confirmed Pages publishing method, and privacy/policy confirmation that the site does not handle sensitive transactions. The synthetic threshold tests are mechanical policy checks only; they do not satisfy those real hosting measurements.

At the time of this report update, production main remained `dca0db7aa30118ecc18350db8dc406e6cac91554`; the report refresh is staging-only and will trigger the configured workflows again. Check those new exact-head runs separately.

**Decision remains: STAGING ONLY — DO NOT PUBLISH.**


## Exact-head verification of the Pages-limit/report refresh — SHA 8d7fda604eb7a0f65eb839c75c598977245e8c76

Actual push-triggered runs for the preceding report commit `8d7fda604eb7a0f65eb839c75c598977245e8c76` completed and their job conclusions/logs were inspected:

- [Five-level structural QA run 46323106961](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46323106961): **7/7 jobs successful**. Its five level logs each state 200 provisional entries, 200 review tasks, 0 independently verified, and `release: BLOCKED`; the intake refusal and staging release-veto jobs also succeeded.
- [Staging structural QA run 46323106927](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46323106927): **14/14 jobs successful**, including five structural-integrity jobs, five cross-level checks, corrupted-provisional-data rejection, audio/release adversarial tests and release-denial checks.
- [Independent evidence gate run 46323106903](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46323106903): **1/1 job successful**; no authenticated independent review evidence exists.
- [Go-live documentary QC run 46323106931](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46323106931): **1/1 job successful; 79/80 steps successful; one conditional step skipped** because no approved release candidate exists. The decoded log states source-reviewed 0/1,000, both-voice listening 0/1,000 and actual production confirmed false. It blocks the missing approved manifest, all independent packets/signoffs, real George/Emma listening, matched desktop/mobile regression, physical iPhone Safari evidence, measured Pages hosting evidence, final 54-lesson/IELTS/audio/privacy preservation evidence and formal approval. Synthetic Pages-limit checks passed, but real measurements remain absent. The production-protection comparison passed. Blocker artifact: `cefr-1000-go-live-blocker-report` (artifact ID `15334618569`).

The five level logs independently report:

| Level | Provisional written | Review tasks | Independently verified | Release |
|---|---:|---:|---:|---|
| A1 | 200 | 200 | 0 | BLOCKED |
| A2 | 200 | 200 | 0 | BLOCKED |
| B1 | 200 | 200 | 0 | BLOCKED |
| B2 | 200 | 200 | 0 | BLOCKED |
| C1 | 200 | 200 | 0 | BLOCKED |

At that verification, staging head was `8d7fda604eb7a0f65eb839c75c598977245e8c76`; production main remained `dca0db7aa30118ecc18350db8dc406e6cac91554` (staging 2,829 ahead, 0 behind). The report-only commit that follows will trigger the configured checks again and must be checked separately.

**Decision remains: STAGING ONLY — DO NOT PUBLISH.**


---

## 2026-11-30 run 8 — C1 exact-sense research and exact-head CI baseline

**Research note:** [C1 eleventh ten-word exact-sense/CEFR and Myanmar triage](CEFR-1000-EVIDENCE-2026-11-30-C1-ELEVENTH-10-EXACT-SENSE-AND-CEFR-TRIAGE.md).

Seven new author-side source analyses were added for \`ethics\`, \`insight\`, \`chronic\`, \`productive\`, \`unity\`, \`transaction\` and adjective \`veteran\`. Three records (\`disability\`, \`manufacturer\`, \`slavery\`) were checked against earlier author-side notes and are explicitly not counted as new independent evidence. Main findings: Cambridge C1/Oxford B2 word-list conflict for \`insight\`; Cambridge C2/Oxford A2 word-list challenge for \`chronic\` (Oxford Health problems C1 is a topic tag only); convergent Cambridge/Oxford C1 leads for \`transaction\`; Oxford C1 word/POS lead for \`productive\`; and no exact C1 adjective badge confirmed for \`veteran\`. All ten remain held. The source records contain no WordNet synset or named-entity provenance fields, so historical WordNet lineage cannot be confirmed or excluded from these records alone.

### Frozen inventory and independent-review counts

The shortlist and task JSON blobs remain unchanged: shortlist \`475e68ae17ab97bd937e73e5ce4794e0dcd76551\`; review tasks \`77abf35146825f05e3e58cfdd7a73b3c7302c967\`. Counts were re-read from both JSON files before this report update.

| Level | Written | Unique headwords | Editorial hold | Pending independent tasks | Independently checked | Approved |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 200 | 200 | 200 | 0 | 0 |
| A2 | 200 | 200 | 200 | 200 | 0 | 0 |
| B1 | 200 | 200 | 200 | 200 | 0 | 0 |
| B2 | 200 | 200 | 200 | 200 | 0 | 0 |
| C1 | 200 | 200 | 200 | 200 | 0 | 0 |
| **Total** | **1,000** | **1,000** | **1,000** | **1,000** | **0** | **0** |

No cross-level duplicate headwords were found in the frozen shortlist. All 1,000 remain provisional and on editorial hold. No review-task, reviewer, approval, audio or release flags were changed.

### Actual GitHub Actions runs on the parent staging SHA

The following push-triggered workflows were completed on exact parent SHA \`f3ebb3a1af432c9c0c1f7ad4b7e7a1e00b796ba5\` before this research/report commit. Their job conclusions and logs were inspected:

- [Staging structural QA — run 46323348848](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46323348848): **14/14 jobs successful**. Five parallel Python level-specific integrity jobs each reported \`errors: []\` and \`independent_approval_inferred: false\`; five Node cross-level jobs each reported 200 provisional entries, 200 review tasks, 0 independently verified and \`release: BLOCKED\`. Corrupted-data, audio-adversarial and release-denial jobs also succeeded.
- [Five-level structural QA — run 46323348844](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46323348844): **7/7 jobs successful**, including separate A1, A2, B1, B2 and C1 structural jobs, provisional-intake refusal tests and staging release-veto checks.
- [Independent evidence gate — run 46323348836](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46323348836): **1/1 job successful**; the successful result is a controlled denial because authenticated independent evidence is absent.
- [Go-live documentary QC — run 46323348843](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46323348843): **1/1 job successful; 79/80 steps successful; one conditional full-evidence step skipped** because no approved release candidate exists. The decoded log states source-reviewed 0/1,000, both-voice listening 0/1,000 and actual production confirmed false. It explicitly blocks missing real George/Emma listening receipts, matched desktop/mobile Chromium and WebKit regression, physical iPhone Safari and British-audio test evidence, and actual measured GitHub Pages hosting evidence. The production-preservation guard passed. Synthetic threshold checks passed for 1 GB site size, 100 GB bandwidth, 600-second deployment and 10 native builds/hour; these are not actual published-site measurements.

The five Node level logs report:

| Level | Provisional written | Review tasks | Independently verified | Release |
|---|---:|---:|---:|---|
| A1 | 200 | 200 | 0 | BLOCKED |
| A2 | 200 | 200 | 0 | BLOCKED |
| B1 | 200 | 200 | 0 | BLOCKED |
| B2 | 200 | 200 | 0 | BLOCKED |
| C1 | 200 | 200 | 0 | BLOCKED |

The go-live log additionally blocks final 54-lesson, separate IELTS 1,000-word bank, established production George/Emma audio and privacy preservation evidence, plus confirmed production deployment. The synthetic protected-assets comparison passed; it is not a substitute for final human preservation attestation.

The relevant workflows' push path filters include \`draft/CEFR-1000-EVIDENCE-*.md\` and \`draft/CEFR-1000-STAGING-REPORT-*.md\`; this research note and report update therefore trigger fresh staging checks. The parent-SHA results above must not be mislabelled as runs on the new report commit; check the new exact-head runs separately.

### Production and release decision

Production \`main\` remained \`dca0db7aa30118ecc18350db8dc406e6cac91554\`; before this update, staging was 2,830 commits ahead and 0 behind. No merge, main modification, publication or deployment was performed.

**Still blocked:** independent English/Myanmar/example/exact-sense CEFR signoffs 0/1,000; final George/Emma audio/listening receipts 0/1,000; matched browser/mobile regression 0; physical iPhone Safari evidence absent; actual GitHub Pages measurements absent; final protected-production asset attestations incomplete; production deployment unconfirmed.

**Decision remains: STAGING ONLY — DO NOT PUBLISH.**


---

## Exact-head verification — research/report commit 87c44a1da96b8f22499038e1317401cbaa99684e

Actual push-triggered runs for the research/report commit completed successfully:

- [Five-level Python structural QA run 46327335516](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46327335516): **7/7 jobs successful**. A1, A2, B1, B2 and C1 each logged 200 provisional, 200 review tasks, 0 independently verified, \`release: BLOCKED\`.
- [Five-level provisional/adversarial QA run 46327335474](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46327335474): **11/11 jobs successful**.
- [Cross-level structural and release-adversarial QA run 46327335475](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46327335475): **14/14 jobs successful**. Five Node level logs each confirm 200 provisional, 200 review tasks and 0 independently verified.
- [Independent evidence gate run 46327335495](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46327335495): **1/1 job successful**, correctly asserting no authenticated independent evidence.
- [Go-live documentary QC run 46327335401](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46327335401): **1/1 job successful; 79/80 steps successful; one conditional full-evidence step skipped** because no approved candidate exists. The log reports 67 author-side notes, 355 canonical task IDs, source-reviewed 0/1,000, both-voice listening 0/1,000, actual production confirmed false, no verified physical iPhone Safari/British-audio test, no actual measured Pages evidence, and protected production assets untouched. Synthetic Pages threshold checks passed only.

### Release-gate audit and staging hardening

The release gate previously checked HTTPS syntax and non-empty IDs but did not reject fixture URLs or obvious AI/bot identities, and it did not ensure the audio listener differed from the original author. The following staging commit adds those fail-closed checks and negative tests for fixture evidence, AI reviewer identities and author self-listening. The synthetic fixture is allowed only in the negative-test child process; the real release workflow does not set the test-mode environment variable. This hardening rejects obvious forgeries but cannot authenticate a human or verify external URL contents.

The exact per-level state remains 200 written, 200 unique, 200 held, 200 pending and 0 independently checked/approved for each level. No shortlist/task/reviewer/audio/release fields changed. Production \`main\` remains \`dca0db7aa30118ecc18350db8dc406e6cac91554\`. This commit remains staging-only and its new exact-head workflows must be inspected separately.


## Release-gate authenticity hardening — 2026-11-30

A code audit found that the previous readiness script required HTTPS syntax and non-empty reviewer/listener IDs but did not reject reserved fixture domains or obvious AI/bot identities. It also did not require the audio listener to differ from the original author. This was a schema-level gap: synthetic-looking receipts could satisfy URL/identity syntax if copied into a release packet.

The staging patch now:
- Rejects reserved \`.invalid\`, \`.example\`, \`.test\`, localhost and example domains, plus fixture/mock/synthetic/placeholder/test-only URL markers.
- Rejects obvious AI, bot, fixture, test, mock, synthetic, unknown, automation, system and assistant identities for reviewers and listeners.
- Requires the audio listener to differ from the original author and the listening evidence URL to be separate from generation provenance.
- Applies the stronger URL check to source URLs, reviewer evidence, audio provenance/listening, gate evidence, physical iPhone screen evidence and the production live URL.
- Isolates synthetic fixtures behind \`CEFR1000_TEST_MODE=1\` inside the negative-test child process; the real release workflow does not set this variable.
- Adds negative tests for production-mode fixture rejection, AI reviewer identities and author self-listening.

This rejects obvious synthetic evidence but does not authenticate a real person's identity or an external URL. Human credentials, actual audio listening, physical-device testing and production measurements still require manual evidence. No reviewer/audio receipts were created and no release was approved.


## CI repair — release-gate authenticity test harness

The first authenticity-hardening run exposed a test-harness issue, not a release-gate acceptance: [run 46327945287](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46327945287), job “Adversarial release audio evidence checks” (job 141550956457), failed after the production-mode negative test generated a blocker JSON larger than Node's default 1 MiB \`spawnSync\` buffer. The log ended with an unterminated JSON parse at byte 1,114,112. The release gate itself did not approve or deploy anything.

Repair on staging:
- Increased the negative-test subprocess \`maxBuffer\` to 32 MiB so the complete fail-closed blocker report is parsed rather than truncated.
- Corrected the whitespace token boundary in the human-identity regular expression.
- Added a test that generation provenance cannot double as listening evidence, and a spaced “AI Reviewer” identity is rejected.
- Explicitly sets \`CEFR1000_TEST_MODE: '0'\` on the real structural workflow's release-denial step. Only the isolated negative-test child process receives test mode.

The failed run remains recorded; the repair commit's new exact-head jobs must pass before the harness is considered repaired.


---

## 2026-11-30 automation run 8 — C1 tasks 0903–0912 source triage and release-gate recheck

**New author-side research note:** [C1 twelfth ten-word exact-sense, CEFR-conflict and Myanmar triage](CEFR-1000-EVIDENCE-2026-11-30-C1-TWELFTH-10-EXACT-SENSE-AND-CEFR-TRIAGE.md), covering frozen tasks `CEFR1000-C1-0903` through `CEFR1000-C1-0912`:

`coastal`, `commentary`, `backing`, `bearing`, `striking`, `solely`, `resist`, `gradually`, `repeatedly`, `unexpected`.

The note records Cambridge and Oxford publisher URLs, observation date 2026-11-30, source batch/shortlist/task blob provenance, exact POS/sense, Myanmar gloss refinements, and original-example grammar proposals. Key findings:

- **Publisher level conflicts:** `coastal` Cambridge B2 / Oxford 5000 C1; `backing` Cambridge C2 financial-support sense / Oxford 5000 C1.
- **Strong provisional-C1 challenges:** `striking` is B2 in both Cambridge and Oxford 5000; `gradually` is Cambridge B2 and Oxford 3000 B2; `unexpected` is Cambridge B1. Do not auto-retier without independent review.
- **C1 source leads:** `solely` is Cambridge C1 and Oxford 5000 C1; `repeatedly` is Cambridge C1; the frozen `resist` definition matches Cambridge's C1 refusal/opposition sense, while a distinct self-restraint sense is B2.
- **Sense/POS caution:** Oxford lists `commentary` noun C1, while the inspected Cambridge English page showed no CEFR badge; `bearing` is taught through the collocation “have a bearing on”, so the reviewer must decide whether the lexical unit is the noun sense or the phrase. No CEFR level is inferred for `bearing`.
- The Oxford PDF inspected is the additional 2,000 B2/C1 entries, not the complete Oxford 3000; no-match results from that PDF alone are not used as evidence of absence or of a lower level.
- The original A2–C1 starter file describes itself as unverified and has no WordNet synset, lexicographer-file or named-entity provenance fields. Historical WordNet lineage cannot be established or excluded from these records; no WordNet or named-entity-derived CEFR claim is made.

Research-note commit: `c992e216e2a74fe32c0d144ec31a638676024dc8`. Author-side evidence-register update: `aee4391578ebd6acf3e35efa02fe3fdf90d277a5`. The register now has 38 author-side notes; its status remains `BLOCKED_PENDING_INDEPENDENT_QC_DO_NOT_PUBLISH`. Independent word-review receipts remain 0; George/Emma listening receipts remain 0; browser checks remain empty; iPhone, hosting and production attestations remain null. No approval or review receipt was created.

### Re-read frozen inventory

Both frozen JSON blobs were re-fetched after the research work and remain unchanged:

- Shortlist blob: `475e68ae17ab97bd937e73e5ce4794e0dcd76551`.
- Independent-review task blob: `77abf35146825f05e3e58cfdd7a73b3c7302c967`.

| Level | Written | Unique headwords | Unique headword/POS/definition keys | Editorial holds | Pending tasks | Independently checked | Approved |
|---|---:|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 200 | 200 | 200 | 200 | 0 | 0 |
| A2 | 200 | 200 | 200 | 200 | 200 | 0 | 0 |
| B1 | 200 | 200 | 200 | 200 | 200 | 0 | 0 |
| B2 | 200 | 200 | 200 | 200 | 200 | 0 | 0 |
| C1 | 200 | 200 | 200 | 200 | 200 | 0 | 0 |
| **Total** | **1,000** | **1,000** | **1,000** | **1,000** | **1,000** | **0** | **0** |

All five reviewed flags (English, Myanmar, example, level, pronunciation) remain false for all 1,000 entries. No cross-level duplicate headwords were found. These are structural counts only, not independent lexical or CEFR approval.

### Actual GitHub Actions baseline job and log audit

The latest complete run set already recorded in this report is on parent staging SHA `87c44a1da96b8f22499038e1317401cbaa99684e`, before the new research/evidence/report commits. Job conclusions and selected decoded logs were re-fetched and inspected:

- [Five-level Python structural QA — run 46327335516](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46327335516): **7/7 jobs successful**. Separate A1, A2, B1, B2 and C1 structural jobs plus the release-denial job all completed. The C1 job logged 200 provisional entries, 200 tasks, 0 independently verified, `release: BLOCKED`.
- [Provisional/adversarial QA — run 46327335474](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46327335474): **11/11 jobs successful**. Level-specific structural and provisional-intake refusal checks completed.
- [Cross-level structural/release-adversarial QA — run 46327335475](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46327335475): **14/14 jobs successful**. Five Node level jobs each logged 200 provisional / 200 review tasks / 0 independently verified / `BLOCKED`; corrupted-data, task-ID swap, audio mismatch and controlled release-denial checks passed.
- [Independent evidence gate — run 46327335495](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46327335495): **1/1 job successful**. The Node gate asserted `BLOCKED`, 0 independently verified at every level, and 0 unverified approval claims. This is a successful controlled denial, not approval.
- [Go-live documentary QC — run 46327335401](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46327335401): **1/1 job successful; 79/80 steps successful; one conditional full-evidence enforcement step skipped** because no approved release candidate exists. Its decoded log states source-reviewed `0/1,000`, both-voice George/Emma listening `0/1,000`, actual production confirmed `False`, no verified physical iPhone Safari/British-audio evidence, and no actual measured GitHub Pages evidence. The log explicitly blocks the missing independent manifest/reviews, audio listening, device QA, hosting measurements and production confirmation. The synthetic protected-production-assets guard passed; this is not the final human preservation attestation.

For the two new research/evidence commits, the commit combined-status endpoint returned no status entries. It does not expose check-run details for these push-triggered workflows. Therefore no exact-head CI pass is claimed for `c992e216e2a74fe32c0d144ec31a638676024dc8` or `aee4391578ebd6acf3e35efa02fe3fdf90d277a5`; their corresponding push-run job conclusions/logs remain to be retrieved. The historical parent-SHA runs above are not relabelled as runs on the new commits.

### Production separation and decision

A fresh compare of `main` against `cefr-5000-bilingual-qa-staging` returned **2,835 commits ahead / 0 behind**. Production `main` remains `dca0db7aa30118ecc18350db8dc406e6cac91554`; the merge base is still that exact SHA. No merge, main edit, publication or deployment occurred.

**Still blocked:** independent English/Myanmar/example/exact-sense CEFR signoffs 0/1,000; final George/Emma listening receipts 0/1,000; matched desktop/mobile browser regression 0; physical iPhone Safari evidence absent; actual measured Pages hosting evidence absent; final 54-lesson, separate IELTS bank, established production audio and privacy attestations incomplete; production deployment unconfirmed.

**Decision remains: STAGING ONLY — DO NOT PUBLISH.**


---

## C1 thirteenth batch, CI repair and latest staging verification — 2026-11-30

**New author-side source note:** [C1 thirteenth ten-word exact-sense, CEFR-conflict and Myanmar triage](CEFR-1000-EVIDENCE-2026-11-30-C1-THIRTEENTH-10-EXACT-SENSE-AND-CEFR-TRIAGE.md), covering frozen tasks \`CEFR1000-C1-0913\` through \`CEFR1000-C1-0922\`: congressional, destiny, adopt, sustainable, acknowledge, advisory, respective, scenario, qualify and partially.

The note preserves publisher URLs, observation date 2026-11-30, exact POS/sense, original starter indices, starter blob SHA \`b04dd85db5cfae131c25aa4c73109778991b6fdc\`, frozen shortlist blob SHA \`475e68ae17ab97bd937e73e5ce4794e0dcd76551\`, and review-task blob SHA \`77abf35146825f05e3e58cfdd7a73b3c7302c967\`. Cambridge direct opens returned HTTP 403, so Cambridge indexed extracts are explicitly treated as research leads; the Oxford 5000-by-CEFR PDF was opened and searched directly.

Key findings:
- **Oxford C1 word/POS:** congressional and respective. **Oxford B2 word/POS:** sustainable, scenario and partially; the live Oxford 3000/5000 list also labels adopt verb B2.
- **Cambridge exact-sense leads:** destiny C1; sustainable C1; acknowledge C1; respective C1; scenario C2 for the future-events sense; qualify B2 for the legal-entitlement/grant-eligibility sense; partially C1.
- **Conflict / provisional-C1 challenges:** sustainable has Cambridge C1 vs Oxford B2; scenario has Cambridge C2 for the selected future-situation sense vs Oxford B2 word/POS; partially has Cambridge C1 vs Oxford B2; adopt has Oxford B2; qualify has Cambridge B2. Do not auto-retier.
- **No comparable Cambridge CEFR marker in the retrieved extracts:** congressional, adopt and advisory. Oxford C2 topic tags for destiny/advisory are topic metadata, not headword CEFR levels; Oxford B1 topic tags for qualify belong to job-training and sports senses, not the shortlisted grant-eligibility sense.
- **Editorial risks:** congressional is US-institution-specific and needs British-learning context; advisory's draft “without making the final decision” restriction is unsupported; qualify's “before applying” sequence is awkward. The note proposes tighter Myanmar glosses and original example revisions without changing the shortlist.

The author-side release-evidence note index now contains **39 notes**. Its status remains \`BLOCKED_PENDING_INDEPENDENT_QC_DO_NOT_PUBLISH\`; all independent review receipts, audio listening receipts, browser checks and discrepancy-reconciliation receipts remain empty. Physical iPhone, hosting, protected-production attestation and production deployment fields remain null.

### Frozen inventory and exact per-level state

The shortlist and independent-review task JSON blobs were re-fetched and remain unchanged. Structural counts remain:

| Level | Written | Unique headwords | Editorial hold | Pending tasks | Independently checked | Approved |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 200 | 200 | 200 | 0 | 0 |
| A2 | 200 | 200 | 200 | 200 | 0 | 0 |
| B1 | 200 | 200 | 200 | 200 | 0 | 0 |
| B2 | 200 | 200 | 200 | 200 | 0 | 0 |
| C1 | 200 | 200 | 200 | 200 | 0 | 0 |
| **Total** | **1,000** | **1,000** | **1,000** | **1,000** | **0** | **0** |

All English, Myanmar, example, level and pronunciation review flags remain false. Cross-level duplicate headwords remain 0. These are structural facts, not independent linguistic approval.

### Actual GitHub Actions failures, repairs and exact-head verification

Two stale assertions in the negative-test harness were repaired; the fail-closed release gate itself was not weakened:

1. [Run 46329679111](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46329679111), on SHA \`e01715be2eececa0aba975acd497ba6472604041\`, failed because the test expected the old live-URL blocker wording. The gate correctly emitted the newer non-placeholder verified-live-URL wording. Test-only repair: commit \`397063a292f5116f711b62d1a2b028c8869209c1\`.
2. [Run 46336286278](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46336286278), on SHA \`397063a292f5116f711b62d1a2b028c8869209c1\`, exposed a second stale test expectation for the Myanmar reviewer error. The gate correctly requires a non-automated human identity different from the author. Test-only repair: commit \`1b3069fb66e870fe742e0b88c58c13ecf1985201\`.

After both repairs, the exact code commit \`1b3069fb66e870fe742e0b88c58c13ecf1985201\` passed:
- [Staging structural QA run 46336512980](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46336512980): **14/14 jobs successful**. Five Node cross-level logs each report 200 provisional entries, 200 matching review tasks, 0 independently verified and \`release: BLOCKED\` for A1, A2, B1, B2 and C1. The five Python level-specific structural jobs, corrupted-data rejection, controlled release denial and adversarial release-audio evidence job all concluded successful. The repaired negative tests reject stale review hashes, pending CEFR signoff, wrong-level source labels, generic non-exact CEFR evidence, mismatched/reused audio and invalid audio signatures.
- [Go-live documentary QC run 46336512975](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46336512975): **1/1 job successful; 79/80 steps successful; one conditional full-evidence enforcement step skipped** because there is no manually approved release candidate. Its decoded log explicitly reports source-reviewed 0/1,000, both-voice listening 0/1,000 and actual production confirmed false. It blocks the missing approved manifest, real George/Emma listening, physical iPhone Safari evidence, measured GitHub Pages hosting evidence, final preservation attestations and formal release-candidate approval. The automated protected-production-assets comparison passed; this is not a human preservation signoff.

These are successful structural/controlled-denial checks, not approval. The conditional full-evidence release step remains intentionally unavailable until a genuine approved candidate exists.

### Production separation and decision

Immediately before this documentation-only update, branch head was \`1b3069fb66e870fe742e0b88c58c13ecf1985201\`; compare with production \`main\` showed 2,839 commits ahead / 0 behind. Production \`main\` remains \`dca0db7aa30118ecc18350db8dc406e6cac91554\`. No merge, main edit, publication or deployment was performed.

**Still blocked:** independent English/Myanmar/example/exact-sense CEFR signoffs 0/1,000; real George/Emma listening receipts 0/1,000; matched browser/mobile regression absent; physical iPhone Safari evidence absent; actual Pages hosting measurements absent; final 54-lesson, separate IELTS bank, established production audio and privacy attestations incomplete; production deployment unconfirmed.

**Decision remains: STAGING ONLY — DO NOT PUBLISH.**


---

## C1 fourteenth batch and exact-head CI refresh — 2026-11-30

Added [C1 fourteenth ten-word exact-sense, CEFR-conflict and Myanmar triage](CEFR-1000-EVIDENCE-2026-11-30-C1-FOURTEENTH-10-EXACT-SENSE-AND-CEFR-TRIAGE.md) for frozen tasks CEFR1000-C1-0923 through CEFR1000-C1-0932: trace, bias, classification, ambivalence, anachronism, antipathy, arbitrate, belligerent, benevolent and brevity.

The note joins the exact task IDs to source paths, indices and source blob SHAs. It records publisher URLs and 2026-11-30 observations; separates exact-sense definitions from CEFR evidence; distinguishes Oxford topic tags from CEFR levels; flags the three publisher conflicts (trace, bias, classification), two weaker translation-page C1 leads (ambivalence, anachronism), and five C1 placements without a substantiated exact English CEFR label. It also triages Myanmar wording, example grammar/sense fit, and missing WordNet/named-entity provenance. No shortlist or review-task content was changed. The author-side evidence-note register now has 40 notes; none is an independent approval receipt.

### Frozen inventory

The source shortlist and task JSON remain pinned to blobs 475e68ae17ab97bd937e73e5ce4794e0dcd76551 and 77abf35146825f05e3e58cfdd7a73b3c7302c967. The ten newly triaged tasks remain pending. Inventory remains exactly 200 written / 200 unique / 200 pending / 0 independently checked and 0 approved at each of A1, A2, B1, B2 and C1 (1,000 total). All English, Myanmar, example, level and pronunciation review flags remain false.

### Historical CI failure inspection and repair disposition

Actual job logs were inspected for the three latest earlier negative-test failures:

- [Run 46329679111](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46329679111), SHA e01715be2eececa0aba975acd497ba6472604041, failed only because the test expected obsolete live-URL blocker wording. The release gate correctly emitted the newer verified-live-URL wording. Test-only repair: 397063a292f5116f711b62d1a2b028c8869209c1.
- [Run 46336286278](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46336286278), SHA 397063a292f5116f711b62d1a2b028c8869209c1, failed on a stale assertion for the Myanmar reviewer-identity blocker. The gate correctly required a non-automated human identity different from the author.
- [Run 46336445968](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46336445968), SHA f908e276f70d7267e0847f60eeef54d488d190fd, repeated the same Myanmar wording assertion. Although the failed job was named “Adversarial release audio evidence checks”, its actual log shows the failing assertion at scripts/cefr1000_release_gate_negative_tests.cjs:326 in the Myanmar self-review fixture; it was not an audio-asset failure. Test-only repair: 1b3069fb66e870fe742e0b88c58c13ecf1985201. The release gate was not weakened.

### Latest completed CI on the preceding exact head

For staging commit 5089f4e08863e65ccf6aa808a2b60881614eb008:

- [Five-level structural QA run 46336907340](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46336907340): **7/7 jobs successful**. The A1, A2, B1, B2 and C1 job logs each report 200 provisional entries, 200 matching review tasks, 0 independently verified and release BLOCKED. Provisional-intake adversarial tests and explicit release-veto regression also passed.
- [Independent evidence gate run 46336907359](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46336907359): **1/1 job successful** by verifying controlled denial, not by approving any word.
- [Go-live documentary QC run 46336907336](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46336907336): **1/1 job successful; 79/80 steps successful; one conditional full-evidence enforcement step skipped** because no manually approved release candidate exists. Its log reports source-reviewed 0/1,000, both-voice listening 0/1,000 and production confirmed false. It blocks the missing approved manifest/reviews, real George/Emma listening, matched desktop/mobile regression, physical iPhone Safari, measured Pages limits, final 54-lesson/IELTS/audio/privacy preservation evidence and formal release-candidate approval. The automated protected-production-assets comparison passed; that is not a human preservation signoff.

The workflow also passed synthetic negative tests for Pages size/bandwidth/build/deployment limits, but measured production hosting evidence remains null. The release-evidence register still has no independent review receipts, audio listening receipts, browser checks, physical iPhone Safari check, hosting check, production preservation attestation or production deployment confirmation.

The current update is a documentation/research-only commit on cefr-5000-bilingual-qa-staging. Final post-update run IDs and decoded job summaries will be recorded separately in draft/CEFR1000-CI-VERIFICATION-2026-11-30.md after the workflows complete.

**Decision: STAGING ONLY — DO NOT MERGE, PUBLISH OR DEPLOY.** Production main was verified at dca0db7aa30118ecc18350db8dc406e6cac91554 before this staging-only commit and was not modified.


---

## C1 fifteenth batch — exact-sense, CEFR and bilingual triage — 2026-11-30

Added [C1 fifteenth ten-word exact-sense, CEFR and bilingual triage](CEFR-1000-EVIDENCE-2026-11-30-C1-FIFTEENTH-10-EXACT-SENSE-AND-CEFR-TRIAGE.md), covering frozen tasks CEFR1000-C1-0933 through CEFR1000-C1-0942: circumspect, coercion, conundrum, corroborate, credence, deference, delineate, dichotomy, disseminate and eclectic.

The note pins each task to recovery-batch 57 path/index and blob SHA 7eaf88b9ed7687b26ccde713262f10fb209743a, frozen shortlist blob 475e68ae17ab97bd937e73e5ce4794e0dcd76551 and task blob 77abf35146825f05e3e58cfdd7a73b3c7302c967. All ten source records still have blank external English/Myanmar/CEFR source fields and false review/approval flags.

Publisher sense checks were recorded for all ten using Cambridge, Oxford Advanced Learner's Dictionary and Collins COBUILD URLs, with 2026-11-30 observation dates. The official Oxford 3000 and Oxford 5000-by-CEFR PDFs were opened and searched; none of the ten headwords was found in either inspected core list. This is a core-list non-match, not proof of a lower level or proof of unsuitability. Cambridge search-indexed translated dictionary pages surfaced C1 tags for coercion and delineate only; these are weak word-level leads, not direct exact-sense CEFR receipts. No inspected publisher CEFR label was found for the other eight. Collins supplied useful exact-sense definitions but no CEFR assignment in the inspected extracts.

Editorial risks and suggested human-review actions are recorded for all ten. Notable points include: coercion's draft “pressure” is too broad unless force/threat is explicit; conundrum's “no obvious solution” is narrower than the publisher problem sense; deference's draft definition overstates acceptance/obedience; delineate merges a boundary sense with the detailed-description sense; dichotomy needs stronger opposition than mere contrast; and credence must not be confused with the unrelated WordNet noun sense “credence table/sideboard”. Princeton WordNet's own description confirms it is sense-based and no longer actively developed; it is not CEFR evidence. No named entity was detected in these ten headwords/examples, but the source batch has no named-entity provenance metadata.

The note suggests more precise Myanmar wording and new original examples without editing the frozen shortlist. The ten tasks remain pending; no reviewer identity, signed decision, source receipt, approval or review flag was created.

### Frozen inventory and release gate

The shortlist and task blobs remain unchanged. Per-level counts remain 200 written / 200 unique / 200 pending tasks / 0 independently checked / 0 approved for A1, A2, B1, B2 and C1 (1,000 total). All 1,000 editorial holds remain in place.

The release-evidence register remains BLOCKED_PENDING_INDEPENDENT_QC_DO_NOT_PUBLISH. There are still 0 independent review receipts and 0 real final-manifest George/Emma listening receipts. Matched desktop/mobile regression, physical iPhone Safari review, measured Pages-limit evidence, final protected-asset/privacy attestations and confirmed production deployment remain absent. This source note does not satisfy any release gate.

**Decision remains: STAGING ONLY — DO NOT MERGE, PUBLISH OR DEPLOY.** Production main and all protected production assets remain untouched.


---

## Exact-head evidence retrieval after the fifteenth C1 triage — 2026-11-30

The new source note was committed as `d598a1af35c1d63392cfb0b6fdc068965ab01637`; the staging-report refresh containing its summary was committed as `67e498aa1507a071476aa98e67472a1d7b0a50ed`. The working branch head was re-fetched and confirmed at `67e498aa1507a071476aa98e67472a1d7b0a50ed`.

- Production `main` remains `dca0db7aa30118ecc18350db8dc406e6cac91554`.
- GitHub compare reports staging branch `ahead`, 2,844 commits ahead and 0 behind main. No merge or main update was performed.
- The provisional shortlist, independent-review task file and release-evidence register were re-fetched. Their blob SHAs remain respectively `475e68ae17ab97bd937e73e5ce4794e0dcd76551`, `77abf35146825f05e3e58cfdd7a73b3c7302c967` and `f30312537c17b84336bf0a06dabe4fdf68ad7586`.
- Exact per-level counts remain 200 written, 200 unique, 200 editorial holds, 200 pending review tasks, 0 independently checked and 0 approved for each of A1, A2, B1, B2 and C1.
- Release register remains `BLOCKED_PENDING_INDEPENDENT_QC_DO_NOT_PUBLISH`; independent review receipts 0, audio listening receipts 0, browser checks 0, physical iPhone Safari evidence null, hosting evidence null and production deployment confirmation null.

**Actions evidence limitation:** the combined commit-status endpoint returned an empty status list for both the new research-note commit and report commit. The available workflow-run retrieval endpoint is explicitly limited to pull-request-triggered runs and returned an empty list for the report commit; it does not expose push-triggered workflow runs. A search for the exact report commit also returned no indexed Actions run. Consequently, no new run ID, job conclusion or decoded job log could be verified for this exact head in this run. Earlier Actions run IDs documented above remain evidence only for their own recorded commits; they are not carried forward as proof for `67e498aa1507a071476aa98e67472a1d7b0a50ed`. This is an observability limitation, not a claim that the workflows passed or failed. No new exact-head CI success is claimed.

**Decision remains: STAGING ONLY — DO NOT MERGE, PUBLISH OR DEPLOY.** The fifteenth C1 note is author-side research only and does not alter any release gate or production asset.


---

## Mechanical headword/sense-key deduplication audit — 2026-11-30

The frozen shortlist blob 475e68ae17ab97bd937e73e5ce4794e0dcd76551 was parsed again. Each level contains exactly 200 entries, 200 distinct case-folded headwords and 200 distinct provisional `headword + part_of_speech + English-definition` keys. There are 0 repeated headwords within a level, 0 repeated provisional keys within a level and 0 headwords repeated across levels.

| Level | Written | Unique headwords | Unique provisional word/POS/definition keys | Duplicate keys | Editorial holds |
|---|---:|---:|---:|---:|---:|
| A1 | 200 | 200 | 200 | 0 | 200 |
| A2 | 200 | 200 | 200 | 0 | 200 |
| B1 | 200 | 200 | 200 | 0 | 200 |
| B2 | 200 | 200 | 200 | 0 | 200 |
| C1 | 200 | 200 | 200 | 0 | 200 |
| **Total** | **1,000** | **1,000** | **1,000** | **0** | **1,000** |

This is a mechanical deduplication check only. A word/POS/definition key is not a human-adjudicated lexical sense ID and does not prove that the chosen sense is semantically correct or appropriately assigned to its CEFR level. Independent exact-sense review remains 0/1,000.

The same audit re-confirmed that all 1,000 editorial holds are true; reviewed_english, reviewed_burmese, reviewed_example, reviewed_level, reviewed_pronunciation and release_approved are each false for all 1,000 entries. All 1,000 review tasks remain pending, with 0 reviewer identities, 0 source evidence URL receipts and 0 approvals. No shortlist or task JSON was modified.


---

## Supplemental secondary CEFR-profile conflict checks — 2026-11-30

Two existing C1 research packets were extended with additional, explicitly lower-confidence CEFR-profile leads. This work remains author-side research; it does not create independent review, a CEFR decision, a source receipt or approval.

- [C1 eighth ten-word triage](CEFR-1000-EVIDENCE-2026-11-30-C1-EIGHTH-10-EXACT-SENSE-AND-CEFR-TRIAGE.md), final note commit `d2a98861a58baad21bb0f45c6c93143cfe115553`, now records secondary cross-checks for tasks `CEFR1000-C1-0991` and `CEFR1000-C1-0992`.
- [C1 final-eight triage](CEFR-1000-EVIDENCE-2026-11-30-C1-NINTH-8-EXACT-SENSE-AND-CEFR-TRIAGE.md), final note commit `a069009af63ce12ae2243b90f559f5069e7c8fc6`, now records secondary cross-checks for tasks `CEFR1000-C1-0993` and `CEFR1000-C1-1000`.

Key source-provenance findings:

- VocaFlare labels the selected verbs **relinquish** and **perpetuate** C1 and attributes its levels to CEFR-J Vocabulary Profile v1.5 and the Octanove C1/C2 profile. The page does not identify which source profile supplied each individual lemma. This is a useful secondary C1 lead, not a publisher approval. For `perpetuate`, it conflicts with the earlier Cambridge B1 translated-entry lead; Cambridge's C1 tag on the related noun `perpetuation` must not be transferred to the verb.
- ExamEnglishforFREE places **obfuscate** in a C2 topic lesson, while the earlier Cambridge translated-entry view supplied a B1 lead. The C2 page is a curated topic lesson with no disclosed per-lemma profile, so the disagreement remains unresolved.
- Try English Test labels **alacrity** C2 in a mixed C1/C2 deck, but Oxford OALD explicitly identifies the exact noun as **Oxford 3000 A2**. The Oxford word-list signal is the stronger publisher evidence; the lower-transparency C2 deck does not justify C1 placement. The original source batch already quarantines alacrity.

These observations strengthen the requirement to distinguish publisher word-list levels, translated-page CEFR tags, derived-form/POS labels and unsourced curated lists. No level was changed. The frozen shortlist blob remains `475e68ae17ab97bd937e73e5ce4794e0dcd76551`; the independent-review task blob remains `77abf35146825f05e3e58cfdd7a73b3c7302c967`. All 1,000 editorial holds remain true, all 1,000 tasks remain pending and independently approved remains 0/1,000. No independent receipt, reviewer identity, audio-listening receipt, browser check, physical iPhone evidence, hosting attestation or production confirmation was created.

The working branch head before this report append was `d2a98861a58baad21bb0f45c6c93143cfe115553`. Production `main` remains `dca0db7aa30118ecc18350db8dc406e6cac91554`; no merge, publication, deployment or production asset change occurred. Exact-head Actions evidence for the report commit will be checked separately; prior run results are not carried forward as proof for this update.

**Decision remains: STAGING ONLY — DO NOT MERGE, PUBLISH OR DEPLOY.**


---

## Re-verified Actions baseline and exact-head observability — 2026-11-30

The latest completed Actions evidence currently recorded for this staging line was re-fetched at the job and decoded-log level. All three runs below checked out **`5089f4e08863e65ccf6aa808a2b60881614eb008`** from `refs/heads/cefr-5000-bilingual-qa-staging`; these results do **not** certify later commits.

| Workflow run | Actual job conclusions | Relevant decoded log evidence |
|---|---|---|
| [Five-level structural QA — 46336907340](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46336907340) | **7/7 jobs successful**: separate A1, A2, B1, B2, C1 jobs, provisional-intake adversarial tests and release-denial regression | Each level job checked out the staging branch and logged exactly 200 provisional entries, 200 matching review tasks, 0 independently verified and `release: BLOCKED`. Intake adversarial tests passed 18 + 15 cases; release-veto tests passed 13 cases. The logs explicitly state this is structural-only and not approval. |
| [Independent evidence gate — 46336907359](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46336907359) | **1/1 job successful** | The Node gate deliberately exited with controlled denial and asserted 200 written / 0 independently verified for each level, zero unverified approval claims and at least 1,009 blockers. The artifact was uploaded. This is a successful denial check, not a release pass. |
| [Go-live documentary QC — 46336907336](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46336907336) | **1/1 job successful; 79/80 steps successful; 1 conditional step skipped** | The step “Explicitly enforce ALL evidence if release candidate manually checked” was skipped because no approved release candidate exists. Logs report 0/1,000 source-reviewed, 0/1,000 both-voice listening, production confirmed false; no real George/Emma listening, browser/mobile, physical iPhone Safari, measured hosting, preservation attestation or release candidate. Synthetic negative tests passed, including 171/171 and 134/134 mutation suites. The production-asset comparison reported no protected-asset drift. |

The go-live job's synthetic GitHub Pages threshold checks are **guard tests**, not live measurements: the log still says actual hosting evidence is absent. Likewise, the production-asset comparison is automated branch-diff evidence, not the required final human preservation attestation.

**Exact-head limitation:** for report commit `b5f1711f64e1fb928f4265eb42b0534deb113454`, the combined commit-status endpoint returned an empty status list and the available workflow-run retrieval endpoint returned an empty list. The latter explicitly filters to pull-request-triggered runs and does not expose push-triggered runs. No exact-head run ID, job conclusion or log could therefore be verified for that commit. This is an observability limitation, not a pass or failure. The subsequent author-side evidence-index update is commit `a9e69059ae3e1bd854f1d47df0b37114820c069f`; it has not been represented as CI-verified. The latest verified CI baseline remains the older SHA above.

The author-side evidence index now contains **41 notes**. Independent word-review receipts remain 0; George/Emma listening receipts remain 0; browser checks remain 0; physical iPhone Safari, measured hosting, protected-production attestation and production deployment fields remain null. The five-level mechanical inventory remains 200 written / 200 pending / 0 independently approved per level, with 1,000 editorial holds.

The working branch head before this report append was `a9e69059ae3e1bd854f1d47df0b37114820c069f`. Production `main` remains `dca0db7aa30118ecc18350db8dc406e6cac91554`; no production file, merge, publication or deployment was changed.

**Decision remains: STAGING ONLY — DO NOT MERGE, PUBLISH OR DEPLOY.**


---

## C1 exact-sense research and exact-head Actions verification — 2026-11-30

### New source research (author-side only)

Added [C1 tenth four-word Oxford topic-level triage](CEFR-1000-EVIDENCE-2026-11-30-C1-TENTH-4-OXFORD-TOPIC-C2-CONFLICTS.md), commit `4d4289b193393857cb4b8b17ee3124f8040603a2`. This adds four author-side observations, taking the previously reported 41-note set to 42. It does not create any independent receipt or alter the frozen shortlist/review-task blobs.

- `abstruse` (C1-0996): Oxford OALD supports the adjective sense “difficult to understand”; the exact inspected entry showed no CEFR word-list marker. C1 remains unsubstantiated.
- `acrimonious` (C1-0997): Oxford OALD and Cambridge support the bitter-anger/dispute sense; Oxford's Feelings topic list tags the exact adjective C2, conflicting with provisional C1.
- `adulation` (C1-0998): Oxford supports the uncountable noun sense “great praise”; no CEFR label was visible for the noun. The related adjective `adulatory` has an Oxford 5000 C1 label, but this cannot be transferred across headword/POS; its topic listing also carries C2.
- `affable` (C1-0999): Oxford and Cambridge support the friendly/easy-to-talk-to adjective sense; Oxford's Personal qualities topic list tags the exact adjective C2, conflicting with provisional C1.

Oxford source URLs, observation date (2026-11-30), search-index provenance, direct-fetch limitations, Burmese gloss observations and original-example grammar notes are recorded in the linked research note. No shortlist field, task status or approval flag was changed. All four entries remain held.

### Completed GitHub Actions for the research-note commit

All four runs below checked out exact head `4d4289b193393857cb4b8b17ee3124f8040603a2` on `refs/heads/cefr-5000-bilingual-qa-staging` and completed on 2026-11-30:

| Workflow / run | Actual result | Job/log evidence |
|---|---|---|
| [Five-level structural QA — 46359542992](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46359542992) | **7/7 jobs successful** | Separate A1, A2, B1, B2 and C1 logs each report `provisional_written=200`, `review_tasks=200`, `independently_verified=0`, `release=BLOCKED`, `STRUCTURAL_ONLY_NOT_APPROVAL`. The intake adversarial suites ran 18 + 15 tests; the release-veto suite ran 13 tests. |
| [Cross-level / adversarial structural QA — 46359543007](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46359543007) | **14/14 jobs successful** | Five level-specific structural jobs, five cross-level jobs, corrupted-data rejection, approved-manifest denial, unverified-release assertion and adversarial release/audio checks all completed successfully. Logs reject author self-review/self-listening, generation provenance used as listening, AI reviewer identities, stale example signoff, pending/conflicting CEFR evidence, generic list references, wrong spoken text/voice and invalid audio signatures. |
| [Independent evidence gate — 46359543008](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46359543008) | **1/1 job successful** | The job asserts authenticated independent evidence is still missing. It confirms 200 written / 0 independently verified per level and a controlled release denial. This is a successful denial check, not approval. |
| [Go-live documentary QC — 46359543048](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46359543048) | **1/1 job successful; 79/80 steps successful; 1 conditional step skipped** | Logs report source-reviewed **0/1,000**, George/Emma both-voice listening **0/1,000**, and actual production confirmed **false**. Missing: approved manifest/reviews, real listening receipts, matched desktop/mobile browser regression, physical iPhone Safari, measured Pages limits, final preservation/privacy evidence and formal release candidate. The “Explicitly enforce ALL evidence if release candidate manually checked” step was skipped because no approved release candidate exists. |

The go-live log's synthetic Pages threshold tests are guard tests, **not** measurements of the live site. The automated protected-asset diff passed, but that is not the required human preservation attestation. No run performed real audio listening, browser/mobile regression or physical iPhone testing.

### Current per-level state and release decision

| Level | First-pass written | Review tasks pending | Independently checked/approved | Editorial holds |
|---|---:|---:|---:|---:|
| A1 | 200 | 200 | 0 | 200 |
| A2 | 200 | 200 | 0 | 200 |
| B1 | 200 | 200 | 0 | 200 |
| B2 | 200 | 200 | 0 | 200 |
| C1 | 200 | 200 | 0 | 200 |
| **Total** | **1,000** | **1,000** | **0** | **1,000** |

All shortlist review flags remain false. Final George/Emma audio listening receipts: **0/1,000**. Browser/mobile regression receipts: **0**. Physical iPhone Safari evidence: **none**. Measured GitHub Pages hosting evidence: **none**. Production deployment confirmation: **false/absent**. Protected-production automated diff: passed; human 54-lesson / separate IELTS 1,000-word bank / established George-Emma audio / privacy preservation attestation: **absent**.

The production `main` ref was re-read as `dca0db7aa30118ecc18350db8dc406e6cac91554` and is unchanged. No merge, publication or deployment occurred. These Actions results validate the research-note commit above; they do not automatically validate a later report/documentation commit.

**Decision: BLOCKED_PENDING_INDEPENDENT_QC_DO_NOT_PUBLISH — STAGING ONLY.**


---

## Exact-head Actions follow-up for report commit 8975782f — 2026-11-30

The report/CI documentation commit `8975782f090761dbda105388ef4b4a010a4fa316` was checked by four staging-only Actions runs. Each run's `head_sha` was exactly this commit:

| Workflow / run | Actual conclusion | Decoded job/log evidence |
|---|---|---|
| [Five-level structural QA — 46360025351](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46360025351) | **7/7 jobs success** | A1, A2, B1, B2 and C1 each logged 200 provisional entries, 200 review tasks, 0 independently verified and `release=BLOCKED`. The intake suites and release-veto tests completed successfully. |
| [Staging structural and cross-level QA — 46360025775](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46360025775) | **14/14 jobs success** | All five structural and five cross-level jobs succeeded; corruption, audio/reviewer adversarial and release-denial jobs succeeded. Logs reject self-review, self-listening, AI identities, stale example signoff, mismatched CEFR evidence, generic list references, wrong spoken text/voice and invalid audio signatures. |
| [Independent evidence gate — 46360025363](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46360025363) | **1/1 job success** | Explicitly asserts authenticated evidence is missing; all five independent counts remain zero. This is a successful denial check. |
| [Go-live documentary QC — 46360025337](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46360025337) | **1/1 job success; 79/80 steps success; 1 conditional step skipped** | 0/1,000 source-reviewed, 0/1,000 George/Emma both-voice listening, actual production false. Missing independent manifest/reviews, browser/mobile, physical iPhone Safari, measured hosting, final preservation/privacy attestation and release candidate. The conditional full-evidence step was skipped because no approved release candidate exists. Protected-asset diff passed; this is not human preservation signoff. |

The go-live workflow's Pages-limit assertions are synthetic guard tests, not measurements of the live site. No real audio listening, browser/mobile regression, physical iPhone Safari test or deployment was performed.

### Additional source-note safeguard queued in this documentation update

A machine-readable four-entry C1 source packet and read-only audit are being added alongside this report. The audit binds each task/headword/POS to the frozen shortlist and source batch blob SHAs, checks the exact Oxford topic C2 conflict vs unsubstantiated C1 cases, separates secondary list claims from publisher evidence, rejects derivative POS transfer (`adulatory` → `adulation`), and requires every row to remain held with all review/approval flags false. A dedicated workflow step and synthetic mutation tests are included. The new audit has not yet been run on this commit; its result will be taken from the next exact-head Actions logs.

Per-level state remains 200 written / 200 pending / 0 independently approved / 200 editorial holds. George/Emma listening 0/1,000; browser/mobile receipts 0; physical iPhone evidence absent; measured Pages evidence absent; production confirmation false. Production `main` remains `dca0db7aa30118ecc18350db8dc406e6cac91554`.

**Decision: BLOCKED_PENDING_INDEPENDENT_QC_DO_NOT_PUBLISH — STAGING ONLY.**


---

## C1 source-packet audit repair and exact-head re-verification — 2026-11-30

### Failure found and repaired

The first commit adding the new machine-readable C1 packet/audit (`9ba9a09c7401c89cf719d49eff03917f4d37c6cf`) exposed a genuine implementation defect in the new audit: its Git-blob SHA helper encoded the header separator as the two characters `\\0` rather than the required NUL byte, and packet rows initially omitted their explicit held/unapproved flags. Consequently, the go-live documentary run [46360860617](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46360860617) failed, and five per-level adversarial regression jobs in [46360860550](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46360860550) failed at the new `test_current_packet_passes` case. This was a defect in the newly added audit, not evidence of a content or independent-review failure.

Repaired in commit `a29cec64a096cdeaf7c53856620691c52bb3168b`: corrected the Git blob header separator, added explicit `editorial_hold=true`, `independent_review_pending=true`, `independent_approval=false` on each research row, and made publisher exact-word C1 labels detectable by the audit. No shortlist/task/review flags were changed.

### Exact-head Actions after repair

All runs below checked out exact commit `a29cec64a096cdeaf7c53856620691c52bb3168b` on the staging branch:

| Run | Actual result | Evidence |
|---|---|---|
| [Staging structural/cross-level QA — 46361030888](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46361030888) | **14/14 jobs successful** | Five structural and five cross-level jobs, adversarial audio/reviewer checks, corrupted-data rejection, approved-manifest denial and unverified-release assertion all passed. Per-level logs report 200 written, 200 review tasks, 0 independently verified and BLOCKED. |
| [Provisional per-level QA — 46361030984](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46361030984) | **11/11 jobs successful** | A1–C1 provisional structural checks and adversarial regressions all passed; each level remains pending, with no independent approval. |
| [Go-live documentary QC — 46361030983](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46361030983) | **1/1 job successful; 80/81 steps successful; 1 conditional step skipped** | New step #6, “Audit C1 tenth four exact-sense and Oxford topic CEFR conflicts,” passed. It bound four records to exact held shortlist/tasks and source-batch blob SHAs, found two Oxford C2 conflicts and two unsubstantiated C1 placements, and retained 0 approvals. Its dedicated mutation suite passed all 10 tests. Go-live still reports 0/1,000 source-reviewed, 0/1,000 both-voice listened, production false and all real-world QA/hosting/preservation blockers. The conditional full-evidence step was skipped because no approved release candidate exists. |

The initial failing runs are retained as honest history; they are superseded by the repaired exact-head results above, not erased. The new source audit is documentary/structural only and does not validate the truth of publisher pages or provide a human review.

### Release status unchanged

| Level | Written | Pending tasks | Independently checked/approved | Editorial hold |
|---|---:|---:|---:|---:|
| A1 | 200 | 200 | 0 | 200 |
| A2 | 200 | 200 | 0 | 200 |
| B1 | 200 | 200 | 0 | 200 |
| B2 | 200 | 200 | 0 | 200 |
| C1 | 200 | 200 | 0 | 200 |
| **Total** | **1,000** | **1,000** | **0** | **1,000** |

George/Emma listening: 0/1,000. Browser/mobile receipts: 0. Physical iPhone Safari evidence: none. Measured GitHub Pages limits: none. Human production-asset/privacy preservation attestation: none. Production deployment: not confirmed. Automated protected-asset diff passed, but does not replace human attestation.

Production `main` remains `dca0db7aa30118ecc18350db8dc406e6cac91554`. No merge, publish or deployment occurred.

**Decision: BLOCKED_PENDING_INDEPENDENT_QC_DO_NOT_PUBLISH — STAGING ONLY.**


---

## C1 Cambridge exact-sense and level-conflict batch — 2026-11-30

Ten held C1 entries (tasks CEFR1000-C1-0801 through CEFR1000-C1-0810) now have a source-indexed author-side research packet and read-only audit. Research packet: [CEFR-1000-EVIDENCE-2026-11-30-C1-CAMBRIDGE-0801-0810-LEVEL-CONFLICTS.json](CEFR-1000-EVIDENCE-2026-11-30-C1-CAMBRIDGE-0801-0810-LEVEL-CONFLICTS.json); human-readable note: [CEFR-1000-EVIDENCE-2026-11-30-C1-CAMBRIDGE-0801-0810-LEVEL-CONFLICTS.md](CEFR-1000-EVIDENCE-2026-11-30-C1-CAMBRIDGE-0801-0810-LEVEL-CONFLICTS.md).

### Publisher evidence summary

| Task | Headword / POS | Cambridge exact-sense level | Research disposition |
|---|---|---:|---|
| C1-0801 | tribute / noun | C2 | Direct C1–C2 conflict |
| C1-0802 | trigger / verb | No word-level label visible | C1 unsubstantiated |
| C1-0803 | racism / noun | B2 | Direct C1–B2 conflict |
| C1-0804 | signature / noun | B1 | Direct C1–B1 conflict |
| C1-0805 | abortion / noun | C1 | Exact-sense C1 support found |
| C1-0806 | consistently / adverb | C2 | Direct C1–C2 conflict |
| C1-0807 | conversion / noun | C2 | Direct C1–C2 conflict |
| C1-0808 | copyright / noun | No word-level label visible | C1 unsubstantiated |
| C1-0809 | diverse / adjective | B2 | Direct C1–B2 conflict |
| C1-0810 | exclusively / adverb | C1 | Exact-sense C1 support found |

The Cambridge labels match the held senses for the entries marked with explicit levels. This yields **2/10 exact-sense C1 labels, 6 conflicted C1 headwords (3 C2, 2 B2, 1 B1), and 2 unlabelled exact senses**. Dictionary inclusion without an exact word-level label was not converted into a CEFR claim. The Cambridge Learner's Dictionary's overall B1–B2 coverage is not a per-lemma level.

The note also records Burmese gloss refinements for tribute, trigger, racism, signature, abortion, consistently, conversion, copyright, diverse and exclusively; it flags that the racism definition may be narrower than the publisher entry and that abortion has a separate specialised unintentional medical sense. Example grammar/collocation notes are included for all ten. These are editorial suggestions only.

### Audit and protection

- Added read-only audit: tools/audit_cefr1000_c1_cambridge_0801_0810.py.
- Added 14 adversarial tests: tests/test_cefr1000_c1_cambridge_0801_0810.py.
- Added the packet, audit and tests to the staging-only go-live QC workflow and added an explicit report-only audit/test step.
- The packet binds all ten rows to the frozen shortlist blob 475e68ae17ab97bd937e73e5ce4794e0dcd76551, review-task blob 77abf35146825f05e3e58cfdd7a73b3c7302c967, and source batch blob b04dd85db5cfae131c25aa4c73109778991b6fdc.
- No shortlist entry, review task, reviewer identity, review flag, approval flag, audio field, release manifest or production asset was changed.

The workflow wiring commit is 64a6503226257efe826a541c3f650e668db0ef3b. The audit was hardened to fail closed on malformed editorial-note objects in commit 6c82222e62f0cbcb7228e84be783608576d846a4; the corresponding adversarial test was added in commit 936c8e6e5a24a5bf0c453af45293a9f74fa72c8b. The current staging head before this report refresh is 936c8e6e5a24a5bf0c453af45293a9f74fa72c8b. Its exact-head Actions job conclusions/logs are not available through the push-run retrieval interface; combined commit status is empty and the PR-only run query returned no runs. No CI success is inferred from earlier commits.

### Release state unchanged

| Level | First-pass written | Review tasks pending | Independently checked/approved | Editorial holds |
|---|---:|---:|---:|---:|
| A1 | 200 | 200 | 0 | 200 |
| A2 | 200 | 200 | 0 | 200 |
| B1 | 200 | 200 | 0 | 200 |
| B2 | 200 | 200 | 0 | 200 |
| C1 | 200 | 200 | 0 | 200 |
| **Total** | **1,000** | **1,000** | **0** | **1,000** |

George/Emma final listening remains 0/1,000. Browser/mobile receipts remain 0; physical iPhone Safari evidence is absent; measured Pages hosting evidence is absent; human preservation/privacy attestation is absent; production deployment is not confirmed. Production main remains dca0db7aa30118ecc18350db8dc406e6cac91554. No merge, publication or deployment occurred.

**Decision: BLOCKED_PENDING_INDEPENDENT_QC_DO_NOT_PUBLISH — STAGING ONLY.**


---

## A1 phone-to-shoe publisher crosswalk and exact-head verification — 2026-11-30

Added author-side research note [CEFR-1000-EVIDENCE-2026-11-30-A1-PHONE-TO-SHOE-EXACT-SENSE-AND-MYANMAR-TRIAGE.md](CEFR-1000-EVIDENCE-2026-11-30-A1-PHONE-TO-SHOE-EXACT-SENSE-AND-MYANMAR-TRIAGE.md) in commit `2a9a012c7289e9a9ab7e0b00467972faea575fda`. It covers the previously unreferenced held tasks A1-0156–A1-0163: **phone, computer, picture, bag, money, key, shirt, shoe**.

### Evidence and editorial findings

- Cambridge-owned dictionary extracts retrieved on 2026-11-30 provide A1 labels for the selected ordinary noun senses. The note retains each page URL and distinguishes the selected sense from polysemous alternatives.
- The Oxford 3000 by CEFR level PDF was opened directly on 2026-11-30. All eight headword/POS entries occur in its A1 section: bag (line 58), computer (167), key (423), money (496), phone (597), picture (602), shirt (696), shoe (697). This is word/POS list evidence, not a separate exact-sense CEFR judgment.
- Important cross-level safeguards recorded: Cambridge labels the selected picture representation noun A1 but its film sense B1 and screen/figurative senses B2; it labels the lock sense of key A1 but the keyboard-part noun and “important” adjective B2. Oxford's combined `key n., adj.` A1 list entry must not be used to claim that the adjective is A1.
- The note checks Myanmar gloss scope (`picture` is broader than `ဓာတ်ပုံ`; `key` is `သော့`, not figurative `သော့ချက်`; `shirt` is more precise as `ရှပ်အင်္ကျီ` than generic `အင်္ကျီ`) and countability/collocation. It records original-example grammar and a more natural singular-shoe example suggestion without changing the frozen shortlist.
- This is author-side source triage only. No shortlist field, task receipt, review flag, reviewer identity, approval, audio, release manifest or production asset was changed. All eight remain held and independently unapproved.

### Exact-head Actions evidence for research commit `2a9a012c7289e9a9ab7e0b00467972faea575fda`

All listed runs checked out the exact research-note commit on `cefr-5000-bilingual-qa-staging`:

| Workflow / run | Actual conclusion | Decoded job/log evidence |
|---|---|---|
| [Five-level structural QA — 46365237505](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46365237505) | **7/7 jobs successful** | A1, A2, B1, B2 and C1 job logs each report 200 provisional entries, 200 review tasks, 0 independently verified, `release=BLOCKED`. Intake and release-veto jobs also succeeded. |
| [Staging structural QA — 46365237485](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46365237485) | **14/14 jobs successful** | Five per-level integrity checks, five Node cross-level/task-ID checks, corrupted-data rejection, adversarial audio checks and release-denial checks all completed successfully. |
| [Independent evidence gate — 46365237514](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46365237514) | **1/1 job successful** | Actual Node release gate returned controlled denial; log asserts 200 written per level and 0 independently verified per level. |
| [Go-live documentary QC — 46365237532](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46365237532) | **1/1 job successful; 81/82 steps successful; 1 conditional step skipped** | Evidence-note validator accepted **74 author-side notes / 405 canonical task IDs**, with observation dates, source URLs, provenance SHAs and explicit non-independent scope. The full-evidence step was skipped because no approved release candidate exists. The report-only gate logged 0/1,000 source-reviewed, 0/1,000 both-voice listening and actual production false. |

The go-live log's Pages size/bandwidth/deployment-time/build-frequency assertions are **synthetic guard checks**, not measured live-site hosting evidence. The protected-production diff passed, but that is not a human preservation attestation.

### Current exact inventory and external blockers

| Level | Written | Unique headwords | Editorial holds | Pending tasks | Independently checked / approved |
|---|---:|---:|---:|---:|---:|
| A1 | 200 | 200 | 200 | 200 | **0** |
| A2 | 200 | 200 | 200 | 200 | **0** |
| B1 | 200 | 200 | 200 | 200 | **0** |
| B2 | 200 | 200 | 200 | 200 | **0** |
| C1 | 200 | 200 | 200 | 200 | **0** |
| **Total** | **1,000** | **1,000** | **1,000** | **1,000** | **0** |

- Independent English, Myanmar, original-example and exact-sense CEFR approvals: **0/1,000**.
- Final George/Emma audio listening receipts: **0/1,000**; no real two-voice listening signoff.
- Matched desktop/mobile browser regression receipts: **0**.
- Physical iPhone Safari evidence: **absent**.
- Measured GitHub Pages hosting evidence: **absent**.
- Human preservation/privacy attestation for the 54 lessons, separate IELTS 1,000-word bank and established George/Emma production audio: **absent**. The automated protected-asset diff alone does not satisfy this gate.
- Confirmed production deployment: **false / not evidenced**.

Production `main` remains `dca0db7aa30118ecc18350db8dc406e6cac91554`. No merge, publish, main-branch change or deployment occurred.

**Decision: BLOCKED_PENDING_INDEPENDENT_QC_DO_NOT_PUBLISH — STAGING ONLY.**


---

## A1 bed-to-ear publisher crosswalk and exact-sense triage — 2026-11-30

Added author-side research note [CEFR-1000-EVIDENCE-2026-11-30-A1-BED-TO-EAR-EXACT-SENSE-AND-MYANMAR-TRIAGE.md](CEFR-1000-EVIDENCE-2026-11-30-A1-BED-TO-EAR-EXACT-SENSE-AND-MYANMAR-TRIAGE.md) in commit `96be7c2075cc36be31c21bcc4d1a18accef1b5e2`. It covers the next ten held tasks A1-0164–A1-0173: **bed, room, kitchen, bathroom, clock, desk, head, hand, eye, ear**.

### Publisher evidence and sense boundaries

- Cambridge Dictionary publisher extracts retrieved on 2026-11-30 show A1 labels for the selected ordinary noun senses: bed/furniture, room/building, kitchen/food-preparation room, bathroom, clock/time device, desk/table, head/body, hand/body part, eye/body part and ear/body part. Source URLs and exact task IDs are retained in the research note.
- The Oxford 3000 by CEFR level PDF was opened directly on 2026-11-30. All ten headword/POS entries occur in its A1 section: bathroom (line 64), bed (70), clock (153), desk (202), ear (230), eye (268), hand (352), head (361), kitchen (426), room (667). This is word/POS list evidence, not a separate sense-level CEFR approval.
- Material cross-level/sense warnings: Cambridge marks the uncountable SPACE sense of **room** B1; the MIND sense of **head** B1 and a TOP PART sense C2; the phrase **make the bed** B2; and **bathroom** has UK/US differences. The entries for **hand**, **eye** and **ear** also contain clock/card, plant/needle-hole, and plant-part senses respectively. The note prevents these labels or meanings from being transferred to the selected A1 body/furniture/place senses.
- Myanmar and usage refinements: prefer **မီးဖိုချောင်** over **မီးဖိုခန်း** for everyday “kitchen”; gloss **bathroom** as **ရေချိုးခန်း (အိမ်သာပါဝင်နိုင်သည်)** rather than implying a toilet is always present; and consider replacing the awkwardly pragmatic example “She has a small ear” with “My ear hurts.” The other frozen examples are grammatical and broadly natural.
- Cambridge search-indexed extracts are evidence leads; direct Cambridge page opens returned HTTP 403 in this session. The note records this limitation and does not claim independent human reopening or signoff.

### Frozen inventory and review status

The shortlist and independent-review task JSON were fetched and parsed again after the research-note commit. The blob SHAs remain shortlist `475e68ae17ab97bd937e73e5ce4794e0dcd76551` and tasks `77abf35146825f05e3e58cfdd7a73b3c7302c967`. Exact validation:

| Level | Written | Unique headwords / word-POS | Duplicate headwords | Editorial holds | Pending tasks | Independently checked / approved |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 200 / 200 | 0 | 200 | 200 | **0** |
| A2 | 200 | 200 / 200 | 0 | 200 | 200 | **0** |
| B1 | 200 | 200 / 200 | 0 | 200 | 200 | **0** |
| B2 | 200 | 200 / 200 | 0 | 200 | 200 | **0** |
| C1 | 200 | 200 / 200 | 0 | 200 | 200 | **0** |
| **Total** | **1,000** | **1,000 / 1,000** | **0** | **1,000** | **1,000** | **0** |

There are no cross-level duplicate headwords in the parsed 1,000-entry shortlist. All 1,000 task receipts remain pending; all English, Myanmar, example and level review flags remain false. No shortlist, task, reviewer, receipt, approval, audio, manifest or production field was changed.

### Exact-head CI visibility

The research-note commit is `96be7c2075cc36be31c21bcc4d1a18accef1b5e2`. Its combined-status query returned no status checks, and the commit-workflow-run endpoint returned no runs. That run endpoint is documented as PR-triggered only; therefore these results do **not** prove that push-triggered workflows did or did not run. No Actions pass is claimed for this commit. The report refresh is being restored with the full prior report preserved and this section appended; its resulting checks must be inspected separately.

### Release blockers remain unchanged

- Independent English, fluent Myanmar, original-example and source-backed exact-sense CEFR review: **0/1,000**.
- Final George/Emma headword/example audio actually listened to and signed off: **0/1,000**.
- Matched browser/mobile regression: **0 receipts**.
- Physical iPhone Safari review: **no evidence**.
- Measured GitHub Pages hosting/build-limit evidence: **absent**; automated synthetic threshold checks are not live measurements.
- Human preservation/privacy attestation for 54 lessons, the separate IELTS 1,000-word bank and established George/Emma production audio: **absent**.
- Confirmed production deployment: **not evidenced**.

Production `main` remains `dca0db7aa30118ecc18350db8dc406e6cac91554`. No merge, main-branch edit, publication or deployment occurred.

**Decision remains: BLOCKED_PENDING_INDEPENDENT_QC_DO_NOT_PUBLISH — STAGING ONLY.**


---

## A1 nose-to-dog publisher crosswalk and exact-sense triage — 2026-11-30

Added author-side research note [CEFR-1000-EVIDENCE-2026-11-30-A1-NOSE-TO-DOG-EXACT-SENSE-AND-MYANMAR-TRIAGE.md](CEFR-1000-EVIDENCE-2026-11-30-A1-NOSE-TO-DOG-EXACT-SENSE-AND-MYANMAR-TRIAGE.md) at commit `9025db5be595d8bcbdd08f0d582f5a4e507d17c8`, then indexed its dated provenance in `draft/CEFR-1000-RELEASE-EVIDENCE.json` at commit `3a149281f7878fabaf9c1900713c1a66d929406d`.

The packet covers held tasks `CEFR1000-A1-0174`–`CEFR1000-A1-0180`: **nose, mouth, face, hair, foot, cat, dog**. It records Cambridge publisher-owned search-indexed exact-sense A1 leads for the selected everyday noun senses, plus Oxford University Press's official Oxford 3000 by CEFR level A1 word/POS entries. The Oxford PDF was directly opened on 2026-11-30 and the relevant lines checked: nose 539, mouth 504, face 269, hair 350, foot 308, cat 132, dog 217. Cambridge direct page opens returned HTTP 403; its indexed extracts are therefore retained as research leads, not direct-page inspection or independent approval.

Important sense and CEFR boundaries recorded:
- **mouth:** the body-part sense is A1; Cambridge labels the opening of a cave, container or river mouth C1.
- **face:** the head/front noun sense is A1; the separate “make a face” expression is B1.
- **hair:** head-hair mass is A1; an individual strand (“a hair”) is B2 in Cambridge Learner's Dictionary.
- **foot:** body-part sense A1; measurement sense B1, bottom/end sense C1, and “on foot” A2.
- **nose:** body-part sense A1; wine-aroma and vehicle-front senses are distinct.
- **cat / dog:** selected animal nouns are A1; cat-family/initialism and dog verb/slang senses must not inherit that label.

Myanmar and example triage: retain `နှာခေါင်း`, `ပါးစပ်`, `မျက်နှာ`, `ဆံပင်`, `ကြောင်`, `ခွေး`; for **foot**, prefer the narrower `ခြေဖဝါး (ခြေထောက်အောက်ဆုံးပိုင်း)` over an unqualified `ခြေထောက်`. The current examples are grammatical and broadly natural. For **hair**, the definition should describe the mass of head hair, not blur the A1 mass noun with the B2 countable single-strand sense; “Her hair is long” correctly uses uncountable singular agreement.

The packet found no named-entity reason to retier these selected common-noun senses. A historical WordNet audit was not performed and WordNet membership is not treated as CEFR evidence. The shortlist and review-task JSON were not changed; no reviewer identity, receipt, approval, source-review flag, pronunciation flag, audio, or release manifest was created or changed.

### Exact inventory refresh after the research

Both frozen JSON files were fetched and parsed in full after the research:
- Shortlist blob remains `475e68ae17ab97bd937e73e5ce4794e0dcd76551`.
- Independent-review task blob remains `77abf35146825f05e3e58cfdd7a73b3c7302c967`.
- Release-evidence register blob after provenance indexing: `e56dfb9ab16f675dba92fc6e1ebf0f0733c0b44e`; author-side `notes` count is 42. Every independent receipt array remains empty.

| Level | Written | Unique headwords | Unique word/POS | Editorial holds | Pending tasks | Independently checked / approved |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 200 | 200 | 200 | 200 | **0** |
| A2 | 200 | 200 | 200 | 200 | 200 | **0** |
| B1 | 200 | 200 | 200 | 200 | 200 | **0** |
| B2 | 200 | 200 | 200 | 200 | 200 | **0** |
| C1 | 200 | 200 | 200 | 200 | 200 | **0** |
| **Total** | **1,000** | **1,000** | **1,000** | **1,000** | **1,000** | **0** |

All 200 entries at every level still have all five editorial review flags false. The independent review tasks remain pending. No self-evaluation was converted into a reviewed or approved status.

### Release evidence remains fail-closed

- Independent English, fluent Myanmar, original-example and source-backed exact-sense CEFR signoffs: **0/1,000**.
- Final approved-manifest George/Emma audio listening receipts: **0/1,000**.
- Matched desktop/mobile browser regression receipts: **0**.
- Physical iPhone Safari evidence: **absent**.
- Measured GitHub Pages hosting evidence: **absent**; automated threshold/adversarial checks are not live measurements.
- Human preservation/privacy attestation for 54 lessons, the separate IELTS 1,000-word bank and established George/Emma production audio: **absent**.
- Approved release manifest / dataset SHA-256: **not present / null**.
- Confirmed production deployment: **null / not evidenced**.

The evidence register status remains `BLOCKED_PENDING_INDEPENDENT_QC_DO_NOT_PUBLISH`. This report update is staging documentation only. Its exact-head Actions conclusions must be inspected before any CI claim; no workflow success is inferred from previous commits.

Production `main` has not been changed. No merge, publication or deployment occurred.

**Decision: STAGING ONLY — DO NOT MERGE, PUBLISH OR DEPLOY.**


## Exact-head workflow visibility and production-branch comparison — 2026-11-30

For the report commit `3d4fca7f1d053855a5097aeaab4f470a691a7dd8`:
- GitHub combined commit status returned **no status records**.
- The connected workflow-run lookup returned **no PR-triggered runs**. That endpoint is PR-only; it does not expose the push-triggered runs configured for this staging branch.
- The workflow definitions were fetched and inspected at this branch: `.github/workflows/cefr-1000-five-level-structural-qa.yml` (blob `d14f3251dc88565e598091da298a825b5b73f3ec`), `.github/workflows/cefr-1000-independent-evidence-gate.yml` (blob `2fcb53005979d862494b197dc04c2dc35f4c4e93`), and `.github/workflows/cefr-1000-go-live-qc-gate.yml` (blob `d8fd392319e618696a33d08582a756b5c6024961`). The five-level workflow uses an A1/A2/B1/B2/C1 matrix and watches dated staging reports; the independent gate watches the same report path and asserts 200 written / 0 independently verified per level; the go-live workflow watches both the release-evidence register and dated staging reports.
- These workflow path filters establish that the report/evidence changes are configured to trigger the relevant push workflows. They do **not** prove that a run completed. No run IDs, job conclusions or logs for the push event on `3d4fca7f1d053855a5097aeaab4f470a691a7dd8` are available through the connected run lookup in this session. **No CI pass is claimed for that commit.** Earlier successful run IDs remain historical baseline evidence only.

The default-branch commit was fetched and confirmed as `dca0db7aa30118ecc18350db8dc406e6cac91554`. A GitHub compare of `main` against `cefr-5000-bilingual-qa-staging` reported the staging branch **2,875 commits ahead and 0 behind**, with the merge base equal to the unchanged main SHA. This is branch divergence metadata, not authorization to merge. The commits created in this run touched only the new research note, the author-side release-evidence notes array, and this staging report; no production file was written.

The current release status remains `BLOCKED_PENDING_INDEPENDENT_QC_DO_NOT_PUBLISH`. The final report append is itself staging documentation; its push-triggered workflow conclusions cannot be assumed and must be obtained from an Actions run/job listing before any CI pass is stated.


## Rechecked Actions baseline logs — exact commit d45b0ff243e94b975efcc815eb5db21f2ee7694a

After the source update, the latest previously recorded Actions baseline was reopened at job and decoded-log level. The logs themselves confirm that all four runs checked out exactly `d45b0ff243e94b975efcc815eb5db21f2ee7694a` on `cefr-5000-bilingual-qa-staging`; this is a historical baseline commit, **not** the current report head.

| Workflow | Run ID | Job conclusions | Verified details |
|---|---:|---|---|
| Five-level structural QA | [46365782149](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46365782149) | **7/7 success** | A1 job `141671038952`, A2 `141671039140`, B1 `141671039017`, B2 `141671038540`, C1 `141671039090`, intake `141671038884`, and controlled staging denial `141671038973` all completed successfully. Each level log states 200 provisional entries, 200 review tasks, 0 independently verified, release BLOCKED, structural-only/not approval. |
| Staging structural QA | [46365782121](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46365782121) | **14/14 success** | All five per-level structural jobs, five cross-level/task-ID jobs, corrupted-data rejection, audio adversarial checks and release denial completed successfully. The A1 cross-level log again reports 200 / 200 / 0. Corrupted-data tests rejected missing entries, cross-level duplicates, fabricated approvals/reviewers, wrong provenance, task relabelling, changed shortlist SHA, missing Myanmar/English/example, unverified CEFR URLs, fake signed review and swapped review payloads. |
| Independent evidence gate | [46365782117](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46365782117) | **1/1 success** | Job `141671038171` verified a controlled denial; it did not approve the release. |
| Go-live documentary QC | [46365782179](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46365782179) | **1/1 job success; 81/82 steps success; 1 conditional step skipped** | Job `141671038518` skipped only “Explicitly enforce ALL evidence if release candidate manually checked” because no approved release candidate existed. It validated 74 author-side notes / 405 canonical task IDs and logged 0/1,000 source-reviewed, 0/1,000 both-voice listening, production confirmed false. |

The go-live log's explicit blockers were: no independently approved 1,000-entry manifest; 0/1,000 independent word-review packets; incomplete per-level stage signoffs; no real George/Emma listening receipts; matched desktop/mobile Chromium and WebKit evidence missing; physical iPhone Safari/British-audio evidence missing; measured GitHub Pages hosting evidence missing; final 54-lesson/IELTS/audio/privacy preservation evidence missing; and no formal release approval. The protected-production step passed and logged that the existing production assets were untouched. This automated diff is not a human preservation/privacy attestation.

The adversarial audio/release job in run 46365782121 rejected synthetic/forged cases for wrong-commit deployment, missing live URL, changed 54-lesson hash, privacy bound to another commit, wrong-manifest browser evidence, mobile evidence for another manifest, simulator-as-physical-iPhone evidence, Pages size/artifact/bandwidth/build-rate/deployment-time violations, author self-review/self-listening, generation provenance presented as listening, AI reviewer identity, stale content hashes, pending/conflicting CEFR signoff, generic source lists without exact headword excerpts, wrong spoken headword, and duplicate/mismatched George/Emma audio.

These successful jobs demonstrate that the staging structural and fail-closed denial checks worked at that **older exact commit**. They do not establish that the new nose-to-dog research/report commits passed CI, and they do not satisfy human review, listening, physical-device, hosting measurement, preservation, or production gates. The final report head's own combined status and PR-only run lookup remain empty; no push-run success is inferred.


---

## A1 bird-to-chicken publisher crosswalk and level-conflict triage — 2026-11-30

Added author-side research note `draft/CEFR-1000-EVIDENCE-2026-11-30-A1-BIRD-TO-CHICKEN-EXACT-SENSE-AND-LEVEL-CONFLICT-TRIAGE.md` in commit `f956514b782312855c85518ab5697860b51bc726`; indexed the provenance note in `draft/CEFR-1000-RELEASE-EVIDENCE.json` at commit `491ab5371d562bb49e878b2c6ee4baaec49b6577`. The release-evidence register now has 43 author-side notes. Its independent-review, audio, browser, physical-device, hosting, preservation and deployment receipt fields remain empty/null.

The packet covers held tasks `CEFR1000-A1-0181`–`CEFR1000-A1-0190`: **bird, fish, horse, cow, rabbit, rice, bread, egg, milk, chicken**. It records Cambridge Learner's Dictionary publisher search-indexed exact-sense CEFR labels observed on 2026-11-30 and a directly opened Oxford University Press Oxford 3000 by CEFR level PDF. Cambridge A1 labels were found for bird, fish, horse, cow, rice, bread, the food sense of egg, and milk. Cambridge labels the selected rabbit animal noun A2 and chicken bird/meat nouns A2. The Oxford A1 list includes bird (line 86), bread (104), chicken (143), cow (179), egg (235), fish (299), horse (380), milk (487), and rice (661). The PDF text search did not find rabbit; that non-match is not evidence for any alternative level. The Oxford Advanced Learner's Dictionary chicken entry has Birds a1 / Food a1 topic labels, which are not treated as a direct CEFR badge.

**Material CEFR discrepancies:** rabbit is provisionally placed at A1 but Cambridge explicitly labels the selected animal noun A2; chicken is Cambridge A2 versus Oxford 3000 A1. Both remain on editorial hold for independent source reconciliation. No automatic retiering was made. The egg food sense is A1 in Cambridge, while its separate embryo/biological sense is B2; the senses must not be merged.

Myanmar/editorial triage: distinguish **နွားမ** (the sex-specific cow sense) from generic **နွား**; distinguish **ဆန်** (uncooked rice grains) from **ထမင်း** (cooked rice); specify **ကြက်ဥ (အစားအစာအဖြစ်)** for the selected egg-food sense; and keep **ကြက်** (bird) separate from **ကြက်သား** (meat). Other selected glosses are broadly accurate. The ten frozen examples are grammatical and natural; “The fish swims in the river” correctly uses singular agreement, and the mass nouns rice, bread and milk correctly appear without articles. The note also proposes modest definition refinements for bird, fish, horse, cow and rabbit.

The Cambridge evidence is from publisher-owned search-indexed extracts; the note does not claim that every full Cambridge page was directly fetched. The Oxford CEFR PDF was opened directly and the listed A1 lines checked. No independent human reviewer participated. No historical WordNet audit or comprehensive named-entity audit was performed; no WordNet membership is used as CEFR evidence.

### Exact inventory recheck after the research

The frozen shortlist and independent-review tasks were fetched and parsed in full after the research and evidence-register updates. Their blob SHAs remain shortlist `475e68ae17ab97bd937e73e5ce4794e0dcd76551` and tasks `77abf35146825f05e3e58cfdd7a73b3c7302c967`. The counts are:

| Level | Written | Unique headwords | Unique word/POS | Editorial holds | Pending review tasks | Independently approved |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 200 | 200 | 200 | 200 | 0 |
| A2 | 200 | 200 | 200 | 200 | 200 | 0 |
| B1 | 200 | 200 | 200 | 200 | 200 | 0 |
| B2 | 200 | 200 | 200 | 200 | 200 | 0 |
| C1 | 200 | 200 | 200 | 200 | 200 | 0 |
| **Total** | **1000** | **1000** | **1000** | **1000** | **1000** | **0** |

No shortlist or review-task fields were modified. All five editorial review flags remain false for every entry; no self-evaluation was converted into a human review receipt or approval.

### Release blockers remain unchanged

- Independent English, fluent Myanmar, original-example and source-backed exact-sense CEFR review: **0/1,000**.
- Final British George/Emma headword and example audio actually listened to and signed off: **0/1,000**.
- Matched desktop/mobile browser regression: **0 receipts**.
- Physical iPhone Safari evidence: **absent**.
- Measured GitHub Pages hosting/build-limit evidence: **absent**; synthetic threshold checks are not live measurements.
- Human preservation/privacy attestation for 54 lessons, the separate IELTS 1,000-word bank and established George/Emma production audio: **absent**.
- Approved release manifest and confirmed production deployment: **not evidenced**.

Production `main` remains `dca0db7aa30118ecc18350db8dc406e6cac91554`. The staging branch comparison remains 2,877 commits ahead and 0 behind; this is not merge authorization. No merge, main edit, publication or deployment occurred. The exact-head Actions conclusions for the report commit must be fetched separately; no CI pass is inferred from historical runs.

**Decision: `BLOCKED_PENDING_INDEPENDENT_QC_DO_NOT_PUBLISH` — STAGING ONLY.**


---

## Exact-head Actions visibility after A1 bird-to-chicken report — 2026-11-30

For report commit `944ed7197201cc7e5ba7716b8fa24cc268398b6d`, the connected GitHub combined-status query returned **zero status records**, and the available commit-workflow-run lookup returned **zero PR-triggered runs**. The workflow-run lookup is explicitly PR-triggered-only; it does not enumerate the push-triggered runs configured for this branch. The GitHub Actions page could not be retrieved through the available web interface in this session. Therefore the actual push-run IDs, job conclusions and logs for this report commit are **not available here**, and no CI pass is claimed for it. This is an evidence-visibility limitation, not proof that the workflows failed or did not run.

The relevant workflow definitions remain configured for pushes to `cefr-5000-bilingual-qa-staging` and include the A1–C1 structural matrix, controlled independent-evidence denial, and go-live evidence QC path filters. Configuration is not a completed run. Historical successful run IDs listed above remain tied to their exact historical commits only.

No workflow was rerun, no branch protection setting was changed, and no production setting or branch was touched. The final report append itself will create another staging commit; until exact-head run IDs, job conclusions and decoded logs are available for that new commit, it must also be treated as **CI NOT VERIFIED**.


---

## A1 banana-to-speak exact-sense and publisher crosswalk — 2026-11-30

Added author-side research packet `draft/CEFR-1000-EVIDENCE-2026-11-30-A1-BANANA-TO-SPEAK-EXACT-SENSE-AND-MYANMAR-TRIAGE.md` in commit `51c93e5def433d89faa0e77802c67fe90265224a`, then indexed its provenance in `draft/CEFR-1000-RELEASE-EVIDENCE.json` at commit `8640811fd077c90d98b27b1a5764c936f9cf4bda`. The author-side notes array now contains **44** notes. All independent-review, audio, browser, physical-device, hosting, preservation and deployment receipt arrays remain empty.

The packet covers held tasks `CEFR1000-A1-0191`–`CEFR1000-A1-0200`: **banana, potato, soup, walk, run, sit, stand, sleep, wake, speak**. Cambridge publisher extracts observed 2026-11-30 label the selected banana/potato/soup noun senses A1 and the selected walk/run/sit/sleep/wake/speak verb senses A1. Cambridge labels the selected upright-body **stand** verb A2. Oxford's official Oxford 3000 PDF was directly opened and searched on 2026-11-30: banana noun A1 (line 223), potato noun A1 (2032), soup noun A1 (2527), run verb A1/noun A2 (2306), sit verb A1 (2461), sleep verb A1/noun A2 (2475), speak verb A1 (2532), stand verb A1/noun B2 (2564), wake verb A1 (2923), and walk verb/noun A1 (2924).

**Material discrepancy:** the provisional A1 **stand** verb is Cambridge A2 versus Oxford 3000 A1. Cambridge labels the selected body-position sense directly; Oxford records word/POS rather than a detailed sense split. This remains unresolved and held; no automatic retiering was made. The run/sleep/walk noun-level differences are not transferred to the selected verb entries.

Myanmar triage found the ten current glosses broadly accurate: ငှက်ပျောသီး, အာလူး, ဟင်းချို/စွပ်ပြုတ်, လမ်းလျှောက်သည်, ပြေးသည်, ထိုင်သည်, မတ်တတ်ရပ်သည်, အိပ်သည်, အိပ်ရာနိုးသည်, စကားပြောသည်. The ten current examples are grammatical and broadly natural. “I sleep eight hours” is grammatical; “I sleep for eight hours each night” is a fuller optional alternative. “I wake at seven” is idiomatic British English. These are author-side suggestions only, not review receipts.

The note records exact Cambridge and Oxford URLs, observation date, task IDs, source indices and shortlist/task/starter blob provenance. Princeton WordNet documentation says the project is no longer developed and that its lexical database represents distinct meanings in separate synsets; this reinforces sense separation for polysemous verbs such as run, stand, sleep, wake, walk and speak. A per-lemma WordNet 3.1 audit was **not** performed and WordNet is not CEFR evidence. No comprehensive named-entity audit is claimed.

### Exact inventory and release status

The frozen shortlist and task JSON remain unchanged: shortlist blob `475e68ae17ab97bd937e73e5ce4794e0dcd76551`; task blob `77abf35146825f05e3e58cfdd7a73b3c7302c967`. The inventory remains 200 written / 200 unique / 200 holds / 200 pending tasks / 0 independently approved at each of A1, A2, B1, B2 and C1. Total: 1,000 written, 1,000 holds, 1,000 pending, 0 independently approved. All English, Myanmar, example, CEFR and pronunciation review flags remain false.

### Actual Actions baseline for the preceding branch head

Before the research-note and register commits, branch head `88cd1664d91dbf8970df7ad3698406d8ab2265e0` had these push-triggered runs, fetched from the repository Actions API and inspected at job and decoded-log level:

| Workflow | Run | Actual result |
|---|---:|---|
| Five-level structural QA | [46404433989](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46404433989) | 7/7 jobs successful. A1, A2, B1, B2 and C1 each logged 200 provisional, 200 review tasks, 0 independently verified, BLOCKED; intake/adversarial and release-veto jobs passed. |
| Staging structural QA | [46404433827](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46404433827) | 14/14 jobs successful, including five per-level integrity and five cross-level jobs, corruption rejection, audio adversarial checks and controlled release denial. |
| Independent evidence gate | [46404433857](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46404433857) | 1/1 job successful by verifying the expected controlled denial: 1,000 provisional, 0 independently approved. |
| Go-live documentary QC | [46404433900](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46404433900) | 1/1 job successful. Logs explicitly block publication: no independent manifest, no real George/Emma listening, no matched desktop/mobile regression, no physical iPhone Safari evidence, no measured hosting evidence, no preservation/privacy attestation, and no formal approval. Protected production-asset diff passed. |

These runs checked out exactly `88cd1664d91dbf8970df7ad3698406d8ab2265e0`; they are a verified historical baseline, not CI evidence for the new research, register or report commits. The go-live run's Pages size/bandwidth/deployment/build-frequency assertions are synthetic guard checks, not live hosting measurements.

The current report append creates another staging commit. Its push-triggered runs must be fetched and checked separately; no pass is inferred from the baseline above.

### Release blockers and production protection

- Independent English/Myanmar/example/exact-sense CEFR approvals: **0/1,000**.
- Real George/Emma final headword/example listening receipts: **0/1,000**.
- Matched desktop/mobile browser regression receipts: **0**.
- Physical iPhone Safari evidence: **absent**.
- Measured GitHub Pages hosting evidence: **absent**.
- Human preservation/privacy attestation for 54 lessons, the separate IELTS 1,000-word bank and established production audio: **absent**.
- Approved release manifest and confirmed production deployment: **not evidenced**.

Production `main` remains `dca0db7aa30118ecc18350db8dc406e6cac91554`. No shortlist/task/reviewer/approval/audio/manifest/production field was changed. No branch protection setting was changed. No merge, main edit, publication or deployment occurred.

**Decision: `BLOCKED_PENDING_INDEPENDENT_QC_DO_NOT_PUBLISH` — STAGING ONLY.**


---

## A2 world/life/through/while/part/better/team/someone exact-sense crosswalk — 2026-11-30

Added author-side research packet `draft/CEFR-1000-EVIDENCE-2026-11-30-A2-WORLD-LIFE-THROUGH-WHILE-PART-BETTER-TEAM-SOMEONE-EXACT-SENSE-TRIAGE.md` in commit `6ab42cf525ced2042a32cba1ba87b9f59d81e34e`; indexed its provenance in `draft/CEFR-1000-RELEASE-EVIDENCE.json` in commit `22218d8452c107bf3fed7616aefd51c42999ece4`; and appended the A2 blocker register in commit `b3a01141e2894d6e93c7a3050d7eba3c4d08b1d4`. The author-side notes array now contains **45** notes. All independent-review, audio-listening, automated-browser, physical-iPhone, hosting, protected-production and production-deployment receipt arrays remain empty.

The packet covers held tasks `CEFR1000-A2-0201`–`CEFR1000-A2-0208`: **world, life, through, while, part, better, team, someone**. Original starter provenance: `draft/A2-C1-EDITORIAL-STARTER.json`, blob `b04dd85db5cfae131c25aa4c73109778991b6fdc`, indices 7, 8, 80, 81, 84, 86, 88, 89. Frozen shortlist/task blobs remain `475e68ae17ab97bd937e73e5ce4794e0dcd76551` / `77abf35146825f05e3e58cfdd7a73b3c7302c967`.

Cambridge publisher-indexed exact-sense evidence observed 2026-11-30: world Earth sense A1 (a distinct personal-world sense A2); life time/experience/state-alive sense A1; through traversal sense A2 (other senses B1); while time conjunction A2 (comparison B1, although B2, noun “a while” B1); part whole-component sense A1; better comparative adjective A1 (the separate “had better” construction A2); team sports group A2 / work group B1; someone indefinite pronoun A2. Cambridge direct page opens returned HTTP 403, so its indexed publisher extracts are evidence leads rather than full direct page retrieval.

The Oxford 3000 by CEFR level PDF was opened directly on 2026-11-30. It lists better adjective A1 (PDF line 80), life noun A1 (444), part noun A1 (583), someone pronoun A1 (723), team noun A1 (775), through preposition/adverb A1 (805), world noun A1 (903), and while conjunction A2 (1780). The Oxford list is word/POS-level and not a sense-by-sense CEFR judgement.

**Material findings:** world, life, part and better are strong A1 challenges to their provisional A2 placement. Through and someone show Cambridge A2 versus Oxford A1 word/POS-level disagreement. Team is materially underspecified: Cambridge has A2 for a sports team and B1 for a work team, while the frozen definition blends them and the frozen example (“Our team meets every Monday morning”) reads as a work group. A sports-aligned A2 example (“Our team plays football every Saturday”) is recorded as an unapproved proposal only. While is the clearest A2 alignment across Cambridge and Oxford. No entry was automatically retiered.

Myanmar/editorial triage: world `ကမ္ဘာကြီး` is suitable; life `ဘဝ` is natural but the definition needs a clearer boundary; through `တစ်ဖက်မှ တစ်ဖက်သို့ ဖြတ်သန်း၍` is understandable, though a clause-specific `...ကို ဖြတ်၍` can sound more natural; while `...နေစဉ်` is more idiomatic in a clause; part `အစိတ်အပိုင်း`, better `ပိုကောင်းသော`, team `အသင်း၊ အဖွဲ့`, and someone `တစ်စုံတစ်ယောက်` are broadly accurate. The frozen examples are grammatical; the team example is a sense/level mismatch, not a grammar error. The full packet records exact source URLs, date, source access limitations, example grammar and provenance.

No selected entry is a named entity. The starter has no WordNet synset/version/provenance field, so historical WordNet lineage cannot be established or excluded; no per-lemma WordNet 3.1 audit was performed and WordNet is not CEFR evidence. No comprehensive named-entity audit is claimed.

### Exact inventory after this packet

The shortlist and independent-review tasks were re-fetched and fully parsed before the updates. The eight research entries still match their canonical tasks and source indices. The full inventory remains:

| Level | Written | Unique headwords | Editorial holds | Pending tasks | Independently approved |
|---|---:|---:|---:|---:|---:|
| A1 | 200 | 200 | 200 | 200 | 0 |
| A2 | 200 | 200 | 200 | 200 | 0 |
| B1 | 200 | 200 | 200 | 200 | 0 |
| B2 | 200 | 200 | 200 | 200 | 0 |
| C1 | 200 | 200 | 200 | 200 | 0 |
| **Total** | **1,000** | **1,000** | **1,000** | **1,000** | **0** |

No shortlist or task record changed. All English, Myanmar, example, exact-sense CEFR and pronunciation review flags remain false. No reviewer identity, signature or approval was added. The release-evidence notes array is 45; independent and external-QC receipt arrays remain empty.

### CI and production boundary

The existing five-level workflow remains configured with parallel A1/A2/B1/B2/C1 jobs and staging-only path filters. Its previous successful runs are historical evidence for their exact checked-out commits only. The new research note, evidence-register, blocker-register and this report update do not inherit those prior pass results. Exact-head run IDs, job conclusions and decoded logs for the final report commit must be retrieved before claiming CI success; no CI pass is inferred here.

Production main, the separate IELTS bank, 54 lessons, established George/Emma production audio and privacy assets were not edited. No merge, main edit, publication or deployment occurred. The current status remains **`BLOCKED_PENDING_INDEPENDENT_QC_DO_NOT_PUBLISH` — STAGING ONLY**.


---

## 2026-11-30 B1 and B2 final-ten exact-sense source cross-check

Added two author-side source research packets on the staging branch:

- [B1 silver–leadership packet](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/blob/cefr-5000-bilingual-qa-staging/draft/CEFR-1000-EVIDENCE-2026-11-30-B1-SILVER-TO-LEADERSHIP-EXACT-SENSE-AND-MYANMAR-TRIAGE.md), commit `a797ab6e72ba01a9be7da03f12e3bf91efdb310f`.
- [B2 household–mystery packet](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/blob/cefr-5000-bilingual-qa-staging/draft/CEFR-1000-EVIDENCE-2026-11-30-B2-HOUSEHOLD-TO-MYSTERY-EXACT-SENSE-AND-MYANMAR-TRIAGE.md), commit `5cfdea9b3759831bee9c226e65a8d9ed6d4c9d18`.

Indexed both packets in `draft/CEFR-1000-RELEASE-EVIDENCE.json` (commit `c0a4c716876f6d61c201f850655ddb9fd5e1b0b7`; notes array 47) and appended the cross-level blocker register (commit `fc1e23ce17c13c95e52929d69f6c6b154613fae5`). The research used official Cambridge University Press dictionary page extracts observed 2026-11-30, Oxford Learner's Dictionaries entry/CEFR explanatory pages, and the original frozen task/source provenance. It is author-side evidence collection, not independent review.

### Findings worth escalating to independent reviewers

- **B1:** Cambridge challenges the provisional B1 placements of silver (A2 metal noun), spread (B2 wider-area verb), adult (A1 noun), artist (A2 visual-art noun), apparently (B2 adverb) and leadership (C1 noun). Cambridge supports B1 for handle, produce and prison. The earlier edition publisher discrepancy remains unresolved.
- **B2:** Cambridge supports B2 for household, occur, anxiety, discovery and innocent. It challenges alongside (C1), charity (B1), formal (C1 for the official/procedural sense) and mystery (B1). The selected mathematical-rule sense of formula remains **without an explicit CEFR level** in the retrieved sources; do not transfer the Cambridge C1 marker for the separate method sense or Oxford's Maths/Scientific-research topic tags.
- Myanmar and original-example triage is recorded in both packets. Notable issues: apparently blends reported information and inference; discovery's frozen definition describes the act while its example leans toward the result; the formal/alongside/charity/mystery/leadership level conflicts need exact-sense human adjudication. No entry was silently retiered or rewritten.
- No per-lemma WordNet 3.1 audit or comprehensive named-entity audit was performed. The starter lacks WordNet synset/version provenance; WordNet is not CEFR evidence.

### Re-fetched manifest and task integrity

The frozen shortlist and review-task blobs remain `475e68ae17ab97bd937e73e5ce4794e0dcd76551` and `77abf35146825f05e3e58cfdd7a73b3c7302c967`. Re-parsing both after the research/register updates confirmed:

| Level | Written | Unique headword/POS | Editorial holds | Pending tasks | Independently approved | Any review flag true |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 200 | 200 | 200 | 0 | 0 |
| A2 | 200 | 200 | 200 | 200 | 0 | 0 |
| B1 | 200 | 200 | 200 | 200 | 0 | 0 |
| B2 | 200 | 200 | 200 | 200 | 0 | 0 |
| C1 | 200 | 200 | 200 | 200 | 0 | 0 |
| **Total** | **1,000** | **1,000** | **1,000** | **1,000** | **0** | **0** |

All shortlist English, Myanmar, example, CEFR and pronunciation review flags remain false. All 20 new tasks remain pending and held. No reviewer identity, signature, independent receipt, approval, final manifest, audio record or production field was added.

### Fail-closed release evidence

The release-evidence register still has 0 independent word-review receipts, 0 audio-listening receipts and 0 automated-browser-check receipts. The physical iPhone Safari, hosting-limits, protected-production-assets and production-deployment confirmation fields remain null; the approved release manifest path exists only as a target and its SHA-256 is null. Consequently:
- no completed British George/Emma headword-plus-example audio set for this 1,000-word manifest is evidenced, and no real listening signoff exists;
- matched desktop/mobile regression is not evidenced;
- physical iPhone Safari review is not evidenced;
- actual GitHub Pages storage/bandwidth/build-frequency measurement is absent (previous synthetic guard checks are not measurements);
- preservation/privacy attestation for the 54 lessons, separate IELTS 1,000-word bank and established production audio is absent;
- no approved manifest or confirmed production deployment exists.

### Exact-head CI status and production boundary

The branch was `f2625a3264b45f40ae72271a72019392da3a3671` at the start of this run. Four commits were added after that base: the two research packets, the evidence-register update and the blocker-register update. The branch comparison showed it ahead by four commits and not behind; no production/main change is included.

For the preceding head `f2625a3264b45f40ae72271a72019392da3a3671`, the combined commit-status endpoint returned no status records, and the available commit-workflow lookup returned no runs because it exposes pull-request-triggered runs only. No push-run ID, job conclusions or decoded job logs for the new commits were available through the connected GitHub actions in this run. Therefore **CI for the new research/register commits is NOT VERIFIED**; no workflow pass is inferred. The previously documented successful run IDs remain historical evidence for their exact earlier checkout only.

Production `main` remains `dca0db7aa30118ecc18350db8dc406e6cac91554`. The shortlist, tasks, IELTS bank, 54 lessons, established George/Emma production audio, privacy assets and production configuration were not changed. No merge, main edit, publication or deployment occurred.

**Decision: `BLOCKED_PENDING_INDEPENDENT_QC_DO_NOT_PUBLISH` — STAGING ONLY.**


---

## 2026-11-30 workflow-definition inspection — staging-only trigger coverage

Fetched and inspected the workflow definitions from this branch after adding the B1/B2 packets:

| Workflow | Definition blob | Relevant structure and trigger coverage |
|---|---|---|
| `.github/workflows/cefr-1000-five-level-structural-qa.yml` | `d14f3251dc88565e598091da298a825b5b73f3ec` | Push restricted to `cefr-5000-bilingual-qa-staging`; path filters include `draft/CEFR-1000-EVIDENCE-*.md` and `draft/CEFR-1000-STAGING-REPORT-*.md`; parallel matrix `[A1, A2, B1, B2, C1]`, `fail-fast: false`; structural, provisional-intake-refusal and release-veto-regression jobs. |
| `.github/workflows/cefr-1000-independent-evidence-gate.yml` | `2fcb53005979d862494b197dc04c2dc35f4c4e93` | Same staging-branch restriction and evidence-note/report path patterns; one controlled-denial job that asserts 1,000 provisional and 0 independently verified. |
| `.github/workflows/cefr-1000-go-live-qc-gate.yml` | `d8fd392319e618696a33d08582a756b5c6024961` | Same staging-branch restriction and evidence-note/report path patterns; one documentary launch-gate job, explicitly titled staging-only / NO deployment, with negative tests for forged evidence. |
| `.github/workflows/cefr1000-staging-structural.yml` | `ecb081fb3ae73ccdc00163e14ef893a52f18ad69` | Parallel five-level matrix plus adversarial intake and release-preflight jobs; its current path filters do not include research-note/report-only changes. |
| `.github/workflows/cefr-1000-provisional-integrity.yml` | `4b7a3ab67aecb7be4ddf5579654b2c8eab0f6c20` | Parallel five-level integrity matrix; path filters are limited to the provisional shortlist and its audit scripts. |

The new research notes and report match the first three workflows' path filters, so those workflows are configured to be eligible on the corresponding staging pushes. The audio-readiness and preservation-guard definitions are separate read-only checks: their paths are limited to audio audit/manifest or protected-asset inputs, so this documentation-only update does not itself constitute an audio or preservation run.

**Execution evidence remains unavailable:** for head `aa1d73926da2cdc5c1e92bc8f4a029b9d80dd197`, the combined status query returned an empty status list and the connected commit-workflow lookup returned no pull-request-triggered runs. That lookup does not expose push-triggered run listings. No run ID, job conclusion or decoded log is therefore asserted for the eligible push workflows. The configured matrix is not a passing test result; the report remains **CI NOT VERIFIED** until exact-head run/job/log evidence is obtained.

This inspection did not modify any workflow file, production setting or branch protection rule. The five-level tests remain read-only structural checks; the go-live workflow is documentary QC only and has no deployment job.


---

## 2026-11-30 A2 must–enough supplementary source cross-check and exact-head CI verification

Added the supplementary author-side packet [A2 must–enough exact-sense and Myanmar triage](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/blob/cefr-5000-bilingual-qa-staging/draft/CEFR-1000-EVIDENCE-2026-11-30-A2-MUST-TO-ENOUGH-EXACT-SENSE-AND-MYANMAR-TRIAGE.md) and indexed it in `draft/CEFR-1000-RELEASE-EVIDENCE.json`. The source/evidence commit under test is `ac4d75326962001a8d66a61b48ce07c03f0eea23`; it remains on `cefr-5000-bilingual-qa-staging`.

The packet cross-checks held tasks `CEFR1000-A2-0209`–`CEFR1000-A2-0218`: **must, show, company, group, public, system, case, person, change, enough**. It records the frozen starter indices, shortlist/task blob SHAs, publisher URLs, observation date, English and Myanmar sense/register notes, original-example grammar, and historical WordNet/named-entity limitations. Cambridge and Oxford evidence was search-indexed; direct dictionary/list opens returned HTTP 403, so no full-page retrieval is claimed.

### Material A2 findings for independent adjudication

- Cambridge's selected **show** make-seen verb, **group** set noun, and **person** human-being noun are A1, challenging the provisional A2 placements. Oxford's indexed word/POS list also reports show verb A1.
- Cambridge labels the selected **system** connected-equipment sense B1 and **case** situation/example sense B1. Oxford's indexed list reports case noun A2, while Cambridge's separate container/suitcase sense is A2; the levels must not be transferred across senses.
- **Enough** is Cambridge A2 for the necessary-amount determiner sense, while Oxford's indexed word/POS list reports determiner A1; Cambridge's separate excess/wanted-more sense is B2.
- **Must** (necessary modal), **company** (business organisation), and **change** (make/become different verb) have Cambridge A2 evidence. **Public** has an Oxford A2 noun list placement, but no explicit Cambridge CEFR marker was visible in the captured noun extract.
- Myanmar triage distinguishes `ကုမ္ပဏီ` from broader `လုပ်ငန်း`, `အုပ်စု` from purposeful `အဖွဲ့`, and public-access `အများပြည်သူ` from collective `ပြည်သူလူထု`; it also notes the context-dependent rendering of must and the formal/conversational contrast for enough. All ten frozen examples were grammatically acceptable; the note flags sense focus and naturalness improvements without rewriting the shortlist.
- No per-lemma WordNet 3.1 or comprehensive named-entity audit was performed. The starter has no WordNet synset/version/derivation provenance; WordNet is not CEFR evidence.

**Coverage caveat:** this is a supplementary cross-check, not ten newly covered tasks. The go-live validator now finds 82 author-side evidence-note files and 424 unique canonical task IDs, unchanged from the previous 81-note/424-ID result. The ten A2 task IDs were already referenced in earlier author-side notes; this packet adds further publisher/bilingual/example comparison only. Author-side note counts never count as independent review.

### Exact frozen inventory and independent-review counts

| Level | Written | Unique | Editorial hold | Pending independent tasks | Independently checked | Approved |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 200 | 200 | 200 | 0 | 0 |
| A2 | 200 | 200 | 200 | 200 | 0 | 0 |
| B1 | 200 | 200 | 200 | 200 | 0 | 0 |
| B2 | 200 | 200 | 200 | 200 | 0 | 0 |
| C1 | 200 | 200 | 200 | 200 | 0 | 0 |
| **Total** | **1,000** | **1,000** | **1,000** | **1,000** | **0** | **0** |

The frozen shortlist and task inventories remain 1,000 entries/tasks with 200 per level and no duplicate headwords within each level. All 1,000 remain on editorial hold; no review/approval flag was changed. The release-evidence register contains 48 author-side note index entries, but **0** independent word-review receipts, **0** audio-listening receipts, and **0** automated-browser receipts. Physical iPhone, hosting, protected-production attestation and production-deployment fields remain null; approved-manifest SHA-256 remains null.

### Exact-head GitHub Actions results and decoded logs

All four workflows below checked out exact source/evidence commit `ac4d75326962001a8d66a61b48ce07c03f0eea23`:

- [Run 46443869469 — CEFR-1000 staging structural QA](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46443869469): **14/14 jobs successful**. Five level-specific structural-integrity jobs, five Node cross-level jobs, corrupted-provisional-data rejection, audio-evidence adversarial checks, approved-manifest release denial and release-veto regression all concluded success. The five Node logs each report `provisional_written: 200`, `review_tasks: 200`, `independently_verified: 0`, `release: BLOCKED`, and `scope: STRUCTURAL_ONLY_NOT_APPROVAL`; each also rejects a swapped canonical task-ID mutation. The five Python level logs show `errors: []` and `independent_approval_inferred: false`.
- [Run 46443869501 — parallel five-level structural QA](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46443869501): **7/7 jobs successful**, including separate A1/A2/B1/B2/C1 jobs, provisional-intake adversarial refusal and release-denial regression.
- [Run 46443869470 — independent evidence gate](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46443869470): **1/1 job successful** because the Node release gate correctly returned a controlled denial. Its log asserts exactly 200 written and 0 independently verified for every level, zero unverified approval claims, and at least 1,009 per-task/external blockers. This is a successful *blocked-release test*, not approval.
- [Run 46443869498 — go-live evidence QC, staging only / NO deployment](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46443869498): **1/1 job successful**, with 81 successful steps, one conditional release-candidate enforcement step skipped, and no failed steps. The evidence-note validator reports 82 author-side notes, 424 unique task IDs, and required dates, URLs, provenance SHAs and non-independent scope. The release audit reports source-reviewed **0/1,000**, both-voice listening **0/1,000**, and actual production confirmation **False**. The production-asset diff guard passed.

The documentary launch gate still records these blockers: no separately approved 1,000-entry release manifest; 0/1,000 independent word-review packets; missing independent stage signoffs for all 200 entries in each level; no real George/Emma headword-and-example listening receipts; missing matched desktop/mobile Chromium and WebKit regression; no physical iPhone Safari/British-audio evidence; no measured GitHub Pages hosting-limit evidence; no final preservation/privacy evidence for the 54 lessons, separate IELTS 1,000-word bank and established production audio; and no formal release-candidate approval. A successful CI result here means the denial and adversarial safeguards behaved as designed, not that the content or launch gates passed.

### Production boundary

Production `main` remained `dca0db7aa30118ecc18350db8dc406e6cac91554` during this verification. No merge, main edit, publication or deployment occurred. The 54 lessons, separate IELTS vocabulary bank, established George/Emma production audio and privacy assets remain outside this staging work. No physical-device test or real audio listening is claimed.

**Decision: `BLOCKED_PENDING_INDEPENDENT_QC_DO_NOT_PUBLISH` — STAGING ONLY.**

---

## 2026-11-30 later run — A1 exact-sense packet, isolated prerecorded audio and stronger release gates

**Code snapshot before this report update:** `305b60ba91fcf1f6b9ca3c72dd9c2ed9815e0d5d` on `cefr-5000-bilingual-qa-staging`.

### A1 source and bilingual research

Added the author-side source packet `draft/CEFR-1000-EVIDENCE-2026-11-30-A1-YES-TO-NOT-EXACT-SENSE-TRIAGE.md/.json` for tasks `CEFR1000-A1-0015`–`CEFR1000-A1-0034` (yes, no, please, hello, goodbye, thank, water, food, home, family, mother, father, school, teacher, student, book, read, in, on, have). It records Oxford 3000 headword/POS/A1 leads, Cambridge publisher search-index exact-sense leads and observation dates, frozen source provenance, Myanmar register notes, example grammar and cross-level sense boundaries. The Oxford PDF was opened directly; Cambridge entries were search-indexed and direct page access was not confirmed. The packet explicitly does not promote wordlist membership or a search extract into exact-sense approval.

Material editorial challenges for independent review:
- **home** is frozen as a noun, but “I go home after school” uses *home* adverbially.
- **thank** is a valid A1 verb in Oxford 3000, but the frozen “I thank my teacher” example is stiff; the Cambridge A1 “thank you” phrase is not verb-level evidence.
- **please** is A1 as a politeness marker, while the separate verb sense is A2; the current Myanmar gloss is formal/written.
- **goodbye** has speaker/context-dependent Myanmar equivalents; “သွားတော့မယ်နော်” specifically suits the person leaving.
- **teacher**'s frozen English definition is broader than the occupational dictionary sense; **book**'s definition can be more precise.
- **student**'s Myanmar gloss is gendered although English *student* is gender-neutral.
- The packet records A1/A2/B1 sense boundaries for water, family, home, book, read and have.
  
This remains author-side research. It does not change any frozen shortlist/task text, set review flags, add independent receipts or approve any word.

### Exact current progress

| Level | First-pass written | Independent English | Independent Myanmar | Independent examples | Exact-sense CEFR | Fully checked | Approved |
|---|---:|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 0 | 0 | 0 | 0 | 0 | 0 |
| A2 | 200 | 0 | 0 | 0 | 0 | 0 | 0 |
| B1 | 200 | 0 | 0 | 0 | 0 | 0 | 0 |
| B2 | 200 | 0 | 0 | 0 | 0 | 0 | 0 |
| C1 | 200 | 0 | 0 | 0 | 0 | 0 | 0 |
| **Total** | **1,000** | **0** | **0** | **0** | **0** | **0** | **0** |

All 1,000 remain on editorial hold; the approved manifest is absent.

### Exact audio count correction and isolation

A recount of the frozen provisional shortlist found 1,000 unique headwords and 996 unique example strings. Four examples are exact duplicates. Since identical text can reuse the same same-voice recording, the exact current requirement is **1,996 distinct texts × 2 voices = 3,992 distinct voice/text assets**, not 4,000 separate files. Recalculate from the final approved manifest if text changes.

A material CEFR UI issue was fixed: the previous CEFR code checked the production `BEA_AUDIO_MANIFEST` but called browser text-to-speech, so it did not actually play the prerecorded George/Emma assets it described. CEFR now uses an isolated `cefr-audio-manifest.js` and reserved `cefr-audio/{bm_george,bf_emma}/` namespace. The UI includes George/Emma selection, checks both voices are `en-GB`, and plays the selected prerecorded file; it has no TTS fallback. The manifest remains `UNVERIFIED_DRAFT_DO_NOT_PUBLISH`, so the route stays fail-closed.

- CEFR audio generated: **0 / 3,992**
- Human listening receipts: **0 / 3,992**
- Physical iPhone audio signoff: **0**
- Production `audio/` directory and `audio-manifest.js`: unchanged

The separate namespace avoids colliding with the protected production audio baseline. The production lessons, IELTS bank, audio manifest/player/integration and privacy assets were not changed.

### Existing QC safeguards strengthened, without duplicate workflow sprawl

The repository already had parallel structural, go-live, browser and preservation workflows. A duplicate new workflow/validator was removed; the existing workflows were extended instead:

- `cefr-1000-five-level-structural-qa.yml` now includes the A1 20-record packet and its frozen-task/hold-integrity audit alongside the five-level matrix.
- `cefr-1000-go-live-qc-gate.yml` triggers on the new A1 JSON packet, CEFR audio manifest, UI test and release-audit changes.
- `cefr-browser-regression.yml` now triggers on the separate CEFR audio manifest and exercises the prerecorded George/Emma routing test.
- `tools/validate_cefr1000_evidence_notes.py` and `tests/test_cefr1000_evidence_notes.py` validate the packet's exact 20 task IDs, Oxford/Cambridge provenance, dates, source-index mapping, thank-phrase boundary, cross-level flags and unchanged editorial holds.
- `tools/audit_cefr_1000_launch_readiness.py` now reports written and independent English/Myanmar/example/CEFR counts per level. It requires author/reviewer separation, explicit fluent/native/professional Myanmar qualification evidence, British voice ID and `en-GB`, distinct generation/listening evidence URLs, an independent human listener, inspected successful Actions conclusions/logs, physical-device Safari evidence, hosting measurements, protected production counts/hashes and a separately confirmed live deployment.
- `tools/validate_cefr_release.py` validates the separate CEFR audio manifest and `cefr-audio/` files rather than the protected production audio manifest/tree.
- `draft/CEFR-1000-RELEASE-GATE-CONTRACT.md` documents the repository's existing release controls and the isolated CEFR audio boundary.

The release workflows remain staging-only and have no deploy step.

### Protected production file hashes

At this snapshot, these five protected file blob SHAs matched `main` exactly:

| File | Blob SHA |
|---|---|
| `content.js` | `d47c520e6c2829bb801e0826c18a7c943a5b78f5` |
| `ielts-vocabulary-data.js` | `416326bd893547a2a2d70dc5d9c2840712e03aeb` |
| `audio-manifest.js` | `dcad03fd7b8feeba7dc4c4a1cbd27ceaa56c7154` |
| `audio-player.js` | `3123b76765f33e14d991f89dc7354c11e5098e45` |
| `audio-integration.js` | `ac7c805f6839e9509e4c92d215d4890a2b158d06` |
| `privacy.html` | `42790fdcc3deb352a584a29080098a1aaa1c5597` |
| `terms.html` | `b6c086748ebf7af20853855b86df7df03b80fc31` |

These seven protected file blob SHAs matched `main` in a follow-up comparison on 2026-11-30. This is still a limited file-by-file check: the full 54-lesson/IELTS/audio-tree inventory and its preservation workflow log plus independent signoff remain outstanding.

### Exact-head CI status and remaining blockers

The existing five-level structural, go-live evidence and Chromium/WebKit browser workflows are configured to trigger for these changes. The connected repository integration did not expose push-triggered run IDs, job conclusions or decoded logs for snapshot `305b60ba91fcf1f6b9ca3c72dd9c2ed9815e0d5d`; the combined status query returned no status records and the available workflow-run lookup only exposed pull-request-triggered runs. **CI for this exact snapshot is NOT VERIFIED.** Earlier successful run IDs in this report apply only to their exact earlier commits and must not be carried forward as current results.

Remaining blockers:
1. No approved final 1,000-entry manifest.
2. Independent English, fluent Myanmar, original-example and source-backed exact-sense CEFR review: **0/1,000**.
3. British George/Emma CEFR audio generation: **0/3,992**; real listening: **0/3,992**.
4. Latest exact-head structural/browser/go-live job conclusions and logs: not verified.
5. Physical iPhone Safari review and real George/Emma playback: not recorded.
6. Final GitHub Pages site/artifact size, build duration and bandwidth assessment: not measured.
7. Full protected production asset/privacy attestation: not recorded (five core file hashes match, but full tree/run evidence is pending).
8. Confirmed production deployment and independent live-site verification: not recorded.

**Decision: `BLOCKED_PENDING_INDEPENDENT_QC_DO_NOT_PUBLISH` — STAGING ONLY.** No shortlist/task approval flags were changed; no human-independent signoff is claimed; no merge, production edit, publication or deployment occurred.


---

## 2026-11-30 run update — source-lead triage and fail-closed checks

**Functional code/test snapshot:** `6150ea697a66233061a3e631cc0cb88425a3b2f2`  
**Source-register update:** `5ebb324473bcf590f7ea60c80783d4cbf4733133`  
**16-word triage note:** `d4ce43faa4f336dc9eec162d9617dc0020eb5e29`  
**Release-evidence ledger update:** `8481814ad8841fbbf6d7765bfdf7875abd36c332`

### Written and independently checked counts

| Level | First-pass written | Independent English | Independent Myanmar | Independent examples | Exact-sense CEFR independently checked | Fully independently checked | Approved |
|---|---:|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 0 | 0 | 0 | 0 | 0 | 0 |
| A2 | 200 | 0 | 0 | 0 | 0 | 0 | 0 |
| B1 | 200 | 0 | 0 | 0 | 0 | 0 | 0 |
| B2 | 200 | 0 | 0 | 0 | 0 | 0 | 0 |
| C1 | 200 | 0 | 0 | 0 | 0 | 0 | 0 |
| **Total** | **1,000** | **0** | **0** | **0** | **0** | **0** | **0** |

“Written” means the three first-pass text fields are populated. The 16 source leads below do not increase any independent-review count.

### New source-lead sample (not direct inspection and not approval)

A 16-word Cambridge search-indexed lead register was added:
- A1: 2; A2: 2; B1: 5; B2: 2; C1: 5.
- 13 search-indexed Cambridge CEFR-label leads: 11 match the provisional level and 2 challenge the proposed B1 tier (`impact`, `analysis`).
- 3 English entries surfaced with no explicit CEFR label (`obfuscate`, `affable`, `alacrity`).
- Cross-publisher challenges retained: `direction` Cambridge B1 vs Oxford A2 word/POS; `sustainable` Cambridge C1 vs Oxford B2 word/POS; `alacrity` Oxford 3000 A2; `obfuscate` translated-entry B1 lead; `affable` C2 topic label is not a headword CEFR level.
- Cambridge direct opens for representative `actually` and `sustainable` pages returned HTTP 403. All 16 records are therefore explicitly labelled search-indexed publisher leads; direct Cambridge page inspections = 0.
- `actually` remains a sense/example alignment risk (A2 “in fact” vs B1/B2 discourse use). `family` and `responsible` remain polysemy-sensitive. Myanmar and example notes are editorial suggestions only, not native review.

The register and detailed note are:
- `draft/CEFR-1000-SOURCE-EVIDENCE-REGISTER.json`
- `draft/CEFR-1000-EVIDENCE-2026-11-30-16-CAMBRIDGE-SENSE-AND-CEFR-TRIAGE.md`

The review task file received source URLs and observation dates for these 16 tasks only. No review flags, approval flags, reviewer identities or editorial holds were changed.

### Safeguard improvements

- The existing front-end CEFR gate now requires exact 200-per-level targets and explicit `editorial_hold: false` plus `release_approved: true` on every row before rendering. The empty provisional data/audio placeholders remain `UNVERIFIED_DRAFT_DO_NOT_PUBLISH`.
- The existing Node release-manifest gate and Python release-data validator now require those same explicit hold-lift and release-approval flags.
- Synthetic CEFR UI tests now reject wrong per-level targets, held entries and rows without release approval.
- The existing evidence-note validator now validates the 16-record source register and rejects claims of direct publisher-page inspection or independent approval. Adversarial tests cover false direct-access claims, forged approval, task/headword mismatch, wrong source URL and attempts to lift editorial holds.
- The existing five-level structural and go-live workflow path filters now include the source-evidence register. No second workflow or deployment workflow was added.

### Exact-head Actions status

The exact functional snapshot `6150ea697a66233061a3e631cc0cb88425a3b2f2` remains **NOT VERIFIED** for CI. The connected workflow-run lookup returned no runs because it exposes pull-request-triggered runs only; the staging branch has no open pull request, and the combined commit-status query returned zero status records. No Actions run ID, job conclusion or decoded log was available. This is not recorded as either a pass or a failure. The release-evidence ledger retains `exact_head_actions_run_id: null` and `exact_head_job_logs: NOT_AVAILABLE_FROM_CONNECTED_REPOSITORY_INTEGRATION`.

### Unchanged blockers and release decision

- Independent English, fluent Myanmar, original-example and exact-sense CEFR signoffs: **0/1,000**.
- CEFR George/Emma audio: **0/3,992** generated; **0/3,992** real listening signoffs.
- Automated browser/mobile release receipts on the exact head: **0 verified**.
- Physical iPhone Safari review: **not recorded**.
- Final GitHub Pages artifact size, deploy duration and bandwidth measurement: **not recorded**.
- Full protected 54-lesson, IELTS-bank, production-audio and privacy preservation signoff: **not recorded**.
- Confirmed production deployment and live-site verification: **not recorded**.

**Decision remains `BLOCKED_PENDING_INDEPENDENT_QC_DO_NOT_PUBLISH` — staging only.** No merge, main-branch edit, publication, audio generation/listening claim or deployment occurred.
