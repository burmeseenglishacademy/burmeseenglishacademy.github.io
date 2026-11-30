# CEFR-1000 post-update CI verification — 2026-11-30

**Branch:** cefr-5000-bilingual-qa-staging  
**Commit under test:** 3a548249090d48c3abadc0ee0059ca15ab55dd67  
**Production main at verification:** dca0db7aa30118ecc18350db8dc406e6cac91554 (unchanged)  
**Scope:** Automated structural and negative testing only. No human review, real audio listening, physical-device QA, hosting measurement or deployment is implied.

## Actual completed Actions runs

| Workflow / run | Result | Verified job-level evidence |
|---|---|---|
| [Five-level structural QA — 46339498467](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46339498467) | **7/7 jobs successful** | The five separate level jobs each logged exactly 200 provisional entries, 200 review tasks, 0 independently verified and release BLOCKED. Intake/refusal tests and explicit release-veto regression also passed. |
| [Provisional staging structural QA — 46339498211](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46339498211) | **11/11 jobs successful** | A1, A2, B1, B2 and C1 provisional structure and matching pending-task checks passed; adversarial level regressions passed. Logs explicitly say zero independently reviewed. |
| [Cross-level and adversarial structural QA — 46339498324](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46339498324) | **14/14 jobs successful** | Five-level structural integrity, cross-level duplicate checks, corrupted-data refusal, approved-manifest denial and release-gate adversarial tests all passed. The job named “Adversarial release audio evidence checks” passed all negative tests, including rejection of fake listening and device evidence; it created no real evidence. |
| [Independent evidence gate — 46339498216](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46339498216) | **1/1 job successful** | The gate verified that authenticated independent evidence is still missing. This is a successful denial check, not approval. |
| [Go-live documentary QC — 46339498245](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46339498245) | **1/1 job successful; 78/79 steps successful; 1 conditional step skipped** | The conditional “Explicitly enforce ALL evidence if release candidate manually checked” step was skipped because there is no manually approved release candidate. The documentary gate completed and recorded all remaining blockers. |

## Per-level structural output

The five-level workflow logs contain these exact JSON summaries:

| Level | Provisional written | Review tasks | Independently verified | Release |
|---|---:|---:|---:|---|
| A1 | 200 | 200 | 0 | BLOCKED |
| A2 | 200 | 200 | 0 | BLOCKED |
| B1 | 200 | 200 | 0 | BLOCKED |
| B2 | 200 | 200 | 0 | BLOCKED |
| C1 | 200 | 200 | 0 | BLOCKED |
| **Total** | **1,000** | **1,000** | **0** | **BLOCKED** |

The structural jobs confirm the 1,000-entry, 200-per-level inventory and its matching review tasks. They do not assess whether the English definitions, Myanmar glosses, examples or CEFR levels are correct, and they do not count as independent linguistic review.

## Documentary go-live blockers from run 46339498245

The actual job log reports:

- Source-reviewed: **0 / 1,000**.
- Both-voice George/Emma listening: **0 / 1,000**.
- Actual production confirmed: **false**.
- Missing separately independently approved 1,000-entry release manifest and 1,000 independent word-review packets.
- No real George/Emma headword-and-example listening receipts.
- No matched desktop/mobile Chromium and WebKit regression evidence.
- No verified physical iPhone Safari and British-audio test evidence.
- No actual measured GitHub Pages hosting-limit evidence.
- No final preservation evidence for the 54 lessons, separate IELTS 1,000-word bank, established George/Emma production audio and privacy.
- No formally approved release candidate.

The workflow's synthetic limit tests passed for the 1 GB published-site size, 100 GB monthly bandwidth soft limit, 600-second deployment timeout and native 10-builds-per-hour rate. These are checks of the guard's rejection logic, **not** measurements of the live repository/site. The actual hosting evidence field remains empty.

The automated comparison against production main passed and reported that protected production assets were untouched by this staging migration. This is not a separate human preservation attestation.

## Earlier negative-test failures and repairs

Three earlier runs failed in the negative-test harness, not because a real release gate was bypassed:

- Run 46329679111 failed because the test expected obsolete live-URL blocker wording. The gate emitted the newer verified-live-URL message. Test-only repair: commit 397063a292f5116f711b62d1a2b028c8869209c1.
- Run 46336286278 failed because the test expected obsolete Myanmar reviewer-identity wording. The gate correctly required an independent human reviewer different from the author.
- Run 46336445968 repeated that Myanmar assertion. Despite the job's audio-related display name, its actual stack trace pointed to the Myanmar self-review assertion at scripts/cefr1000_release_gate_negative_tests.cjs:326. Test-only repair: commit 1b3069fb66e870fe742e0b88c58c13ecf1985201.

