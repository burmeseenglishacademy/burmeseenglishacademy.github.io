# CEFR-1000 staging report — 2026-11-29

**Release status: STAGING ONLY — DO NOT PUBLISH.** This report is for the user-approved 1,000-entry CEFR A1–C1 project only. The superseded 5,000-word plan is out of scope.

## Scope and verified inventory

Repository: `burmeseenglishacademy/burmeseenglishacademy.github.io`  
Working branch: `cefr-5000-bilingual-qa-staging`  
Evidence-note commit documented in this report: `a83143ebcbed9a70545527ad5f154ccfd66d463b` (A1 tasks 0084–0093 exact-sense research).

The provisional shortlist and independent-review tasks were fetched and parsed from this branch. Their original blob SHAs remain:
- Shortlist: `475e68ae17ab97bd937e73e5ce4794e0dcd76551`
- Independent review tasks: `77abf35146825f05e3e58cfdd7a73b3c7302c967`

| CEFR level | Written entries | Unique headwords | Editorial holds | Pending review tasks | Independent approvals |
|---|---:|---:|---:|---:|---:|
| A1 | 200 | 200 | 200 | 200 | 0 |
| A2 | 200 | 200 | 200 | 200 | 0 |
| B1 | 200 | 200 | 200 | 200 | 0 |
| B2 | 200 | 200 | 200 | 200 | 0 |
| C1 | 200 | 200 | 200 | 200 | 0 |
| **Total** | **1,000** | **1,000** | **1,000** | **1,000** | **0** |

Both JSON files still carry their explicit do-not-publish states. All provisional English, Myanmar, example, level, pronunciation and release-approval flags remain false. Every review task remains pending; no reviewer identity, signature, source observation date or independent evidence URL has been added. The evidence notes below are author-side research only and do not count as independently checked words.

## Editorial evidence added on 2026-11-29

Two new B1 research notes were added without changing the shortlist or task files:

- [B1 second exact-sense pass — 26 candidates](CEFR-1000-EVIDENCE-2026-11-29-B1-SECOND-23-CANDIDATES.md). It records exact-sense conflicts such as ship (A2), worst adjective (A2, distinct from noun B1), band (A1), address (A1), learning (B2), anyway (A2 despite sense versus B1 reason-giving use), competition (A2 event versus B2 competitive situation), dream (A2), easily (A2), grow (A2 plant sense versus B1 increase sense), machine (A2), notice (A2 sign sense versus B1 advance-notice sense) and effective (B2). It also records B1 matches for fan, lack noun, organization, protect, secret, basic, crime and fully; a B2 conflict for highly; and unresolved exact-sense evidence for multiple and analysis. Operation's B1 medical label is not transferred to warehouse/business operation. Direct's B1 film/play sense is separated from its C1 control/management sense.
- [B1 third exact-sense pass — tasks 0451–0475](CEFR-1000-EVIDENCE-2026-11-29-B1-THIRD-25-CANDIDATES.md). It records further B1 support for male adjective, spot round-mark noun, challenge, agency service-business noun, purpose, responsible duty sense, avoid stay-away sense, coast and environment natural-world sense. It flags A1 plant noun; A2 advice and flight; B2 reality, agreement, award, comment, nation, theory and economy; A2/B2 activity senses; plus unresolved exact-sense evidence for block, equipment, eventually, otherwise and primary. It also records countability requirements for advice/equipment and topic-tag versus word-level CEFR risks.

A third B2 note was added after the B1 passes:

- [B2 ten-word exact-sense, CEFR-boundary and Myanmar triage](CEFR-1000-EVIDENCE-2026-11-29-B2-TEN-WORD-EXACT-SENSE-AND-MYANMAR-TRIAGE.md). It covers expansion, witness, peak, widely, significantly, quit, sight, shame, weapon and worldwide. Four entries have convergent B2 publisher signals (expansion, witness, widely and significantly); quit and sight are clear B1 placement challenges; worldwide has an Oxford B1 word/POS challenge; peak, shame and weapon retain publisher/level conflicts. It also records Myanmar gloss refinements and flags the witness crossing example as too vague to demonstrate an accident/crime sense without a tighter example.

These research notes retain source URLs, observation date, task IDs, Myanmar and example observations, and editorial recommendations. Some Cambridge direct page opens returned HTTP 403 during this research session; search-indexed extracts are leads, not a substitute for a human reviewer independently opening and confirming the source. No independent review is claimed.

## Release-gate hardening completed

Commit `8a2777cc5b2cddea6818b32aae9b5cc53eb2cb8d` strengthens `scripts/cefr-1000-release-readiness-gate.cjs`:
- Desktop and mobile browser regression evidence must identify the exact production commit tested.
- Desktop, mobile and physical-iPhone QA must bind to the SHA-256 of the exact approved release manifest, preventing old or unrelated test results from satisfying the release.
- Each browser QA record must identify its test-plan version.
- Physical iPhone Safari evidence must identify a physical iPhone (not a simulator), device model, iOS version, Safari version and a screen-evidence URL.

The synthetic adversarial suite now verifies rejection of browser evidence bound to the wrong commit, mobile evidence bound to a different manifest, and simulator evidence presented as physical iPhone QA. The tests create temporary fixture data only; they do not create real approvals or device evidence.

The go-live QC workflow's path filters were updated in commit `b5460af510b92a952964ed87fe0a2d5762e26efe` so future changes to the release-gate script and its adversarial tests trigger the documentary launch QC as well as the structural workflow.

The separate independent-evidence denial workflow's path filters were extended in commit `e0f081eab32d96d0b39a134dd56acb0bf1517009` to run when dated CEFR evidence notes or staging reports change. This makes the zero-independent-approval denial check run alongside research/report updates, without changing any approval fields or requiring a deployment action.

## CI evidence

- [Structural QA run 46225033584](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46225033584), head `8a2777cc5b2cddea6818b32aae9b5cc53eb2cb8d`: **14/14 jobs successful**. This includes five Python A1–C1 structural jobs, five Node cross-level/task-ID jobs, twenty provisional-data mutation checks, Python and Node release-denial jobs, and the adversarial release-evidence job. Its logs explicitly passed the three new browser/device negative cases. B1 structural output retained `independent_approval_inferred: false`.
- [Latest structural QA run 46229676163](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46229676163), head `c75541f5745d606a0747cbd289277c80743768fd`: **14/14 jobs successful**. The B2 structural log returned `errors: []` and `independent_approval_inferred: false`; the Node release-denial, audio/adversarial, and five-level cross-level jobs all completed successfully.
- [Go-live documentary QC run 46225064650](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46225064650), head `b5460af510b92a952964ed87fe0a2d5762e26efe`: overall `success`, **78 successful steps; one conditional step skipped** because no release candidate was approved for deployment. The actual logs report 0/1,000 source-reviewed, 0/1,000 both-voice listened, and production not confirmed. The run explicitly blocked for missing independent manifest/reviews, matched desktop/mobile regression evidence, physical iPhone Safari and British-audio evidence, measured Pages limits, final preservation evidence and formal release approval. It is documentary/readiness QC, not release approval.
- [Latest go-live documentary QC run 46229676133](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46229676133), head `c75541f5745d606a0747cbd289277c80743768fd`: job conclusion `success`. The evidence-note validator passed **45 author-side notes and 218 canonical task IDs**, confirming dates, source URLs, provenance SHAs and non-independent scope; it explicitly reported read-only behavior with no shortlist/task/reviewer/approval/release fields changed. The launch-readiness audit still reports 0/1,000 source-reviewed, 0/1,000 both-voice listened and production not confirmed; missing manifest, independent reviews, real listening, matched browser evidence, physical iPhone Safari, measured Pages limits, preservation and release approval remain blockers. The protected-production check passed. [Blocker artifact](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46229676133/artifacts/15297413179) was uploaded.

## Audio and browser evidence

- [Audio candidate run 46155834034](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46155834034) successfully generated and assembled **3,992 unreviewed candidate recordings** (George 1,996; Emma 1,996), uploaded as a 73,904,115-byte artifact. This is technical candidate generation only; it is not a final approved-manifest mapping or listening signoff. Actual George/Emma listening receipts remain **0**.
- [Independent evidence denial run 46229676192](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46229676192), head `c75541f5745d606a0747cbd289277c80743768fd`: job conclusion `success`. The workflow's actual assertions confirmed the exact 200 written entries per level, **0 independently verified in every level**, and 0 claimed approvals; the controlled release denial was uploaded as an artifact. This is a successful denial check, not a release pass.
- [Browser regression run 46157999098](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46157999098) passed Chromium desktop, WebKit desktop, Pixel 7 emulation and iPhone 13 emulation checks, plus the vocabulary UI smoke test and existing production lesson/IELTS/privacy checks. This is useful automated staging evidence, but it is not final release QA bound to an approved manifest and production commit under the strengthened gate. iPhone emulation is not physical iPhone Safari review.

## GitHub Pages limits and production protection

The current [official GitHub Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) state a recommended 1 GB source-repository limit, 1 GB maximum published site, 10-minute deployment timeout, 100 GB/month soft bandwidth limit, and 10 builds/hour soft limit unless using a custom GitHub Actions publishing workflow. The [upload-pages-artifact documentation](https://github.com/actions/upload-pages-artifact#artifact-validation) describes the under-10-GB absolute artifact ceiling and recommends under 1 GB.

Synthetic tests verify rejection of oversized site/repository/artifact measurements, slow deployment, bandwidth without mitigation, non-custom build frequency over ten per hour, and missing artifact checksum. They do **not** measure the actual proposed release. Current go-live logs confirm actual Pages measurements are still missing.

The go-live workflow logged that protected production assets were untouched by this staging migration. However, the final release still lacks the required release-bound preservation evidence for the 54 lessons, separate IELTS 1,000-word bank, established George/Emma production audio and privacy. No merge, deployment or change to `main` was made.

## Remaining gates — all still blocking

1. Independent English-definition review: **0/1,000**.
2. Fluent Myanmar meaning review: **0/1,000**.
3. Original example grammar and Myanmar translation review: **0/1,000**.
4. Exact-sense, source-backed CEFR review: **0/1,000**.
5. Approved 1,000-entry release manifest: missing.
6. George and Emma headword/example recordings: candidate files exist, but final manifest mapping and actual listening signoff are not complete; **0 listened/signoff**.
7. Desktop/mobile browser regression bound to the exact approved manifest and production commit: missing.
8. Physical iPhone Safari review with real device/version and screen evidence: missing.
9. Actual measured GitHub Pages repository/site/artifact size, deployment duration, bandwidth estimate and checksum bound to the production commit: missing.
10. Final preservation/privacy attestations and confirmed production deployment: missing.

**Decision: remain staging-only.** The release gate must stay closed until every independent review, audio/listening, browser/device, hosting, preservation and deployment requirement has genuine evidence. Do not publish or merge to `main`.


## Additional C1 exact-sense evidence added on 2026-11-29

A fourth dated research note was added without changing either frozen JSON file:

- [C1 first-ten exact-sense, CEFR-boundary and Myanmar triage](CEFR-1000-EVIDENCE-2026-11-29-C1-FIRST-10-EXACT-SENSE-AND-MYANMAR-TRIAGE.md). It covers tasks CEFR1000-C1-0801 through CEFR1000-C1-0810: tribute, trigger, racism, signature, abortion, consistently, conversion, copyright, diverse and exclusively. It records source URLs, observation date, task/source provenance, exact POS/sense, English example alignment, Myanmar gloss observations and cautious dispositions.

Key C1 risks found: racism has Cambridge B2 and Oxford B2 signals; signature's selected handwritten-name sense is Cambridge B1; consistently has Cambridge C2 and Oxford B2 signals; diverse has Cambridge B2 and Oxford B2 signals. Tribute and conversion retain Cambridge/Oxford publisher-level conflicts. Abortion and exclusively have convergent C1 signals. Copyright has an Oxford C1 list signal and Cambridge sense confirmation without a displayed Cambridge CEFR label; trigger has an Oxford C1 verb-list signal but no Cambridge CEFR label confirmed. These are author-side research leads, not independent review or approvals. No level changes or quota replacements were made.

The note was joined to the unchanged frozen shortlist/task files by canonical task ID, headword, POS, source index and source blob SHA. It proposes Myanmar/example refinements but does not write them into the provisional entries. The existing CI evidence at the prior report head remains: structural run 46229820504 (14/14 jobs successful), independent-evidence denial run 46229820496 (controlled denial successful), and go-live documentary QC run 46229676133 (successful). These are prior-commit checks; the new note/report commit requires its own workflow run verification.


## CI verification after the C1 note/report refresh

- [Structural QA run 46234152574](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46234152574), head `bd750533a5ad08cb2b9f3e97429e6e4e1b41770d`: **14/14 jobs successful**. The fetched job records show all five Python level-specific integrity jobs, all five Node cross-level/task-ID jobs, corrupted-data rejection, audio-evidence adversarial checks, and both release-denial jobs concluded successfully; no failed steps were reported.
- [Independent evidence gate run 46234152602](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46234152602), same head: controlled-denial job concluded successfully. This confirms missing authenticated independent evidence is still rejected; it does not mean approvals exist.
- [Go-live documentary QC run 46234077340](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46234077340), head `a41e7e4fd803f1bf58d5ddedc98f94f9b78b5eb2` (the commit that added the C1 note): job concluded successfully. Its fetched step records show the C1 evidence-note audit, inventory checks, 90+ forged-evidence mutation suites, missing-real-evidence blocker report and protected-production check all succeeded. The conditional step that enforces every gate for an approved release candidate was skipped because no release candidate was approved. This was documentary QC only; no deployment occurred.

The report-only correction commit `bd750533a5ad08cb2b9f3e97429e6e4e1b41770d` did not change the frozen shortlist or review tasks. The structural and independent-evidence workflows were rerun on that exact head and both passed as stated above.


## Additional A2 exact-sense and CEFR-boundary audit — 2026-11-29

A fifth dated research note was added without changing the frozen shortlist or independent-review tasks:

- [A2 ten-word CEFR-boundary and example-alignment audit](CEFR-1000-EVIDENCE-2026-11-29-A2-TEN-CEFR-BOUNDARY-AND-EXAMPLE-ALIGNMENT-AUDIT.md). It covers canonical tasks CEFR1000-A2-0211, 0214, 0215, 0217, 0218, 0219, 0220, 0221, 0222 and 0226: company, system, case, change, enough, support, power, believe, job and order. The note records the original A2 definition/example/POS, exact source sense, publisher level, Myanmar gloss observations, source URLs and 2026-11-29 observation date.

Key findings: company, change and order have Cambridge A2 support for the selected senses. Case has Cambridge B1 situation-sense evidence versus Oxford 3000 A2 list evidence; believe has Cambridge A2 versus Oxford 3000 A1. The current senses for system (Cambridge B1), support (Cambridge B1), power-control noun (Cambridge B2) and job-paid-employment noun (Cambridge A1) are level-placement challenges. Enough is a determiner in the current example; Oxford 3000 lists the determiner at A1, while Cambridge Grammar confirms the POS but does not provide a CEFR label in the cited page. Job's distinct task/piece-of-work noun is A2, but that is not the sense used by the current definition/example. These are author-side research findings, not independent reviews or approvals; no level changes or quota replacements were made.

The note is joined to the unchanged frozen JSON files by task ID, headword, POS, source index and source blob SHA. It proposes editorial dispositions only and does not alter the provisional entries. The previous exact-head verification before adding this note found 14/14 structural QA jobs successful in run [46234308255](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46234308255) and the one-job controlled independent-evidence denial successful in run [46234308242](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46234308242), both on head `caaf19f95f7a6df36a5afa239bd60e1b77ce9f2b`. The note/report commit requires its own post-commit workflow verification.


## Additional A1 function-word and pronoun exact-sense audit — 2026-11-29

A sixth dated A1 evidence note was added without changing the frozen shortlist or review tasks:

- [A1 prepositions, negation, choice, pronouns and core verb exact-sense audit](CEFR-1000-EVIDENCE-2026-11-29-A1-PREPOSITIONS-NEGATION-CHOICE-AND-PRONOUNS.md). It covers canonical tasks CEFR1000-A1-0032 through CEFR1000-A1-0041 inclusive; headwords: `in`, `on`, `have`, `not`, `but`, `or`, `all`, `me`, `one`, `like`). The note records exact POS/sense, Cambridge Learner's Dictionary CEFR labels, Oxford 3000 A1 word/POS cross-check, source URLs, observation date, grammar/example alignment, Myanmar rendering and editorial recommendations.

Key findings: Cambridge labels the selected exact senses A1 for all ten. Oxford's official A1 list also contains all ten selected word/POS forms, but its list is broad and is not sense-by-sense approval. Two important shortlist mismatches were found: `have` is defined as own/possess but the current example “I have two sisters” expresses a family relationship rather than literal possession; `all` is defined as “the whole number or amount” (Cambridge A2 whole-amount sense) while “All students are here” selects the Cambridge A1 every-member/group sense. The note proposes an object-possession example for `have` and a narrower A1 group definition for `all`. It also records minor learner-definition simplification for `me` and `like`, while retaining the other entries provisionally.