The release gate was not weakened. The later 14/14 adversarial run passed the corrected tests, including the real-listening, physical-iPhone, provenance, reviewer-identity, content-hash, production-asset and hosting-limit negative cases.

## Release decision

**STAGING ONLY — DO NOT MERGE, PUBLISH OR DEPLOY.**

The automated checks prove structural consistency and that false evidence is rejected. They do not prove independent word review, correct Burmese, real audio generation/listening, mobile regression, physical iPhone Safari, actual hosting capacity, preserved production assets by human signoff or live deployment. No approved release manifest exists; the release-evidence register remains BLOCKED_PENDING_INDEPENDENT_QC_DO_NOT_PUBLISH.


## Exact-head follow-up — 2026-11-30

**Commit under test:** `4d4289b193393857cb4b8b17ee3124f8040603a2` (C1 tenth four-word source note). All runs below have this exact `head_sha` and use the staging branch only.

| Run | Conclusion | Verified evidence |
|---|---|---|
| [46359542992 — five-level structural QA](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46359542992) | **7/7 jobs success** | A1–C1 each logged 200 provisional entries, 200 tasks, 0 independently verified, release BLOCKED. Intake adversarial tests: 18 + 15; release-veto tests: 13. |
| [46359543007 — staging structural/adversarial QA](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46359543007) | **14/14 jobs success** | Five structural levels, cross-level checks, corrupt-data refusal, approved-manifest denial and audio/reviewer/CEFR adversarial tests all passed. |
| [46359543008 — independent evidence gate](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46359543008) | **1/1 job success** | Controlled denial; 200 written / 0 independently verified each level. A green denial check is not an approval. |
| [46359543048 — go-live documentary QC](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46359543048) | **1/1 job success; 79/80 steps success, 1 skipped** | 0/1,000 source-reviewed, 0/1,000 both-voice listened, production false. The conditional full-evidence step was skipped because no approved release candidate exists. All live QA/hosting/preservation/deployment evidence remains missing. |

The go-live run's synthetic Pages-limit tests are not live measurements. The protected production file diff was clean, but no human preservation attestation was supplied. No independent review, real audio listening, browser/mobile regression, physical iPhone Safari test or deployment was created by these runs.

The report update that follows is a new commit and is **not** covered by these exact-head run IDs. Recheck its own Actions before making any current-head CI claim.


## Exact-head verification for report commit 8975782f — 2026-11-30

All four runs below checked out exact head `8975782f090761dbda105388ef4b4a010a4fa316` on the staging branch:

- [46360025351](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46360025351): 7/7 jobs successful; five per-level logs each show 200 written, 200 tasks, 0 independently verified and BLOCKED.
- [46360025775](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46360025775): 14/14 jobs successful; five structural and five cross-level jobs plus adversarial, corruption and release-denial jobs all successful.
- [46360025363](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46360025363): 1/1 independent evidence gate successful as a controlled denial; no approvals inferred.
- [46360025337](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46360025337): go-live documentary job successful, 79/80 steps successful, one conditional full-evidence step skipped. Logs report 0/1,000 source-reviewed, 0/1,000 both-voice listened, production false and all real-world QA/hosting/preservation blockers. Automated protected-asset diff passed only.

The next commit adds a read-only source-packet audit for four C1 entries and a dedicated mutation suite. Its exact-head Actions outcome is not yet available and must not be inferred from the runs above.


## C1 source-packet audit repair — exact-head run results

The first source-packet audit commit `9ba9a09c7401c89cf719d49eff03917f4d37c6cf` failed: [go-live run 46360860617](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46360860617) and five adversarial per-level jobs in [run 46360860550](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46360860550) exposed an incorrect Git blob-header separator and missing per-row hold flags in the new audit packet. Both defects were repaired in `a29cec64a096cdeaf7c53856620691c52bb3168b`.

Exact-head runs on the repaired commit:

- [46361030888](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46361030888): 14/14 jobs successful; all five level and cross-level checks, adversarial tests and release denial passed.
- [46361030984](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46361030984): 11/11 jobs successful; per-level provisional and adversarial QA passed.
- [46361030983](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46361030983): 1/1 go-live job successful; 80/81 steps successful, one conditional full-evidence step skipped. New source-packet audit step passed and its 10 mutation tests passed. It reports two Oxford C2 conflicts, two unsubstantiated C1 placements, and 0 independent approvals.

Go-live remains blocked: source-reviewed 0/1,000, George/Emma listening 0/1,000, no browser/mobile or physical iPhone Safari evidence, no measured hosting evidence, no human preservation/privacy attestation, no confirmed production deployment. The successful job is a report-only check, not release approval.