The new note is author-side research only. All ten entries remain on editorial hold and their independent-review tasks remain pending. No source URLs, observation dates, reviewer identities, signatures, review statuses, levels, shortlist wording or approval fields were added to either frozen JSON file. These ten author-researched entries do not count as independently checked words.


## Additional A1 core verb, adjective, numeral and time audit — 2026-11-29

A seventh dated A1 evidence note was added without changing the frozen shortlist or review tasks:

- [A1 core verbs, adjective, numeral and time exact-sense audit](CEFR-1000-EVIDENCE-2026-11-29-A1-CORE-VERBS-ADJECTIVE-NUMERAL-AND-TIME.md). It covers canonical tasks CEFR1000-A1-0044 through CEFR1000-A1-0053: `good`, `know`, `see`, `two`, `want`, `go`, `need`, `here`, `day` and `work`. The note records Cambridge exact-sense evidence, Oxford 3000 word/POS cross-checks, source URLs, 2026-11-29 observation date, POS/sense distinctions, English example grammar and Myanmar gloss recommendations.

Important findings: Cambridge labels the selected senses A1 for all ten. Oxford 3000 also lists `good`, `know`, `see`, `go`, `need`, `here` and `day` at A1, but places `two number`, `want v.` and combined `work v., n.` at A2. These are publisher-list conflicts to disclose and adjudicate independently; the Oxford entries are not exact-sense explanations. The note also flags that the `day` example “Today is a busy day” may evoke an A2 working/daytime sense; `see` should use `မြင်သည်` as the primary Myanmar gloss for visual perception; `know` should avoid blending A1 information with B1 understanding; and `work` should be narrowed to the A1 paid-job verb sense. All are author-side recommendations only.

The new note is source research, not independent signoff. All ten entries remain on editorial hold and their review tasks remain pending. No shortlist or review-task field, level, reviewer identity, signature, source observation, approval or release state was changed.


## Post-audit workflow verification — both new A1 notes and report refresh

The two A1 evidence notes and the report-only refresh were checked by GitHub Actions on their exact staging heads:

- [Structural QA run 46244294697](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46244294697), head `08cb65448ffc12012d802df31e749be5a686eebb`: **14/14 jobs successful**. All five Python level-specific checks, all five Node cross-level/task-ID checks, corrupted-data rejection, audio adversarial checks and release-denial checks passed. A1 structural output was `errors: []` and `independent_approval_inferred: false`.
- [Independent evidence gate run 46244294701](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46244294701), same head: controlled-denial job successful. The gate continues to reject a release with no authenticated independent review.
- [Go-live documentary QC run 46244294672](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46244294672), same head: overall job conclusion `success`; **78 successful steps, 1 conditional step skipped, 0 failures**. The evidence-note validator passed **49 author-side notes and 238 canonical task IDs**, confirming source URLs, observation dates, provenance SHAs and non-independent scope. It is read-only and does not sign off or mutate review data. The skipped step was the explicit full-evidence enforcement branch for an approved release candidate; no candidate exists. The run recorded source-reviewed **0/1,000**, both-voice listening **0/1,000**, and actual production confirmed `False`. The protected-production/privacy check succeeded. [Blocker report artifact](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46244294672/artifacts/15302818127) was uploaded.
- After the report-only refresh to head `e2af9ad9e2213fbd439f0c1510d90d52803c428b`, [Structural QA run 46244319304](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46244319304) again passed **14/14 jobs**, and [independent evidence gate run 46244319309](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46244319309) completed its controlled-denial check successfully. The final A1 log still returned `errors: []` and `independent_approval_inferred: false`; Node cross-level output remained 200 written / 200 review tasks / 0 independently verified / release BLOCKED.

These are successful staging-integrity and fail-closed denial checks, not editorial approvals, listening signoff or release authorization. The latest verified production branch `main` HEAD remains `dca0db7aa30118ecc18350db8dc406e6cac91554`; no merge, publish or deployment was performed.

## Additional A1 exact-sense audit — 2026-11-29 (tasks 0054–0063)

A new dated source note was added on the staging branch:

- [A1 year, love, use and place exact-sense audit](CEFR-1000-EVIDENCE-2026-11-29-A1-YEAR-LOVE-USE-AND-PLACE-EXACT-SENSE-AUDIT.md). It covers canonical tasks `CEFR1000-A1-0054` through `CEFR1000-A1-0063`: `year`, `love`, `man`, `use`, `come`, `help`, `old`, `little`, `house` and `place`. The note records source URLs and 2026-11-29 observation date, frozen shortlist/task/source blob provenance, exact POS/sense, Cambridge CEFR labels, Oxford 3000 POS-level cross-checks, example alignment and Myanmar gloss observations.

Cambridge supports the selected exact A1 senses for all ten entries; the Oxford 3000 list also lists all ten selected word/POS entries at A1. No publisher-level CEFR conflict was found in this batch. Important boundaries are preserved: `year` academic-year A2 and plural “years” B1; `love` verb senses vs noun; `man` adult-male noun vs B2 generic-humanity/verb senses; `use` purpose verb vs A2 noun, B1 use-up and C2 exploit; `come` movement/arrival vs B1 position; `help` A1 help-a-person sense vs B2 make-something-easier/better; `old` A1 age/long-existence vs A2 familiar/previous/used; `little` A1 adjective vs B1 quantifier/importance and A2 adverb; `house` A1 noun vs B2 verb; and `place` A1 location noun vs A2 informal home/B1 verb.

The note proposes only targeted editorial refinements: simplify `love` to the family/friend sense selected by its example, make the `help` example state the task, use `အသက်ကြီးသော` for the grandfather context, and use `သေးငယ်သော` for the dog context. These are author-side observations only, not independent review. All ten entries remain on editorial hold. No shortlist or review-task JSON fields, CEFR levels, reviewer identities, signatures, review flags or approval fields were changed.

The note was committed as `4214fc3e7a6b647e2f55e3f14aa6baf40318e6a0`. Post-commit workflow verification for this exact note/report state is pending and must be recorded below only after actual GitHub Actions job conclusions and logs have been fetched.

## Post-note CI verification — A1 tasks 0054–0063

The exact-sense note commit `4214fc3e7a6b647e2f55e3f14aa6baf40318e6a0` was checked by GitHub Actions:

- [Structural QA run 46247553800](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46247553800): **14/14 jobs concluded success, 0 failed steps**. All five level-specific Python integrity jobs, all five Node cross-level/task-ID jobs, corrupted-data rejection, audio adversarial checks and release-denial jobs passed.
- [Independent evidence gate run 46247553794](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46247553794): controlled-denial job concluded success. The actual Node release gate still rejects missing authenticated independent evidence; no approval was created.
- The report-refresh commit `e28c72aa0db96118ddd9a450f01f410745941708` was also checked: [Structural QA run 46247582209](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46247582209) passed **14/14 jobs with no failed steps**, and [independent evidence gate run 46247582230](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46247582230) completed its controlled-denial check successfully.
- [Go-live documentary QC run 46247553825](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46247553825), triggered by the exact-sense note commit, was still in progress at the last check: 16/78 steps completed, 0 failed steps observed, and no final conclusion yet. It is not a deployment run. Its result must not be described as successful until it finishes.

The note and report commits leave the frozen shortlist and independent-review tasks unchanged. Structural and denial checks passing confirms repository integrity and fail-closed behaviour only; it does not independently approve any of the ten A1 entries or satisfy audio, device, hosting or production gates.

## Final go-live documentary QC outcome — 2026-11-29

The go-live documentary QC for the A1 exact-sense note commit completed:

- [Go-live documentary QC run 46247553825](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46247553825), head `4214fc3e7a6b647e2f55e3f14aa6baf40318e6a0): overall conclusion **success**, documentary job **success**, no failed steps. The workflow completed its research/provenance audits, adversarial rejection tests, blocker report and protected-production check. The explicit `Explicitly enforce ALL evidence if release candidate manually checked` step was **skipped** because there is no approved release candidate; the run did not authorize deployment.
- The actual job log reports source-reviewed **0/1,000**, George+Emma both-voice listening **0/1,000**, and actual production confirmed `False`.
- The fail-closed report lists these blockers: no separately approved 1,000-entry release manifest; 0/1,000 independent word-review packets; not all 200 entries per level have independent stage signoffs; no real George/Emma listening receipts; incomplete real listening verification for some/all words and example sentences; no matched desktop/mobile Chromium and WebKit regression evidence bound to the final release; no verified physical iPhone Safari and British-audio test evidence; no measured GitHub Pages hosting-limit evidence; no final preservation evidence for the 54 lessons, IELTS bank, production audio and privacy; and no formally approved release candidate.
- The production-preservation step passed: **protected production assets untouched by staging migration**. The blocker report artifact [15305001729](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46247553825/artifacts/15305001729) was uploaded (1,524 bytes; SHA-256 `751c1ac65bbba7c6f01383dcbb350bedbfe92f506ef7243cde111a1bf1e9af95`).
- On the subsequent report-refresh head `7818abc511256ea5662755ef69d01797953acda0`, [Structural QA run 46247673376](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46247673376) completed **14/14 jobs successfully, 0 failed steps**, and [independent evidence gate run 46247673327](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46247673327) completed its controlled-denial check successfully.

The go-live workflow's success means the documentary audit and fail-closed blocker reporting ran successfully; it is not a successful release-readiness result, a production deployment, or evidence that any human/device/audio gate passed. Release remains `STAGING ONLY`.


## Additional A1 exact-sense audit — 2026-11-29 (tasks 0064–0073)

An eighth dated A1 evidence note was added on the staging branch:

- [A1 give-to-big exact-sense and Myanmar triage](CEFR-1000-EVIDENCE-2026-11-29-A1-GIVE-TO-BIG-EXACT-SENSE-AND-MYANMAR-TRIAGE.md). It covers canonical tasks `CEFR1000-A1-0064` through `CEFR1000-A1-0073`: `give`, `new`, `make`, `look`, `take`, `very`, `many`, `three`, `small` and `big`. The note records source URLs, 2026-11-29 observation date, frozen shortlist/task/source provenance, exact POS/sense, Cambridge CEFR observations, limited Oxford 3000 word/POS cross-checks, example grammar and Myanmar gloss recommendations.

Key findings: the current `give` definition (“hand something to someone”) and example (“Please give me the book”) align with Cambridge A2 handover sense, whereas Cambridge A1 evidence applies to the broader “provide someone with something” sense. Oxford 3000 lists `give` verb at A1, but that word/POS list does not resolve the selected sense; this is a high-priority A1 definition/example mismatch. The note recommends an A1 provide-sense definition/example if A1 is retained, without changing the shortlist. `take` needs a destination in its example to demonstrate movement to another place; `ယူဆောင်သွားသည်` is more exact than the broad `ယူသည်` gloss for this selected sense. `many` is used as a determiner in the example, while Cambridge Essential groups the entry as pronoun/quantifier; the Myanmar gloss `များစွာသော` is a pre-nominal phrase, not a complete sentence translation. `new`, `make`, `look`, `very`, `three`, `small` and `big` have Cambridge A1 support for the selected senses. The note distinguishes the A2 senses of `big`, `small`, `look`, `give` and other multi-sense headwords.

The note was joined to the unchanged frozen shortlist and review tasks by canonical task ID, headword, POS, source index and source blob SHA. Cambridge entries were examined through indexed search extracts on the observation date; the note retains full URLs for independent reviewers to open and confirm. Oxford evidence is explicitly limited to word/POS list entries, not sense-level approval. All ten entries remain on editorial hold and their review tasks remain pending. No shortlist or review-task JSON field, level, reviewer identity, signature, review flag, approval or release status was changed.

At the prior branch head `88d1171db8e31e02f8b54e8dc863fb129c50cb44`, [Structural QA run 46247769657](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46247769657) passed 14/14 jobs and [independent evidence gate run 46247769679](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46247769679) completed its controlled-denial check successfully. [Go-live documentary QC run 46247553825](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46247553825) had a successful documentary audit with the explicit release-candidate enforcement step skipped; it reported 0/1,000 source-reviewed, 0/1,000 both-voice listened, and production not confirmed. These are prior-head checks. The new note/report commit requires its own post-commit workflow verification.


## Post-note CI verification — A1 tasks 0064–0073 and report refresh

The exact-sense note commit `5e71f9f4848d46a8d9d480facb4579d9d5e931af` and the subsequent report commit were checked by GitHub Actions:

- [Structural QA run 46250693911](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46250693911), head `5e71f9f4848d46a8d9d480facb4579d9d5e931af`: **14/14 jobs successful**. The A1 Python structural log returned `errors: []` and `independent_approval_inferred: false`. The A1 Node cross-level log reported 200 provisional written, 200 review tasks, 0 independently verified and `release: BLOCKED`. All A1–C1 Python and Node jobs, corrupted-data rejection, audio/release adversarial tests and release-denial jobs concluded success.
- [Independent evidence gate run 46250693879](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46250693879), same head: controlled-denial job successful. The note did not create independent approval.
- [Go-live documentary QC run 46250693850](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46250693850), same head: overall conclusion **success**. The evidence-note validator passed **51 author-side notes and 244 canonical task IDs**, confirmed dates/source URLs/provenance SHAs/non-independent scope, and stated read-only behavior (no shortlist/task/reviewer/approval/release fields changed). The workflow's many synthetic adversarial suites succeeded; the explicit full-evidence enforcement step was skipped because no approved release candidate exists. The actual report says source-reviewed **0/1,000**, both-voice listening **0/1,000**, production confirmed `False`. It also says the protected production assets were untouched by staging migration. [Blocker report artifact](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46250693850/artifacts/15306470329) was uploaded (1,524 bytes; SHA-256 `b221422916e002ba05c2f01656a389040fd355b98485a05ab54a02bfe0748836`).
- The subsequent report-only head `60026c500fad0acfa07e1e9cacc73ac85c03175a` also passed [Structural QA run 46250741799](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46250741799) (**14/14 jobs successful**) and [independent evidence gate run 46250741723](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46250741723) (controlled-denial job successful). The A1 structural output again had `errors: []` and `independent_approval_inferred: false`; A1 Node output remained 200 written / 200 review tasks / 0 independently verified / release blocked. The release-denial log explicitly rejected release because the independently approved manifest is missing. The negative-test job passed wrong-commit browser, wrong-manifest mobile, simulated-iPhone-vs-physical-device, hosting-limit, checksum, author-self-review, stale-signoff, exact-sense CEFR and incorrect-voice/audio cases.
  
These workflow successes confirm structural integrity, source-note provenance and fail-closed behavior only. They do not approve the A1 candidates, verify actual listening, complete physical iPhone QA or authorize deployment. The shortlist and review-task blobs remain unchanged at `475e68ae17ab97bd937e73e5ce4794e0dcd76551` and `77abf35146825f05e3e58cfdd7a73b3c7302c967`, respectively.


## Additional A1 exact-sense audit — 2026-11-29 (tasks 0074–0083)

A ninth dated A1 evidence note was added on the staging branch:

- [A1 eat-to-white exact-sense and Myanmar triage](CEFR-1000-EVIDENCE-2026-11-29-A1-EAT-TO-WHITE-EXACT-SENSE-AND-MYANMAR-TRIAGE.md). It covers canonical tasks `CEFR1000-A1-0074` through `CEFR1000-A1-0083`: `eat`, `drink`, `happy`, `friend`, `name`, `red`, `blue`, `green`, `black` and `white`. The note records source URLs, 2026-11-29 observation date, frozen shortlist/task/source provenance, exact POS/sense, Cambridge CEFR observations, selected Oxford sense/topic observations, example grammar and Myanmar gloss recommendations.

Cambridge supports the selected ordinary A1 senses for all ten. The clearest definition/example alignment issue is `eat`: the current definition describes putting food in the mouth and swallowing, but “I eat breakfast at home” selects the separate A1 “have a meal” use. `drink` is the matching A1 liquid-swallowing verb, distinct from A2 regular alcohol use. `happy` is the A1 pleased/good-mood adjective, distinct from A2 “satisfied” and “willing” patterns. `friend` is the A1 ordinary person noun, distinct from the A2 online-network noun and social-media verb. `name` is the A1 identifying noun; the naming/reporting verb uses are B1. The colour entries are A1 adjectives; their colour nouns and other uses have separate levels: `red`/ `blue`/ `green`/ `black`/ `white` noun uses are A2 in the cited Cambridge entries, while `green` environmental/grass-covered uses are B1 and `white` people-related adjective use is separately higher-level. The note also records exact Burmese refinements, especially using colour nouns `အနီရောင်`, `အပြာရောင်`, `အစိမ်းရောင်`, `အနက်ရောင်`, `အဖြူရောင်` rather than unnecessarily appending `ဖြစ်သော`.

The note is joined to the unchanged frozen shortlist and review tasks by canonical task ID, headword, POS, source index and source blob SHA. Cambridge and Oxford entries were examined through indexed extracts on the observation date; full URLs are retained for independent reviewers to open and confirm. These are author-side observations only, not independent review. All ten entries remain on editorial hold and their review tasks remain pending. No shortlist or review-task JSON field, level, reviewer identity, signature, review flag, approval or release status was changed.

The previous report head `60026c500fad0acfa07e1e9cacc73ac85c03175a` passed [Structural QA run 46250741799](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46250741799) (14/14 jobs) and [independent evidence gate run 46250741723](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46250741723) (controlled denial). The A1 0064–0073 note commit's [Go-live documentary QC run 46250693850](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46250693850) completed successfully, with the full-evidence enforcement step skipped because no approved release candidate exists; it reported 0/1,000 source-reviewed, 0/1,000 both-voice listened and production confirmed false. The new A1 0074–0083 note/report commit requires its own post-commit workflow verification.


## Additional A1 colour and everyday-activity audit — 2026-11-29 (tasks 0074–0083)

A ninth dated A1 evidence note was added on the staging branch:

- [A1 eat-to-white exact-sense and Myanmar triage](CEFR-1000-EVIDENCE-2026-11-29-A1-EAT-TO-WHITE-EXACT-SENSE-AND-MYANMAR-TRIAGE.md). It covers canonical tasks `CEFR1000-A1-0074` through `CEFR1000-A1-0083`: `eat`, `drink`, `happy`, `friend`, `name`, `red`, `blue`, `green`, `black` and `white`. It retains Cambridge/Oxford source URLs, 2026-11-29 observation date, frozen shortlist/task/source provenance, exact POS/sense distinctions, example grammar and Myanmar gloss recommendations.

Cambridge supports the selected ordinary A1 senses for all ten. The main definition/example alignment issue is `eat`: the current definition describes physical ingestion, while “I eat breakfast at home” selects the separate A1 “have a meal” use. `drink` is the ordinary A1 liquid verb, separate from A2 alcohol use; `happy` is the A1 pleased/good-mood adjective, separate from A2 satisfied/willing patterns; `friend` is the A1 ordinary person noun, separate from online-network/verb uses; `name` is the A1 identifying noun, separate from B1 verb senses. The five colour adjectives are A1, but colour nouns are A2 in the cited Cambridge entries; `green` environmental/grass-covered uses are B1, and `white` people-related adjective use is separately higher-level. The note recommends natural Myanmar colour glosses without unnecessary `ဖြစ်သော`, and preserves common-noun lower-case status rather than treating colours as named entities.

The note is author-side research only, not independent review. All ten entries remain on editorial hold and their review tasks remain pending. No shortlist or review-task JSON field, level, reviewer identity, signature, review flag, approval or release status was changed.

Post-note CI on the exact note commit `f2398ccf0f3971225d767112b3d0718ed8456c44`:
- [Structural QA run 46251036471](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46251036471): **14/14 jobs successful**.
- [Independent evidence gate run 46251036342](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46251036342): controlled-denial job successful.
- [Go-live documentary QC run 46251036459](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46251036459): overall success; **52 author-side evidence notes and 251 canonical task IDs** validated with dates, source URLs, provenance SHAs and non-independent scope. The validator was read-only and confirmed no shortlist/task/reviewer/approval/release fields changed. It reported source-reviewed **0/1,000**, both-voice listening **0/1,000**, production confirmed `False`; protected production assets were untouched. The full-evidence release-candidate enforcement step was skipped because no approved release candidate exists. [Blocker artifact](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46251036459/artifacts/15305921977) was uploaded.

## Release-gate hardening — preservation and live-deployment evidence binding

Two staging-only commits strengthen `scripts/cefr-1000-release-readiness-gate.cjs` and its synthetic adversarial tests:

- Gate commit `5d7011e36a15fb83c07e3b6c4b452b28b59ec99c` requires protected 54-lesson, IELTS-bank and production-audio preservation receipts to be bound to the exact production commit and to include matching before/after SHA-256 values. Privacy evidence must identify the checked production commit, policy version and audit scope. Production-deployment evidence must match the verified production commit and include a deployment ID, HTTPS live URL, deployment timestamp and live-verification timestamp no earlier than deployment.
- Test-fixture commit `b0b8e4aa5fd2e0300137accef1a6ea5f264c0b29` adds synthetic negative cases for a different deployment commit, missing live URL, changed 54-lesson hash and privacy evidence bound to another commit. The fixtures are temporary and synthetic only; they create no real preservation receipt, privacy approval or production deployment.
- The first structural run on the intermediate gate-only commit, [run 46251243827](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46251243827), failed because its old synthetic complete-schema fixture did not yet contain the newly required preservation/deployment fields. This was a test-fixture compatibility failure, not a production-data failure. The fixture was updated in the next commit.
- [Final structural QA run 46251267588](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46251267588), head `b0b8e4aa5fd2e0300137accef1a6ea5f264c0b29`: **14/14 jobs successful**. The adversarial log explicitly passed rejection tests for mismatched production commit, missing live URL, changed 54-lesson preservation hash, stale privacy commit, wrong-commit browser evidence, wrong-manifest mobile evidence, simulator-as-physical-iPhone, Pages size/rate/bandwidth/checksum limits, self-review, stale content signoff, wrong CEFR label and incorrect voice/audio content.
- [Go-live documentary QC run 46251267622](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46251267622), same final gate/test head: overall success. The evidence-note validator again passed **52 author-side notes / 251 canonical task IDs** and confirmed read-only behavior. It reported source-reviewed **0/1,000**, both-voice listening **0/1,000**, production confirmed `False`; it passed the protected-production-assets-untouched check. The explicit release-candidate enforcement step was skipped because no approved candidate exists. [Blocker artifact](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46251267622/artifacts/15306222720) was uploaded.

These changes close an evidence-binding gap in the readiness schema; they do not produce the required real-world receipts. The release remains blocked until actual preservation hashes, privacy evidence and a verified production deployment exist, alongside all editorial, audio, browser/device and hosting gates.


## Additional A1 exact-sense research — tasks 0084–0093 (2026-11-29)

A new source-backed research note was added on the staging branch:

- [A1 girl-to-street exact-sense and Myanmar triage](CEFR-1000-EVIDENCE-2026-11-29-A1-GIRL-TO-STREET-EXACT-SENSE-AND-MYANMAR-TRIAGE.md). It covers canonical tasks CEFR1000-A1-0084 through CEFR1000-A1-0093: girl, boy, woman, child, car, bus, train, city, country and street. The note retains Cambridge source URLs, 2026-11-29 observation date, exact POS/sense, current example, Myanmar gloss, source index and original source blob provenance.

Cambridge Dictionary's exact selected noun senses carry A1 labels for all ten. Oxford 3000 returned A1 word/POS corroboration for girl, child, city and bus; the note does not treat Oxford topic tags (such as Life stages or Geography) as CEFR word-level labels and does not infer missing Oxford entries from partial search extracts.

Editorial triage: the current car definition should include its engine and passenger seats; train's “set of connected vehicles” wording is less learner-friendly than a connected-carriages/railway definition; country should explicitly mention borders and government; Cambridge labels the natural-land/countryside sense A2 and “the country” meaning all people who live in a country C2, both separate from the selected A1 political-unit sense; street's Myanmar gloss `လမ်း` is broad, with `မြို့တွင်းလမ်း` more discriminating. The note also keeps girl distinct from woman in adult/formal contexts, separates child's age-based sense from the son/daughter relation sense, and distinguishes the A1 train noun from the B1 verb. All ten examples are grammatically sound; the note flags “The car is outside” as context-dependent and suggests a more self-contained location phrase. These are author-side recommendations, not approved edits.

The note is joined to the unchanged frozen shortlist and review tasks by canonical task ID, headword, POS, source index and source blob SHA. The shortlist blob remains `475e68ae17ab97bd937e73e5ce4794e0dcd76551`; the independent-review task blob remains `77abf35146825f05e3e58cfdd7a73b3c7302c967`. All ten entries remain on editorial hold and their tasks remain pending. No reviewer identity, signature, review flag, approval, level, audio status or release field was changed.

## Post-note CI verification — A1 tasks 0084–0093

The exact-sense note commit `a83143ebcbed9a70545527ad5f154ccfd66d463b` was checked by three GitHub Actions workflows:

- [Structural QA run 46254972549](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46254972549), exact note head `a83143ebcbed9a70545527ad5f154ccfd66d463b`: **14/14 jobs successful**. All five Python level-specific structural jobs returned `errors: []` and `independent_approval_inferred: false`. All five Node cross-level jobs reported 200 provisional entries, 200 review tasks, 0 independently verified and `release: BLOCKED`. Corrupted-data rejection, canonical task-ID swap rejection, audio adversarial checks and explicit release-denial jobs all concluded success.
- [Independent evidence gate run 46254972550](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46254972550), same head: controlled-denial job successful. Its actual assertions confirmed A1–C1 independently verified counts are all zero, claimed independent approvals are all zero, and the Node release gate remains blocked.
- [Go-live documentary QC run 46254972537](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46254972537), same head: overall conclusion `success`; **78 successful steps, 1 conditional step skipped, 0 failures**. The evidence-note validator passed **53 author-side notes and 261 canonical task IDs**, confirmed dates/source URLs/provenance SHAs/non-independent scope, and explicitly reported read-only behaviour with no shortlist/task/reviewer/approval/release fields changed. The skipped step was the explicit full-evidence enforcement branch for an approved release candidate; no approved candidate exists.

The go-live log records source-reviewed **0/1,000**, George+Emma both-voice listening **0/1,000**, and actual production confirmed `False`. It explicitly blocks for the missing independently approved manifest, real George/Emma listening receipts, physical iPhone Safari/British-audio evidence, actual measured GitHub Pages limits, final 54-lesson/IELTS/audio/privacy preservation evidence, and formal release approval. Synthetic negative tests passed for wrong production commit, missing live URL, changed 54-lesson hash, stale privacy commit, wrong-commit browser evidence, wrong-manifest mobile evidence, simulator presented as physical iPhone, Pages repository/site/artifact/bandwidth/build/deployment/checksum limits, author self-review, stale signoff, conflicting CEFR label and incorrect voice/audio content. The protected-production check passed. [Blocker report artifact](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46254972537/artifacts/15307556860) was uploaded (1,524 bytes; SHA-256 `bbdce7e0a67081c5015021f2e722295b38a1b57ba1a7bfa0a24bfffdf005e690`).

The latest technical audio candidate remains [run 46155834034](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46155834034): preflight, 16 generation shards and final assembly all succeeded, producing the 3,992-sample unreviewed George/Emma candidate artifact (73,904,115 bytes). This is not final approved-manifest mapping or listening approval; actual listening signoffs remain **0**. The prior browser regression [run 46157999098](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46157999098) is successful staging/emulation evidence only, not final approved-manifest/production-commit-bound QA and not physical iPhone Safari review.

These workflow successes verify staging integrity, research-note provenance and fail-closed denial behaviour only. They do not independently approve any candidate or authorize deployment. The production `main` HEAD remains `dca0db7aa30118ecc18350db8dc406e6cac91554`; this work did not modify `main`, merge, publish or deploy.

**Decision remains: STAGING ONLY — DO NOT PUBLISH.**


## Additional A1 exact-sense research — tasks 0094–0102 (2026-11-29)

A dated source-backed author-side note was added on the staging branch:

- [A1 table-to-from exact-sense and Myanmar triage](CEFR-1000-EVIDENCE-2026-11-29-A1-TABLE-TO-FROM-EXACT-SENSE-AND-MYANMAR-TRIAGE.md). It covers canonical tasks CEFR1000-A1-0094 through CEFR1000-A1-0102: `table`, `chair`, `door`, `window`, `pen`, `apple`, `and`, `to` and `from`. It records the 2026-11-29 observation date, Cambridge exact-sense/CEFR evidence, Oxford 3000 word/POS corroboration, source URLs, original source indices, frozen shortlist/task/source provenance, example alignment and Myanmar recommendations.

Cambridge labels the selected senses A1 for all nine. Oxford 3000 also lists the matching word/POS entries as A1: table noun, chair noun, door noun, window noun, pen noun, apple noun, and conjunction, to preposition and from preposition. Oxford word/POS entries are corroboration only, not exact-sense signoff.

Editorial findings: the current chair definition omits the back, and `ကုလားထိုင်` is more specific than generic `ထိုင်ခုံ`; window should include light, air and looking out; table's definition should explain its use; and should include phrases/clauses, not only words/ideas. The note separates chair's B2 meeting-title/verb uses, window's B1 computer sense, pen's animal-enclosure noun/literary verb, and's A2 purpose/B1 emphasis uses, to's A1 destination preposition from the separate infinitive marker, and from's A1 origin/time uses from A2 material and B2 uses. It also keeps lowercase fruit `apple` separate from the capitalized Apple company name. The nine current examples are grammatically sound and broadly select their intended senses; reviewers should still check naturalness and Myanmar translation.

The note is author-side evidence research only. All nine entries remain on editorial hold and their review tasks remain pending. No shortlist or review-task JSON field, level, reviewer identity, signature, review flag, approval, audio status or release status was changed. The shortlist blob remains `475e68ae17ab97bd937e73e5ce4794e0dcd76551`; the review-task blob remains `77abf35146825f05e3e58cfdd7a73b3c7302c967`.

The note was committed as `3f4829433c74fc461d017a40bf28c6dacfa2a9d4`. Its post-commit structural, independent-evidence and go-live documentary workflow runs are to be checked before reporting verification. Research evidence and successful CI, if any, do not constitute independent review or release approval.


## Additional A1 exact-sense research — tasks 0103–0112 (2026-11-29)

A new dated source-research note was added on the staging branch:

- [A1 with-to-where exact-sense and Myanmar triage](CEFR-1000-EVIDENCE-2026-11-29-A1-WITH-TO-WHERE-EXACT-SENSE-AND-MYANMAR-TRIAGE.md). It covers canonical tasks CEFR1000-A1-0103 through CEFR1000-A1-0112: `with`, `for`, `of`, `at`, `as`, `by`, `about`, `after`, `before` and `where`. The note records 2026-11-29 source observations, Cambridge exact-sense CEFR labels, source URLs, original source indices 103–112, frozen shortlist/task/source blob provenance, example alignment and Myanmar naturalness triage.

The selected Cambridge senses support A1 for nine candidates: `with` (company/accompaniment), `for` (intended recipient/use), `of` (possession/relationship), `at` (place/time), `as` (role/job), `about` (subject), `after` (following a time/event), `before` (earlier time) and `where` (place/position question). A material mismatch is recorded for `by`: the current A1 example “I go to work by bus” selects the method-of-transport sense, which Cambridge labels A2. The current definition also combines passive-agent and method uses. Independent reviewers must resolve the level/sense/example conflict; no frozen shortlist level was changed. The note also flags `where`'s current “question word” POS label for taxonomy review because Cambridge classifies the selected interrogative use as an adverb, distinct from its A2 conjunction use.

The note is author-side research only. All ten entries remain on editorial hold and their independent-review tasks remain pending. No shortlist or review-task JSON field, level, reviewer identity, signature, review flag, approval, audio status or release status was changed. The frozen shortlist blob remains `475e68ae17ab97bd937e73e5ce4794e0dcd76551`; the review-task blob remains `77abf35146825f05e3e58cfdd7a73b3c7302c967`; the original A1 starter blob remains `ff1e93f60828ef2f94c9146522ce94075183b0ae`.

### Parent-head CI verification and new-note runs

On parent report head `bd67575f589f297591c86cf6f88885e29c99b5c1`:
- [Structural QA run 46260623864](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46260623864): **14/14 jobs successful**. Actual A1 Python output reported `errors: []` and `independent_approval_inferred: false`; A1 Node output reported 200 provisional entries, 200 review tasks, 0 independently verified and release `BLOCKED`. All five level-specific Python and Node jobs completed successfully.
- [Independent evidence gate run 46260623850](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46260623850): controlled denial successful. Its log asserted written counts `{A1:200,A2:200,B1:200,B2:200,C1:200}`, independently verified counts all zero, claimed unverified approvals all zero, and a blocked release.
- [Go-live documentary QC run 46260597293](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46260597293): overall success; protected production assets untouched. The explicit full-evidence enforcement step was skipped because no approved release candidate exists. Success means the gate correctly denied/withheld release, not that launch requirements passed.

The new research note commit is `fbb6b2be0a32495829957599f5eef69cb8f161e2`. Its exact-head structural, independent-evidence and go-live documentary runs are `46269026912`, `46269026911` and `46269026930`; they were still in progress when this report update was prepared and must be checked separately. The current release counts remain 200 written per level, 0 independently verified per level, and all 1,000 on editorial hold. Real George/Emma listening signoffs remain 0/1,000; final approved-manifest browser/mobile evidence, physical iPhone Safari review, measured hosting evidence, preservation/privacy receipts and confirmed production deployment remain absent.

**Decision remains: STAGING ONLY — DO NOT PUBLISH.**


### Verified post-note CI — exact-sense note and report heads

The new A1 note commit `fbb6b2be0a32495829957599f5eef69cb8f161e2` has now completed all three expected workflows:

- [Structural QA run 46269026912](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46269026912): **14/14 jobs successful**. The A1 Python level check returned no structural errors and explicitly kept `independent_approval_inferred: false`; the A1 Node cross-level check reported 200 provisional entries, 200 review tasks, 0 independently verified and `BLOCKED`. The five level-specific Python/Node checks, corrupted-data rejection, controlled release-denial and audio adversarial jobs all succeeded.
- [Independent evidence gate run 46269026911](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46269026911): controlled-denial job successful; its assertions require 200 written per level, 0 independently verified per level and 0 unverified approval claims.
- [Go-live documentary QC run 46269026930](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46269026930): job conclusion `success`. The read-only note validator passed **55 author-side evidence notes / 278 canonical task IDs**, with dates, source URLs, provenance SHAs and non-independent scope; it confirmed that no shortlist, task, reviewer, approval or release fields changed. The report-only gate still records source-reviewed **0/1,000**, George+Emma both-voice listening **0/1,000**, and actual production confirmed `False`. The explicit full-evidence enforcement step was skipped because no approved release candidate exists. The production-preservation check passed. [Blocker artifact](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46269026930/artifacts/15313366439) was uploaded (1,524 bytes; SHA-256 `3a4b7bfcb1756bd62b773574932ded98a3e3707543cc0895a8bf41f143ccf51b`).

The subsequent staging-report commit `7be6cad8a631bde899af6256ecdc1258e7b8aadb` also passed [Structural QA run 46269107001](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46269107001) (14/14 jobs successful) and [Independent evidence gate run 46269107012](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46269107012) (controlled-denial job successful). These are structural and denial checks only.

The evidence note adds ten researched A1 candidates, not ten independent approvals. Per level, the inventory remains 200 written / 200 review tasks / **0 independently approved**. All 1,000 remain on editorial hold. The latest note's `by` A1/A2 mismatch is explicitly preserved for independent resolution; the shortlist and task files remain frozen.

**Decision remains: STAGING ONLY — DO NOT PUBLISH.**


### Latest staging-report head verification

The report update commit `1824327e65b7f58d1add64ce7c737bdcba2f216f` passed:
- [Structural QA run 46269313308](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46269313308): **14/14 jobs successful**. The A1 Node job reports 200 provisional / 200 tasks / 0 independently verified / `BLOCKED`; the A1 Python job reports no structural errors and does not infer independent approval.
- [Independent evidence gate run 46269313259](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46269313259): controlled-denial job successful. Its log asserts all five levels have 200 written and 0 independently verified, with 0 unverified approval claims.

At this check, staging branch head was `1824327e65b7f58d1add64ce7c737bdcba2f216f`; production `main` remained `dca0db7aa30118ecc18350db8dc406e6cac91554`. No merge, publication, main-branch modification or deployment occurred.


## Additional A1 be/do-form, cardinal-numeral and Myanmar audit — 2026-11-29

A further source-research note was added on the staging branch:

- [A1 be/do forms and cardinal numerals — exact-sense, morphology and Myanmar triage](CEFR-1000-EVIDENCE-2026-11-29-A1-BE-DO-AND-NUMERALS-EXACT-SENSE-AND-MORPHOLOGY-AUDIT.md). It covers tasks CEFR1000-A1-0119 through CEFR1000-A1-0128: `is`, `are`, `do`, `does`, `did`, `four`, `five`, `six`, `seven` and `eight`. The note records Cambridge exact-form/lemma evidence, source URLs, 2026-11-29 observation date, source indices 120–129, original starter/shortlist/task provenance, example grammar and Myanmar classifier/translation observations.

The five be/do forms have important evidence distinctions. Cambridge labels the relevant basic `be` descriptive, existence and position senses A1 and confirms `is` and `are` as paradigm forms; it does not display standalone CEFR labels on the inflected-form pages. Cambridge labels `do` main-verb action/job and auxiliary question/negative senses A1; `does` is the third-person singular present form and `did` the past form, with Cambridge Grammar confirming their question/negative constructions. The note explicitly avoids inventing separate CEFR labels for `is`, `are`, `does` or `did`.

Cambridge Learner's Dictionary explicitly labels the selected cardinal-number senses of `four` through `eight` A1. The note also flags a material lexical deduplication question: `be/is/are` and `do/does/did` are inflectional families. The release policy must decide whether quota entries are unique dictionary lemmas or intentionally separate learner grammar forms; the note does not change the quota, frozen inventory or choose replacements. Burmese triage calls out context-sensitive `ဖြစ်တယ်/ရှိတယ်`, natural classifiers (`အုပ်`, `ယောက်`, `ရက်`, `နာရီ`) and the aspect nuance in translating “Did you eat breakfast?”.

This is author-side source research only. All ten tasks remain pending independent review; no reviewer identity, signature, review field, approval flag, level or release state was changed. The frozen shortlist and review-task blobs remain `475e68ae17ab97bd937e73e5ce4794e0dcd76551` and `77abf35146825f05e3e58cfdd7a73b3c7302c967`. The evidence-note commit is `a48a43aaf36a0b0ce69fb59bd38d719aaabd80db`. Exact-head CI for this note and the following report refresh must be verified separately.

The per-level inventory remains 200 written entries / 200 pending tasks / **0 independently approved**. All 1,000 remain on editorial hold. Audio/listening, final-manifest browser/mobile, physical iPhone Safari, measured hosting, final preservation/privacy and production deployment gates remain blocked.

**Decision remains: STAGING ONLY — DO NOT PUBLISH.**


### Post-note and report-head CI verification — 2026-11-29

The new A1 morphology/numeral note commit `a48a43aaf36a0b0ce69fb59bd38d719aaabd80db` completed:
- [Structural QA run 46272896027](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46272896027): **14/14 jobs successful**. The A1 Python structural log returned `errors: []` and `independent_approval_inferred: false`; the A1 Node job reported 200 provisional entries, 200 review tasks, 0 independently verified and `BLOCKED`. All five CEFR-level Python checks, all five Node cross-level checks, corruption rejection, audio adversarial checks and controlled release denial completed successfully.
- [Independent evidence gate run 46272896076](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46272896076): controlled-denial job successful. This validates that missing human evidence continues to block; it does not create approvals.
- [Go-live documentary QC run 46272896161](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46272896161): job conclusion `success`. The actual log reports 56 author-side notes / 288 canonical task IDs validated, source-reviewed **0/1,000**, both-voice listening **0/1,000**, production confirmed `False`, no verified physical iPhone Safari evidence and no actual measured Pages-limit evidence. The protected-production check passed. The conditional full-evidence enforcement step did not run because there is no approved release candidate. This is a successful documentary denial/readiness audit, not a release pass.

The subsequent report-refresh commit `2559a23dc3273f502e461ccd9e70eb46385e7d44` completed:
- [Structural QA run 46272957557](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46272957557): **14/14 jobs successful** on the exact report commit.
- [Independent evidence gate run 46272957496](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46272957496): controlled-denial job successful. Its log asserts 200 written entries in every level, 0 independently verified in every level, 0 unverified approval claims, and a blocked release.

The successful workflow conclusions mean the staging safeguards and controlled-denial paths passed; they do not mean the vocabulary was independently reviewed. No go-live, merge, publication or deployment occurred.


## Additional A1 numerals, colour adjectives and time-word POS audit — 2026-11-29

A further dated source-research note was added on the staging branch:

- [A1 nine-to-tomorrow: cardinal numbers, colour senses and time-word POS audit](CEFR-1000-EVIDENCE-2026-11-29-A1-NINE-TO-TOMORROW-COLOUR-AND-TIME-TRIAGE.md). It covers tasks CEFR1000-A1-0129 through CEFR1000-A1-0138: `nine`, `ten`, `yellow`, `pink`, `orange`, `brown`, `grey`, `purple`, `today` and `tomorrow`. It retains source URLs, observation date, source indices 130–139, frozen JSON provenance, exact POS/sense observations and Myanmar example/classifier triage.

Key findings:
- Cambridge and Oxford both support A1 for the cardinal-number senses `nine` and `ten`.
- Cambridge supports A1 for the selected colour-adjective senses of `yellow`, `orange`, `brown` and British `grey`; it labels `orange` fruit noun A1 but colour noun A2, `yellow` colour noun A2 and `grey` colour noun A2. Those POS/sense distinctions must remain separate.
- Cambridge labels the selected `pink` and `purple` colour adjectives A2, while Oxford's A1 list/topic evidence places them at A1. These are explicit publisher-level conflicts requiring independent adjudication; no automatic level change was made.
- The current `grey` example “The sky is grey today” can be read as the separate cloudy/dull weather sense, so the note recommends an object example such as “The car is grey”.
- The current `today` POS is `adverb`, but its example “Today is Monday” uses `today` as an uncountable noun subject. Cambridge and Oxford both document the noun/adverb distinction. The note recommends either an adverbial example (“I am busy today”) or a POS correction/dual-pattern record.
- `tomorrow` remains an A1 adverb in the current “We have class tomorrow” example. Burmese numeral translations should use noun-specific classifiers rather than treating `ခု` as universal.

The research note commit is `2524969af6c57b3828959e66234a6a6d0c0697a1`. The frozen shortlist/task files were not modified; all ten tasks remain pending and all ten entries remain on editorial hold. No reviewer, reviewed field, approval, CEFR adjudication or release state was changed.

Inventory remains 200 written entries and 200 pending review tasks in each of A1, A2, B1, B2 and C1; independently approved remains 0 in every level. British George/Emma final-manifest listening, matched final-manifest browser/mobile regression, physical iPhone Safari, actual measured hosting limits, final preservation/privacy receipts and confirmed production deployment remain blockers.

**Decision remains: STAGING ONLY — DO NOT PUBLISH.**


### CI verification for A1 colour/time note and report refresh — 2026-11-29

Research note commit `2524969af6c57b3828959e66234a6a6d0c0697a1`:
- [Parallel structural QA run 46273484854](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46273484854): all 14 jobs concluded `success`; A1 Python structural log showed `errors: []` and `independent_approval_inferred: false`. The level-specific Node output remained 200 provisional / 200 tasks / 0 independently verified / `BLOCKED` for each level.
- [Independent evidence gate run 46273484720](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46273484720): authenticated-evidence-missing denial job concluded `success`; logs retained 200 written and 0 independently verified for each level.
- [Go-live documentary QC run 46273484783](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46273484783): documentary gate concluded `success`. The log explicitly passed the A1 noun-subject time-word regression (“Today is Monday” must not silently pass as an adverb example), and checked the Pages quota guard and false-ready-flag denial. It reported source-reviewed 0/1,000, both-voice listening 0/1,000, actual production confirmed `False`, no verified physical iPhone Safari/audio evidence, no measured Pages hosting evidence, and protected production assets untouched. The success is a successful blocked-staging audit, not a release approval.

Report-refresh commit `ca23619a14085b8c0d00fce6f9a36b3b88a43ef0`:
- [Parallel structural QA run 46273509237](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46273509237): all 14 jobs concluded `success`; the five level-specific Python structural checks and five Node level checks were successful, including canonical task-order corruption rejection. Actual A1/A2/B1/B2/C1 Node log outputs each stated 200 provisional, 200 review tasks, 0 independently verified and `BLOCKED`.
- [Independent evidence gate run 46273509226](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46273509226): controlled-denial job concluded `success`; log asserted 200 written, 0 independently verified and 0 unverified approval claims in every level.

No independent reviewer, audio listening, physical-device or production deployment evidence was created by these workflow runs. No release candidate was promoted; no merge, publication or deployment occurred.


## Additional C1 exact-sense and publisher-level boundary audit — 2026-11-29

A new author-side research note was added on the staging branch without changing the frozen shortlist or review-task files:

- [C1 second exact-sense, CEFR-boundary and Myanmar triage](CEFR-1000-EVIDENCE-2026-11-29-C1-SECOND-LEVEL-CHALLENGES.md). It covers canonical tasks CEFR1000-C1-0820, 0828, 0832, 0835, 0837, 0839, 0840 and 0841: suspension, charter, discipline, invasion, regulatory, integration, integrity and interpretation. Each record was matched against the frozen shortlist and separate review-task inventory by task ID, headword, POS, source index and source blob SHA. The note records publisher URLs, the 2026-11-29 observation date, selected-sense distinctions, British-English example grammar, Myanmar meaning refinements and conservative editorial dispositions.

Key findings:
- **Convergent C1 evidence:** integration — Cambridge C1 for the exact combining sense and Oxford 5000 C1 for the noun.
- **Strong C1 placement challenge:** invasion — Cambridge B2 for the exact military sense and Oxford 5000 B2 noun.
- **Cross-publisher conflicts:** integrity — Cambridge C2 exact moral-honesty sense versus Oxford 5000 C1 noun; interpretation — Cambridge C2 exact explanation sense versus Oxford 5000 B2 noun.
- **B2 challenge with sense nuance:** discipline — Oxford 5000 B2 noun and Cambridge B2 for external behavioural control, while the shortlist example selects the separate self-control sense, which Cambridge does not level-label.
- **C1 word/POS support but no inspected Cambridge exact-sense CEFR label:** suspension, charter and regulatory. The note does not transfer a topic tag or a different sense's label to the selected sense.
- Myanmar/example triage narrows discipline to self-discipline, makes invasion explicitly military, avoids the permission ambiguity in suspension, removes repetition from integration, and distinguishes moral integrity from technical/data integrity.

The note is author-side research only. It does not populate independent-review task evidence fields or alter the shortlist, review tasks, CEFR levels, reviewer identity, signatures, review flags, approval flags, audio status or release state. All eight tasks remain pending independent review; all eight entries remain on editorial hold. No independent approval is claimed. The original starter's historical WordNet provenance remains unverified; no WordNet-derived level was used in this pass.

The research-note commit is `09b94fc9f26095d592eab997c92e383c00453a1a`. Exact-head structural, independent-evidence and any applicable go-live documentary workflows must be checked before this report is treated as CI-verified. The inventory remains 200 written entries and 200 pending review tasks per level, with 0 independently approved in every level. George/Emma actual listening, approved-manifest desktop/mobile regression, physical iPhone Safari review, measured Pages limits, final preservation/privacy attestations and confirmed production deployment remain release blockers.

**Decision remains: STAGING ONLY — DO NOT PUBLISH.**


### Exact-head CI verification — C1 second evidence note and report refresh (2026-11-29)

The new C1 source-research note commit `09b94fc9f26095d592eab997c92e383c00453a1a` completed all three applicable workflows:

- [Parallel structural QA run 46277068485](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46277068485): **14/14 jobs successful**. The C1 Python structural log returned `errors: []` and `independent_approval_inferred: false`. The C1 Node cross-level log reported 200 provisional entries, 200 review tasks, 0 independently verified and `BLOCKED`. The adversarial audio/release suite passed its negative tests for mismatched headword audio, voice mismatch, invalid audio, false human review, conflicting CEFR evidence, simulated iPhone evidence, wrong-manifest browser evidence and production-commit mismatch.
- [Independent evidence gate run 46277068438](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46277068438): controlled-denial job concluded `success`; the gate did not infer independent approvals.
- [Go-live documentary QC run 46277068470](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46277068470): **79/79 steps concluded successfully**. The evidence-note validator accepted **58 author-side notes / 306 canonical task IDs**, including the new C1 note, with dates, source URLs, provenance SHAs and non-independent scope. Its source-research and adversarial audit steps completed; the report-only gate still records source-reviewed **0/1,000**, George+Emma both-voice listening **0/1,000**, and actual production confirmed `False`. The actual blocker log states:
  - no separately independently approved 1,000-entry release manifest;
  - no real George/Emma listening receipts;
  - no matched desktop/mobile Chromium and WebKit regression evidence;
  - no verified physical iPhone Safari and British-audio test evidence;
  - no actual measured GitHub Pages hosting-limit evidence;
  - no final preservation evidence for the 54 lessons, separate IELTS bank, established audio and privacy.
  
  The conditional step enforcing all release evidence was **skipped** because no approved release candidate exists. The production-protection step passed and logged that protected production assets were untouched. This is successful documentary denial/readiness QC, not a release pass. [Blocker artifact 15316122502](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46277068470/artifacts/15316122502) was uploaded (1,524 bytes; SHA-256 `694e2d3d98a86e70327102a823ccf522abf7374365ab4bad1bd0da0c7f8e9f42`).

The subsequent staging-report commit is `e476db51ff1da3b588c4fed1bb0e993427ee1ef5`:

- [Structural QA run 46277072216](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46277072216): **14/14 jobs successful**. The C1 Python check returned no errors and did not infer independent approval; the C1 Node check retained 200 provisional / 200 tasks / 0 independently verified / `BLOCKED`. All five level-specific structural checks, all five Node cross-level checks, corrupted-data rejection and audio/release adversarial checks completed successfully.
- [Independent evidence gate run 46277072189](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46277072189): controlled-denial job concluded `success`. Its actual log asserts 200 written and 0 independently verified in each of A1, A2, B1, B2 and C1, with 0 unverified approval claims.

After these commits, the staging branch head is `e476db51ff1da3b588c4fed1bb0e993427ee1ef5`; production `main` remains `dca0db7aa30118ecc18350db8dc406e6cac91554`. The frozen shortlist and task blobs are unchanged. Per level the inventory remains 200 written / 200 unique headwords / 200 pending tasks / **0 independently approved**. The eight newly researched C1 tasks remain pending with no reviewer assigned, no review flags and `approval: false`.

**Decision remains: STAGING ONLY — DO NOT PUBLISH.** No merge, publication, production change or deployment occurred.
