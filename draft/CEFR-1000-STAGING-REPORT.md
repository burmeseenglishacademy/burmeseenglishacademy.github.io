## 7 December 2026 continuation — A1 `read` verb exact-sense distinction

- Added author-side packet `draft/CEFR-1000-EVIDENCE-2026-12-07-A1-READ-VERB-A1-A2-SENSE-DISTINCTION.json` (commit `6e70eb86e8039087c629d5a25e98f2370f3b6bb6`).
- Cambridge Learner's Dictionary and Cambridge Essential classify the written-words-understanding verb sense as A1; Cambridge separately classifies saying written words aloud as A2. This distinction matters because the shortlist's A1 entry is the understanding sense, not oral reading. Oxford's observed verb entry supports the written-word sense but has no explicit CEFR label in the retrieved entry.
- Existing example `I read a book every night.` is grammatical and selects the ordinary comprehension sense. Myanmar gloss `ဖတ်သည်` remains provisional; fluent Myanmar review is still required. A candidate alternative example is recorded only for human review.
- Updated task `CEFR1000-A1-0031` with source URLs, observation date 2026-12-07 and author-side note (register commit `d7c8a37ea76837f5403e978cbb885ac3079d7a10`). All review dimensions remain PENDING; reviewer null; approval false; editorial hold unchanged. Research is not independent signoff.
- Actual Actions audit for prior branch head `3c38428804521d854e3bc229a573915afcd2887c`: [fail-closed QA run 47763817843](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47763817843) completed FAILURE. Five level structural jobs A1–C1 succeeded. Research-integrity failures include stale frozen-source assertions. A1 education/social noun job 146445170471 log shows tests hard-code empty source URL fields for several tasks and frozen shortlist/task SHA mismatch; the failure is in provenance fixtures, not a reason to erase real author-side source leads. No validator was weakened.
- Register commit `d7c8a37ea76837f5403e978cbb885ac3079d7a10` and packet commit `6e70eb86e8039087c629d5a25e98f2370f3b6bb6` have not yet been assigned a verified push-triggered CI conclusion at report-writing time.

## 7 December 2026 continuation — A1 `thank` verb publisher CEFR conflict

- Added dated author-side evidence packet `draft/CEFR-1000-EVIDENCE-2026-12-07-A1-THANK-VERB-OXFORD-CAMBRIDGE-CONFLICT.json` (evidence commit `884f0be53a8c64262da4ffa272b9159ceae90539`).
- Material finding: Cambridge Learner's Dictionary and Cambridge Essential English Dictionary classify the transitive verb `thank` as A2; Oxford 3000 lists `thank v.` at A1. Cambridge separately labels `thanks` and `thank you` exclamations A1. Those are different lexical entries/POS and cannot be used to erase the verb-level publisher conflict.
- Cambridge Grammar Today documents `thank + object`, commonly followed by `for + noun/-ing`, and distinguishes the verb from the exclamations. The provisional example `I thank my teacher.` is grammatical but formal/habitual; `I thanked my teacher for her help.` is recorded only as an original candidate for independent review. Myanmar register and naturalness remain unreviewed.
- Review task register update commit: `a714232f854f2163323ac33f2c2ee4237af1c7af`. Task `CEFR1000-A1-0020` remains `PENDING_INDEPENDENT_REVIEW`; reviewer identity/signature null; approval false; editorial hold true.
- Push-triggered workflow lookup for register commit `a714232f854f2163323ac33f2c2ee4237af1c7af` returned no runs at audit time. No CI PASS is claimed. This research is author-side, not independent verification. WordNet lineage and exhaustive named-entity screening remain unverified.

## 7 December 2026 continuation — B1 `independent` exact-sense mismatch

- Added author-side research packet `draft/CEFR-1000-EVIDENCE-2026-12-07-B1-INDEPENDENT-ADJECTIVE-EXACT-SENSE.json` and notes `.md`. Cambridge Learner's Dictionary explicitly labels the self-sufficiency/NOT HELPED adjective sense B1 and NOT RULED B2; Cambridge English separately labels NOT INFLUENCED B2. Oxford distinguishes person, country and separate/not-influenced senses; its topic tags are not treated as interchangeable with Cambridge CEFR sense labels.
- Material mismatch: the provisional B1 definition “Not controlled by another person or organisation” selects Cambridge's B2 NOT RULED sense; “The team made an independent decision” can select B2 NOT INFLUENCED. A candidate B1 self-sufficiency definition/example and provisional Myanmar gloss are recorded for human adjudication only. No shortlist edit, level move, or duplicate headword was made.
- Evidence URLs observed 2026-12-07: https://dictionary.cambridge.org/us/dictionary/learner-english/independent ; https://dictionary.cambridge.org/us/dictionary/english/independent ; https://dictionary.cambridge.org/dictionary/essential-british-english/independent ; https://www.oxfordlearnersdictionaries.com/definition/english/independent_1 . Research is author-side, not independent verification. Exhaustive WordNet and named-entity screening are not claimed.
- Evidence packet commit: `3e9e33005c44b697c3263b8a30169bfd24fa7ef3`; notes commit: `1ad9821e2998bbb694dceb26caedb5744a3abb2f`; review-task register commit: `7b2aab437a283816028e22e3436e141254a2e196`.
- The register still has 1,000 tasks. Task `CEFR1000-B1-0402` remains `PENDING_INDEPENDENT_REVIEW`; reviewer identity/signature null; approval false. All shortlist holds and flags remain unchanged.
- Push-triggered workflow runs queried for register commit `7b2aab437a283816028e22e3436e141254a2e196`: none returned at audit time. CI status for these changes is therefore not yet verified; no PASS claimed.

# CEFR-1000 staging report

**Current snapshot:** 2026-12-07; branch head at audit: `12ff8c4dd489fa3d603c59f63d9dfebe21e55e3d`.
**Branch:** `cefr-5000-bilingual-qa-staging`
**Scope:** user-approved 1,000-word CEFR A1–C1 project only; not the superseded 5,000-word plan.
**Release state:** `STAGING_HOLD_NOT_RELEASE_READY`

## Current verified snapshot — 7 December 2026

- Canonical shortlist blob: `475e68ae17ab97bd937e73e5ce4794e0dcd76551`; 1,000 entries total.
- Review-task register: 1,000 tasks. Per-level recount from the canonical shortlist and task file: A1 200, A2 200, B1 200, B2 200, C1 200.
- Exact level/headword/POS keys: 1,000 unique; duplicate keys: 0.
- All 1,000 shortlist entries retain `editorial_hold: true`; all retain `release_approved: false`. All 1,000 review tasks remain pending; independent checks 0 and independent approvals 0 at every level.
- Separate AI Review Register snapshot: 105 AI-assisted assessments (A1 20, A2 15, B1 20, B2 10, C1 40); all 105 HOLD, 895 pending, 0 AI PASS. AI review is explicitly non-independent and does not change the 0 human-independent checks/approvals.
- The task register contains the existing 7 December author-side `empire` conflict note (task `CEFR1000-B2-0615`). Cambridge English labels the political/business senses C1, while Oxford 5000 places the noun at B2 and Oxford tags the political sense History B2. Preserve this publisher/methodology conflict for independent adjudication; do not move or approve the shortlist entry. Its candidate wording is not an approved replacement.
- Source leads and observation dates are author-side research only; they are not direct publisher verification or independent signoff.

### Latest inspected Actions evidence

- [Fail-closed QA run 47700792516](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47700792516), head SHA `12ff8c4dd489fa3d603c59f63d9dfebe21e55e3d`: **FAILURE**. Job-level inspection: 44 jobs; 11 SUCCESS and 33 FAILURE. The five parallel A1–C1 structural jobs and whole-manifest structural job succeeded. The human evidence/production release gate failed as intended because the required real evidence is absent. Multiple historical source-tranche validators also failed on frozen snapshot/provenance assertions.
- [Independent evidence gate run 47700769480](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47700769480): **SUCCESS** means the staging-only negative gate completed successfully; it does not mean any vocabulary item was independently approved.
- [AI review-register integrity run 47700769531](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47700769531): **FAILURE**, frozen input/source binding validation.
- [AI-reviewed release-readiness run 47700769475](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47700769475): five structural jobs SUCCESS; AI source-binding job FAILURE; final release evidence gate SKIPPED.
- [Five-level structural workflow run 47700769476](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47700769476): five structural jobs SUCCESS, but multiple source-packet integrity jobs FAILURE. Structural pass does not override provenance failures.
- [Staging structural QA run 47700769477](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47700769477): five structural jobs and adversarial preflight SUCCESS; provisional evidence provenance job FAILURE.
- [Go-live evidence QC run 47700769614](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47700769614): **FAILURE** at author-side provenance evidence validation; no deployment.

### Release blockers remain

Independent English, Myanmar, example and source-backed CEFR review: 0/1,000 each. Historical WordNet lineage and exhaustive named-entity/canonical-form screening remain incomplete. Final George/Emma audio generation and actual full-listening signoff are incomplete; no physical iPhone Safari evidence; final browser/mobile regression is incomplete; GitHub Pages build/artifact/bandwidth headroom has not been measured; production-preservation hashes are not confirmed; production deployment is not confirmed. Keep the release fail-closed and staging-only.

No merge, publication, main-branch change or production deployment was performed. The 54 production lessons, separate IELTS 1,000-word bank and established George/Emma production audio remain protected.

---

# CEFR-1000 staging report

**Latest update:** 2026-12-07 (A1 `good` exact-sense research, canonical recount, and job-log audit of run 47675953894; no independent review claimed)
**Branch:** `cefr-5000-bilingual-qa-staging`  
**Scope:** user-approved 1,000-word CEFR A1–C1 project only; not the superseded 5,000-word plan.  
**Release state:** `STAGING_HOLD_NOT_RELEASE_READY`


## 7 December 2026 staging continuation — author-side A1 exact-sense evidence

- Latest author-side research: A1 `good` adjective, task `CEFR1000-A1-0044`; packet `draft/CEFR-1000-EVIDENCE-2026-12-07-A1-GOOD-ADJECTIVE-EXACT-SENSE.json` and accompanying Markdown note. Cambridge Learner's Dictionary search-index evidence separates A1 pleasant/enjoyable, high-quality, successful/able, and kind/helpful senses from A2 suitable/satisfactory and B1 morally-right senses. The current example “That is a good idea” risks the A2 suitable reading; “We had a good time at the park” is recorded only as an A1 example candidate. Myanmar wording remains provisional. No independent review or approval is claimed.
- Evidence packet commit: `9b4b854ace533fbc2990b6c789ec014db9d3f426`; notes commit: `166a1da66f1ac543e1463dc2c30940b14da68f79`; review-task register commit: `5be719d3410f50066836573be1a0eac61202183b`.
- Canonical recount after the register update: A1–C1 each have 200 written entries and 200 review tasks; each level has 200 editorial holds, 0 independently checked and 0 approved. Total 1,000 entries, 1,000 tasks, 1,000 unique level/headword/POS keys, 0 duplicate keys. The register contains 497 source-URL references across 379 unique URLs. These source leads are author-side evidence, not independent checks.
- Actual Actions run [47675953894](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47675953894), commit `58a4e2e85bc8e5540203c538316851c198f0844f`: **failure**, 29 jobs; 11 success and 18 failure. All five parallel A1–C1 structural jobs succeeded. Failures include the shared provenance audit (32 evidence-note provenance failures), frozen task/register SHA mismatches in A1/B1/C1 tranche tests, stale fixture expectations, and additional A2/B1/B2/C1 evidence validators. Several adversarial tests passed before their subsequent audit step failed; this does not make the job successful.
- The shared provenance log specifically flags missing 40-character source/provenance SHA markers in numerous Markdown evidence notes, missing explicit author-side/non-independent scope labels in some notes, a missing source URL in one note, and date/source-lead mismatches for A1 tasks 0021 and 0024. The A1 article adversarial suite passed 16/17 tests; its baseline failed on current review-task inventory SHA and frozen input SHA map mismatch. The B1 cross-publisher suite passed 31/33; two packet checks failed because the frozen review-task blob pin is stale. These frozen pins must be reconciled with immutable snapshots deliberately, not bypassed or weakened.
- This run predates the latest A1 `good` evidence/register commits. No push-triggered CI result for those latest commits has been verified yet. Staging only; no merge, publication, production deployment, or main-branch change.

## Written and independently checked counts

“Written” means the provisional first-pass shortlist entry is present. It does not mean the entry is correct or approved.

| Level | Written shortlist | AI reviewed | AI HOLD | AI PASS | Independent checks completed | Independently approved | Author-side source-lead tasks |
|---|---:|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 20 | 20 | 0 | 0 | 0 | 73 |
| A2 | 200 | 15 | 15 | 0 | 0 | 0 | 16 |
| B1 | 200 | 20 | 20 | 0 | 0 | 0 | 15 |
| B2 | 200 | 10 | 10 | 0 | 0 | 0 | 23 |
| C1 | 200 | 40 | 40 | 0 | 0 | 0 | 59 |
| **Total** | **1,000** | **105** | **105** | **0** | **0** | **0** | **186** |

The separate AI Review Register now contains **105 source-packet-bound AI assessments**: A1 20, A2 15, B1 20, B2 10 and C1 40. All 105 remain **HOLD**; 895 remain pending AI review; AI PASS 0; release-eligible 0. AI review is author-side assistance only and does not count as independent checking or approval.

## Previously verified CI before the C1 fourth tranche — 2 December 2026

- [AI review-register integrity run 46836657694](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46836657694) — **success** on commit `35df31887b63a27c68596e77e39e326f1859cb8d`. The source-bound validator reported 75 AI assessments (75 HOLD, 0 PASS), 925 pending, and no human/release approvals. The AI-register adversarial suite passed 32 tests; B2 28; A1 common-verb 32; A2 cross-publisher 47; B1 next-tranche 24; C1 cross-publisher 10; C1 third-tranche 13. Both C1 third-tranche audit and B1 source audit passed.
- [AI-reviewed release-readiness run 46838827400](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46838827400) — **success** on commit `2f86ffec6db96bbce4cd880503d7057c60658c7c`. AI source-binding integrity, all five parallel A1–C1 structural jobs and the AI-profile staging-only assertion passed. The final AI-reviewed release evidence gate was **skipped** because this was a push/preflight run, not an authorized final verification.
- [Five-level staging structural QA run 46836316353](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46836316353) — **success** on commit `f6fae93b78af71d0bab2fb032bcd903f957b4213`.
- [Intermediate AI release workflow run 46836786132](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46836786132) failed because the workflow referenced C1 next-tranche test/audit files that do not exist. Those nonexistent targets were removed; the corrected workflow run 46837064953 passed.

These runs predate the current C1 fourth-tranche integration and validate an earlier 75-assessment snapshot. They are historical evidence only; they do not establish that the new fourth-tranche audit/tests or 85-assessment register have passed CI.

The latest C1 third-tranche audit now explicitly requires the packet to retain limitations that historical WordNet lineage is unrecovered, named-entity/homonym screening is not exhaustive, and independent human/audio/device/release signoff is not claimed. The B1 next-tranche audit's stale global count assertion was corrected from 65/935 to 75/925. The C1 third-tranche tests and audit were added to the AI-register workflow; C1 next- and third-tranche evidence checks are included only where actual scripts/tests exist.

**Current release blockers remain:** 895 AI assessments pending; all 105 completed AI assessments held; 0 independently checked/approved; no final shortlist George/Emma audio candidates or ASR verification; no physical iPhone Safari evidence; no final-manifest browser regression; no measured Pages artifact/build/bandwidth headroom; no formal production-preservation hash receipt; no production deployment. Automated browser simulations do not establish physical iPhone testing.

## AI-reviewed profile boundary: vocabulary review versus device/audio signoff — 2 December 2026

The AI-reviewed first-release choice removes independent human vocabulary review as a launch prerequisite; it does **not** waive the user's separate real-audio-listening or physical-iPhone requirements. The policy and validator now make this distinction explicit:

- AI vocabulary assessment remains author-side and non-independent. The public label must be **AI-reviewed**; no human vocabulary approval is claimed.
- A real listener must sign off all **3,992 unique George/Emma MP3 files** covering **4,000 headword/example voice-use slots**, with reviewer identity, timezone-aware timestamp, evidence URL and SHA-256.
- A separate **physical iPhone Safari** review is mandatory (not simulator), with device model, iOS/Safari versions, tester, date, routes, pass/fail results and evidence URL/SHA-256.
- The AI release validator now rejects a release candidate if either signoff is missing. Machine ASR and mobile WebKit cannot substitute for those checks.

[AI-reviewed release-readiness run 46838827400](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46838827400) passed the updated source-binding/no-approval checks, all five level-structure jobs and the staging-only fail-closed assertion. Its AI release test suite passed 17 tests, including synthetic full-evidence acceptance, missing signoff/device negatives, incomplete 3,992-file/4,000-use listening coverage, and incomplete iPhone route coverage. The final release evidence gate was skipped, as expected for a staging push. No real listening or physical iPhone signoff is present yet. The preceding run [46838548549](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46838548549) exposed two synthetic-test-fixture omissions after the stricter listening-coverage gate was added; the fixture was corrected in commit `0c7fd4a7acb2fc134be319d82c427d175f1bc026`, and run 46838827400 passed.


The current review-task file contains 1,000 tasks. After the 6 December A1 `but` update, it contains 453 source-URL references (343 unique URLs) across 180 tasks. Per-level source-lead task counts are A1 67, A2 16, B1 15, B2 23 and C1 59; URL references are A1 202, A2 36, B1 17, B2 54 and C1 137. These are author-side research leads only, not independent verification. All 1,000 entries remain on editorial hold.

## Substantive research added this run

A dated 10-record B2 second-tranche research packet was added:

- `draft/CEFR-1000-EVIDENCE-2026-12-01-B2-SECOND-TRANCHE-EXACT-SENSE-TRIAGE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-01-B2-SECOND-TRANCHE-EXACT-SENSE-TRIAGE.md`

Five entries have Cambridge B2 exact-sense alignment leads: **client, incident, expansion, significantly, widely**. Five are challenged by lower-level or sense-specific evidence: **sight (B1), manage (B1), quit (B1), attractive (A2 visual sense versus a separate B2 interesting/useful sense), height (Oxford A2 measurement-topic marker)**.

Important editorial observations:
- **incident:** the current example's “the incident” is grammatical but assumes a previously identifiable event; “an incident” is more self-contained for first mention.
- **significantly:** `သိသိသာသာ` is natural for degree/amount; `အရေးပါသော အတိုင်းအတာဖြင့်` may add an unintended importance nuance.
- **attractive:** the current packaging-design example selects the visual A2 sense, not the separate B2 “interesting or useful” sense.
- **height:** the current definition and box-measurement example use a basic measurement sense with Oxford A2 topic markers.
- **manage:** the current example correctly uses `manage + to-infinitive`; the selected Cambridge sense is B1.
- **quit:** the Myanmar gloss combines leaving a job and stopping an activity; the example uses the job sense only.

The Oxford 5000 PDF was directly opened and lists **expansion** as a B2 noun. Cambridge and Oxford dictionary-page opens returned HTTP 403; their search-index extracts are retained with per-observation provenance and are not claimed as direct page inspection. No third-party CEFR labels were used. The research packet records source URLs, observation dates and exact label scope. The review-task JSON was updated with the source URLs and date for the ten corresponding tasks; all review dimensions remain `PENDING`, reviewer identities remain null, approvals remain false and editorial holds remain unchanged.

Additional author-side safeguards:
- `scripts/qa/audit_cefr1000_b2_second_tranche.py`
- `tests/test_cefr1000_b2_second_tranche.py`
- A parallel `b2-second-tranche-research-integrity` GitHub Actions job was added to `.github/workflows/cefr-1000-release-readiness.yml`.
- The audit pins the frozen shortlist/task blobs, exact task IDs, source URLs/labels, shortlist bilingual/example snapshots, observation dates, WordNet and named-entity non-claims, and pending review state. It cannot write or promote approvals.

## Additional substantive A1 research added this run

A dated ten-record A1 food/animal exact-sense packet was added:

- `draft/CEFR-1000-EVIDENCE-2026-12-01-A1-FOOD-AND-ANIMAL-EXACT-SENSE-TRIAGE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-01-A1-FOOD-AND-ANIMAL-EXACT-SENSE-TRIAGE.md`

The records are **bird, cow, fish, bread, egg, milk, potato, soup, banana, rice**. Official Cambridge search-result extracts show A1 for all ten selected noun senses. The official Oxford 3000 by CEFR level PDF was directly opened and lists all ten as A1 nouns; extracted PDF lines are pinned per record (bird 86, cow 179, fish 299, bread 104, egg 235, milk 487, potato 622, soup 732, banana 60, rice 661). Oxford evidence is headword/POS corroboration only, not proof for every sense. All ten Cambridge page opens returned HTTP 403, so those observations remain search-index extracts with direct page access NOT_CONFIRMED.

Important bilingual, grammar and sense observations:
- **cow:** current Myanmar `နွား` may be broader than the female-animal meaning; a fluent reviewer should decide whether `နွားမ` is required.
- **fish:** the selected A1 record is a noun; Cambridge separately shows A1 animal/food noun senses and a B1 fishing verb.
- **egg:** the A1 food noun must remain separate from the Cambridge B2 biological/embryo noun sense.
- **milk:** the current English definition says it is produced by animals, while Cambridge's A1 noun sense also includes human milk.
- **rice:** `ဆန်` is uncooked rice and `ထမင်း` is cooked rice; the current example selects cooked rice.
- **bread, milk, rice, soup:** countability needs to be kept clear; the first three are uncountable in the selected general food senses, and soup is normally uncountable.
- **potato:** “The potato is hot.” is grammatical but assumes a known potato; a more self-contained example may be preferable.
- **bird** and **cow** have separate informal/register-marked meanings; **fish** and **milk** have other POS senses. These must not be merged into the selected A1 noun meanings.

The Oxford CEFR explanation states that CEFR grades language skills, not individual vocabulary items; Oxford aligns its word lists to CEFR as learner guidance. The packet therefore treats Cambridge exact-sense labels as evidence leads and Oxford as A1 headword/POS corroboration, not universal CEFR certification. No third-party CEFR labels were used.

Ten A1 review tasks now carry Cambridge and Oxford URLs and observation date 2026-12-01. Their review dimensions, reviewer identities, signatures and approval flags remain pending/empty/false. The packet records no WordNet mapping and no completed named-entity screening.

New safeguards:
- `scripts/qa/audit_cefr1000_a1_food_animal_exact_sense.py`
- `tests/test_cefr1000_a1_food_animal_exact_sense.py` — 26 adversarial test cases
- Parallel `a1-food-animal-exact-sense-research-integrity` job in `.github/workflows/cefr-1000-release-readiness.yml`

The audit pins shortlist/task blob SHAs, exact task IDs, Cambridge/Oxford source observations, Oxford PDF line locations, bilingual/example snapshots, WordNet/named-entity non-claims and pending review state. It rejects fabricated reviewer identities, signoffs or approvals. The test file and audit are repository additions; they are not claimed as executed tests until a real Actions run and logs are verified.


## Additional substantive A1 research — `in` POSITION preposition (5 December 2026)

A dated research packet was added for task `CEFR1000-A1-0032`. Cambridge Learner's Dictionary search-index evidence explicitly labels the POSITION/containment preposition sense A1; a separate DURING/time sense is also A1 and must remain distinct. Cambridge Grammar Today and the British Council A1–A2 lesson distinguish `in` (within a larger area), `on` (surface/line/floor contexts) and `at` (point/activity contexts).

Editorial candidates: English `Inside a place or container.`; Myanmar `အတွင်း၊ ထဲတွင်`; original example `The keys are in my bag.` The example has correct plural agreement and expresses containment. Myanmar register and context still require fluent review. Cambridge evidence is from search-index extracts, not confirmed direct page inspection. Oxford 3000 is listed only as a broad resource, not exact-sense proof. No review/approval fields were promoted.

Packet: `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-IN-PREPOSITION-EXACT-SENSE.json` and matching `.md`. Frozen shortlist blob `475e68ae17ab97bd937e73e5ce4794e0dcd76551`; task register blob before update `80fa4948277cce00636b69c28c7eed1512967d00`. Task `CEFR1000-A1-0032` retains all review dimensions PENDING, reviewer null, approval false and editorial hold true.

## Existing research and review safeguards

The prior C1, A2, B1 and B2 research packets remain author-side leads only. They do not alter the provisional CEFR levels or independent-review status. Historical WordNet synset mapping and full named-entity screening remain unperformed; exact version/synset provenance must be recorded if WordNet is later used.

The structural workflow retains parallel A1/A2/B1/B2/C1 level jobs, whole-manifest structural checks and the fail-closed human/production release gate. This run added A1 and B2 author-side research-integrity jobs; no review/approval field was promoted.

## CI execution state and code review

The B2 workflow integration is `f096c711e9ea33420eb1854675af61dd28d02493`. This run added the A1 job and path filters in `df83c576da56468c1bbde115ed6d69a827cacef3`; the A1 audit hash-separator/newline correction is `96a9fd1a5c45228a820501176183df86a70b3d5a`, and the A1 test assertion correction is `9a972e34d27b87d1c860847f98f4bee01ae0b06c`.

The A1 audit was reviewed after creation: its Python Git blob hash separator was corrected to an actual NUL byte and its error join to a newline in `96a9fd1a5c45228a820501176183df86a70b3d5a`. The A1 adversarial suite contains 26 test methods; a mismatch in the egg B2/embryo assertion was corrected in `9a972e34d27b87d1c860847f98f4bee01ae0b06c`. These are code-review repairs, not executed test results.

### Previously verified staging CI evidence (1 December 2026)

- [Run 46633015330](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46633015330): all 8/8 jobs completed successfully. Actual logs for the A1, A2, B1, B2 and C1 structural jobs each report 200 provisional entries and zero structural errors.
- [Run 46633015452](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46633015452): all 15/15 jobs completed successfully. The desktop Chromium, desktop WebKit, mobile Chromium and mobile WebKit jobs each report 5 Playwright tests passed. The four artifacts are tied to staging commit `dde40989d4307fdbfd93e3de5b3b86254b115bc6`. The desktop Chromium log also reports 1,000 matching PENDING review tasks and zero independently reviewed. These are CI browser simulations on the staging snapshot, not physical iPhone Safari testing and not regression evidence for an approved final manifest.
- [Run 46633015563](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46633015563): all 15/15 jobs completed successfully. The Python and Node release-denial jobs both confirmed that the unapproved provisional inventory remains blocked; neither job treats a controlled release denial as approval.
- [Run 46633739588](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46633739588): documentary launch-gate job 1/1 completed successfully as a report-only audit. Its actual log explicitly blocks launch for missing independent approvals, George/Emma real listening receipts, final-manifest desktop/mobile evidence, physical iPhone Safari evidence, measured hosting limits and formal production-asset preservation. The job's success means the blocker report was produced, not that release gates passed.

### New A1 job status

For A1 workflow commit `df83c576da56468c1bbde115ed6d69a827cacef3` and the subsequent test-fix commit `9a972e34d27b87d1c860847f98f4bee01ae0b06c`, the connected commit-status reads returned no status records. The available commit-workflow-run read is limited to pull-request-triggered runs and returned no run for the push commit. Consequently the new A1 push-run ID, job conclusions and logs are **NOT_VERIFIED**. The 26 new tests and audit are not claimed as CI-passed.

The repository data audit for the current shortlist/task snapshot confirms:
- exactly 1,000 shortlist entries and 1,000 review tasks;
- exactly 200 entries and tasks at each of A1, A2, B1, B2 and C1;
- all 1,000 headwords and all 1,000 level/word/POS keys are unique;
- all 1,000 entries remain on editorial hold; all review flags and release approvals remain false;
- all 1,000 review tasks remain pending, with 0 task approvals;
- 114 tasks have author-side source leads, containing 224 URL references and 168 unique URLs;
- the ten new A1 records link to their intended tasks and shortlist snapshots; their ten tasks remain pending/unapproved.

These repository-content checks are not independent review and do not replace a successful Actions run for the new A1 job.

## Additional substantive A1 common-verb research (2 December 2026)

A dated ten-record exact-sense packet was added for the existing A1 verbs **read, want, need, work, see, go, have, know, like and love**:

- \`draft/CEFR-1000-EVIDENCE-2026-12-02-A1-COMMON-VERB-EXACT-SENSE-TRIAGE.json\`
- \`draft/CEFR-1000-EVIDENCE-2026-12-02-A1-COMMON-VERB-EXACT-SENSE-TRIAGE.md\`

Official Cambridge Dictionary search-result extracts show A1 for the selected verb senses. Direct page opens for all ten official Cambridge URLs returned HTTP 403 on 2026-12-02; the evidence is therefore explicitly recorded as search-result extracts with direct page access NOT_CONFIRMED. No Oxford cross-check is claimed for this tranche.

Important sense, bilingual and example findings:
- **work:** the provisional definition adds “activity that needs effort” to the Cambridge A1 job sense. The example “I work in a shop.” selects the paid-job meaning; the definition may be too broad and needs independent exact-sense review.
- **know:** “information or understanding” may blend the A1 information-in-the-mind sense with separate A2/B1 uses; “I know the answer.” selects the information sense.
- **have:** the example “I have two sisters.” is natural for the relationship/possession pattern, but Myanmar ပိုင်ဆိုင်သည် may imply literal ownership; ရှိသည် is more natural in this context.
- **see:** the example selects the A1 eyesight sense (မြင်သည်); တွေ့သည် can select meet/find/encounter senses. Cambridge also shows an A1 meet/visit sense and a B1 understand sense.
- **like:** the current example selects A1 enjoyment; distinguish A1 would like for polite wanting and the B1 preposition meaning similar to.
- **love:** the example selects family affection; keep it separate from romantic attraction, liking things and A2 would love patterns.
- **read:** base/present read is pronounced /riːd/ while the past form is /red/; the headword and current present-tense example require the base-form reading.
- **want, need, go:** the current examples use the expected A1 noun-object, necessity and destination-movement patterns respectively; Cambridge notes that want is not the normal polite-request form.
- All ten existing examples are grammatically sound in their stated contexts; Myanmar register and sense alignment still require fluent independent review.

The review-task JSON now carries ten additional dated Cambridge source leads. It remains administrative intake only: all ten task records still have every review dimension PENDING, reviewer identity/signature empty and approval false. The shortlist itself was not changed.

New safeguards:
- \`scripts/qa/audit_cefr1000_a1_common_verb_exact_sense.py\`
- \`tests/test_cefr1000_a1_common_verb_exact_sense.py\` — 32 adversarial test methods
- A parallel \`a1-common-verb-exact-sense-research-integrity\` job was added to \`.github/workflows/cefr-1000-release-readiness.yml\` and included in the release-readiness job dependencies.

The audit pins the frozen shortlist and updated task blobs, exact task IDs, source URLs, source observations, bilingual/example snapshots and pending review state. It rejects invented independent reviewers, signoffs, approvals, direct-page access, WordNet mapping, named-entity completion and project-wide cross-level claims. The tests are authored but are not claimed as executed until a real Actions run and logs are verified.

## Updated CI status for the 2 December A1 common-verb job

Workflow integration commit \`15b268f24cd5d021e182d4fec5c6e7832b05c96c\` includes the new job and path filters. The connected commit-status read returned no status records; the available workflow-run reader is limited to pull-request-triggered runs and returned no run for this push commit. The public Actions-run query was not accessible through the available read path. Consequently, the new job's run ID, job conclusion and logs are **NOT_VERIFIED**. The 32 tests and audit are not claimed as CI-passed.

The repository-content audit after these changes still confirms 1,000 entries and 1,000 tasks, 200 per level, globally unique headwords and word/POS/level keys, all 1,000 editorial holds intact, and zero independently checked or approved entries. Source leads now total 114 tasks, 224 URL references and 168 unique URLs; per-level source-lead task/URL counts are A1 32/52, A2 2/2, B1 15/17, B2 23/54 and C1 42/99.

## Release blockers

| Gate | Evidence state |
|---|---|
| Independent English, fluent Myanmar, example grammar, exact-sense/CEFR, named-entity, historical WordNet and cross-level review | **0/1,000 independently checked; 0 approved** |
| British George + Emma headword and example audio | 4,000 clips required (2,000 per voice); final-shortlist generation not verified; 0 final clips signed off |
| Real human listening signoff for both voices | Not performed |
| Browser and mobile regression on final approved manifest | Existing CI coverage is not release-commit evidence for an approved manifest; current final run not verified |
| Physical iPhone Safari review | No physical-device evidence |
| GitHub Pages hosting capacity | Official limits recorded; actual published artifact, build duration, bandwidth and headroom not measured |
| Confirmed production deployment | Not performed; no production release |
| Production asset preservation | This run's changes were limited to CEFR research/task/report, QA scripts/tests and the staging workflow; no formal before/after checksums or preservation receipt yet for 54 lessons, separate IELTS 1,000-word bank and established George/Emma audio |

The official GitHub Pages limits reference is https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits. Actual repository/published artifact size, deployment duration and traffic headroom remain unmeasured.

## Protected production and branch policy

All work in this run targeted `cefr-5000-bilingual-qa-staging`. No merge, publish, production deploy or main-branch write was requested or performed. This run did not intentionally edit the 54 lessons, separate IELTS 1,000-word bank, established George/Emma production audio or privacy assets; the formal before/after checksum receipt remains outstanding before any eventual launch.

## Implementation commits

- A1 food/animal task source leads: `2aaa2bbb0e90b7dd63bb8188eaf010e1d05709fb`
- A1 common-verb task source leads: `ccc1f5aa5f80ced716b01f6d9c23f871107931bf`
- A1 common-verb research JSON: `64c3ebdd5837197d15cff8431f1ea7727b09a571`
- A1 common-verb research note: `97201e38ed992ffe028771eb7319d9a7556f8a0a`
- A1 common-verb fail-closed audit: `c56e9bd5b444c441561508045283b9050303b19a`
- A1 common-verb adversarial tests: `6c1deb67e7eda7d05eef93e5aa175b6ac8e274bb`
- A1 common-verb parallel workflow integration: `15b268f24cd5d021e182d4fec5c6e7832b05c96c`
- Release-gate observation refresh: `7f39fbe0f8de29ccd819544dfca8c12991cd3cdc`
- A1 research JSON: `ab100b2fa7a5e63ae2559824f8938f661138396e`
- A1 research note: `40413d852511be748650309d97311a61b868c7d6`
- A1 audit initial creation: `a8f1c9112d93f8f21cf1e682da5ae0823c9583df`; corrected audit: `96a9fd1a5c45228a820501176183df86a70b3d5a`
- A1 adversarial tests initial creation: `d50a2bda4e797912a1a965cfea3938c11be0adfd`; assertion fix: `9a972e34d27b87d1c860847f98f4bee01ae0b06c`
- A1 workflow integration: `df83c576da56468c1bbde115ed6d69a827cacef3`
- Previous B2 review-task source leads: `d64c4553677f0acefb127b3ee06ab96f5fde2637`
- New B2 research packet: `bd0f939353d014aabe994366464a9c9ef85a888e`
- B2 research note: `9c9ec77c2e8128af84ff538228ac5eea9aba885c`
- B2 fail-closed audit: `f542bf898011424d6190e8809a76faa4f2bb2d2c`
- B2 adversarial tests: `66435fa8fe698bbdd74b905929a7225df8593bbd`
- Workflow integration: `f096c711e9ea33420eb1854675af61dd28d02493`

All new evidence is dated 2026-12-01. This report is staging-only and does not claim independent verification or release readiness.


## Additional A1 locomotion, sleep and communication verb research (2 December 2026)

A ten-record research packet was added for **come, eat, drink, look, sleep, wake, speak, walk, run and stand**. Cambridge official search-result extracts provide exact-sense CEFR labels; the Oxford 3000 PDF was directly opened and provides headword/POS-level list placements only.

Files:
- `draft/CEFR-1000-EVIDENCE-2026-12-02-A1-LOCOMOTION-AND-DAILY-VERB-CROSS-PUBLISHER-TRIAGE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-02-A1-LOCOMOTION-AND-DAILY-VERB-CROSS-PUBLISHER-TRIAGE.md`
- `scripts/qa/audit_cefr1000_a1_locomotion_sense_conflicts.py`
- `tests/test_cefr1000_a1_locomotion_sense_conflicts.py`

The most important new finding is a three-word cross-publisher level conflict:
- **wake:** Cambridge A1 exact verb sense; Oxford 3000 A2 headword/POS listing.
- **walk:** Cambridge A1 exact movement sense; Oxford 3000 A2 headword/POS listing.
- **stand:** Cambridge A2 exact posture sense; Oxford 3000 A1 headword/POS listing.

The Oxford list is not sense-specific, so these are reviewer challenges, not automatic level changes. Two further exact-sense alignment issues are flagged: the **eat** example selects the meal sense while its definition selects the swallow-food sense; the **speak** example selects language use while the definition describes saying words aloud. No shortlist text or CEFR level was changed.

Cambridge pages for all ten terms returned HTTP 403 on direct opens; Cambridge evidence is therefore explicitly marked as official search-result extracts with direct access unconfirmed. The Oxford PDF was directly opened and inspected; page/line provenance is recorded for each headword. The Oxford labels are expressly recorded as HEADWORD_POS_ONLY, never exact-sense labels.

The ten A1 review tasks now contain two source URLs and observation date 2026-12-02. All review dimensions remain PENDING; reviewer identity/signature remain empty; all ten tasks remain unapproved. The shortlist remains frozen and all 1,000 entries remain on editorial hold.

The new GitHub Actions job `a1-locomotion-sense-conflict-research-integrity` runs **35 adversarial tests** and a frozen-source/pending-state audit in parallel with the five CEFR structural matrix jobs. Tests are authored; execution is not claimed until the actual Actions run and logs are checked.

Updated author-side evidence totals: **114 tasks**, **224 URL references**, **168 unique URLs**; per-level source-lead tasks A1 32, A2 2, B1 15, B2 23, C1 42. Independently checked and approved counts remain 0 in every level.


### Verified Actions evidence for this tranche

- Workflow run [46708066202](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46708066202), commit `e99131e6cc14a543d7c5f02444ed51a8736f8f1a`: the new `a1-locomotion-sense-conflict-research-integrity` job (job `142859622084`) completed **successfully**; all 35 adversarial tests and the source/pending-state audit passed.
- The same run exposed a stale task-blob pin in the earlier A1 common-verb audit (job `142859621698`): its 32 tests passed, but the audit rejected the updated task manifest SHA. The packet and audit pin are corrected in the follow-up commit; this is a provenance repair, not an approval change.
- Whole-manifest structural check job `142859883437` in run `46708066202` passed with A1=200, A2=200, B1=200, B2=200 and C1=200.
- The release workflow remained fail-closed while human/audio/mobile/iPhone/hosting/deployment gates are absent. Its final post-repair run must be checked separately; no release readiness is inferred from the successful research/structural jobs.


## Additional A2 cross-publisher exact-sense research — 2 December 2026

A fifteen-record evidence packet now covers **actually, almost, able, available, company, someone, health, information, story, area, team, while, change, future and job**.

Files:
- `draft/CEFR-1000-EVIDENCE-2026-12-02-A2-CROSS-PUBLISHER-EXACT-SENSE-TRIAGE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-02-A2-CROSS-PUBLISHER-EXACT-SENSE-TRIAGE.md`
- `scripts/qa/audit_cefr1000_a2_cross_publisher.py`
- `tests/test_cefr1000_a2_cross_publisher.py`

The packet records Cambridge exact-sense search-result evidence and direct-opened Oxford 3000 headword/POS list observations, with per-source URLs, 2026-12-02 observation dates, PDF page/line locations, shortlist snapshots and author-side Myanmar/example notes. All fifteen Cambridge direct page opens returned HTTP 403; no direct Cambridge inspection is claimed. Oxford evidence is explicitly HEADWORD_POS_ONLY, not exact-sense certification.

Key results:
- Five Cambridge A2 exact-sense leads align with Oxford A2 headword/POS placements: **actually, almost, able, available, while**.
- Seven Cambridge A2 selected-sense leads differ from Oxford A1 headword/POS placements: **company, someone, health, information, story, area, team**. These are source differences, not automatic corrections.
- Three strong current-entry challenges: **change** (example can select Cambridge A1 switch sense), **future** (current time noun is Cambridge B1; Cambridge A2 is a grammar term), and **job** (current paid-employment sense is Cambridge A1; A2 is a separate piece-of-work sense).
- Two further example mismatches: **area** and **team** use examples that select Cambridge B1 senses rather than the intended A2 senses.

The fifteen corresponding A2 review tasks now contain Cambridge and Oxford source URLs and observation date 2026-12-02. Two already had source leads; thirteen are newly source-linked. All remain PENDING, with no reviewer identity/signature or approval. No shortlist wording, CEFR level, editorial hold or review flag was changed.

A new parallel Actions job, `a2-cross-publisher-exact-sense-research-integrity`, runs the adversarial suite and frozen-source audit before the release-readiness gate. Existing A1 common-verb, A1 locomotion and A1 pronoun audit pins were refreshed to the new append-only review-task blob SHA; their frozen research snapshots were re-bound to that updated shared task inventory.

Current author-side evidence totals are **127 tasks**, **254 URL references**, **183 unique URLs**; per-level source-lead tasks A1 32, A2 15, B1 15, B2 23, C1 42. Written counts remain 200 per level; independently checked and approved counts remain 0 in every level. Historical WordNet mapping and project-wide named-entity screening remain NOT PERFORMED.


### A2 cross-publisher QA repair and shared source register

The first Actions execution of the new A2 job exposed an implementation defect in the audit harness: its expected-record JSON list was treated as a word-keyed mapping, and the record builder had shifted Myanmar, example-grammar and risk observations by one field. The initial run executed 47 tests but ended with 9 failures and 27 errors. The packet fields and audit mapping are corrected in the follow-up commit; no shortlist, reviewer, approval or release flags were changed.

The first documentary evidence-note check also found that the new note lacked the required explicit observation-date/SHA line and that the two pre-existing A2 source-register rows for actually and available retained 2026-11-30 while their task rows were refreshed to 2026-12-02. The note and shared source register are being corrected together. The register now carries 34 Cambridge author-side leads: A1 2, A2 15, B1 5, B2 2, C1 10; 30 have explicit publisher CEFR labels (23 matching shortlist levels, 7 differing), 4 are unlabelled, and 0 are independently approved. Cambridge direct-page access remains unverified/HTTP 403; these remain search-index leads only.


## Latest verified staging CI and release-gate evidence — 2 December 2026

**Tested implementation commit:** `e8de695b374bd0db4153c92898d7b481c6b20d76`  
**Branch:** `cefr-5000-bilingual-qa-staging`  
**Main remains:** `dca0db7aa30118ecc18350db8dc406e6cac91554`

### Written and independent-review inventory

| Level | Written | Independent English | Independent Myanmar | Independent example | Independent exact-sense/CEFR | Independently approved |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 0 | 0 | 0 | 0 | 0 |
| A2 | 200 | 0 | 0 | 0 | 0 | 0 |
| B1 | 200 | 0 | 0 | 0 | 0 | 0 |
| B2 | 200 | 0 | 0 | 0 | 0 | 0 |
| C1 | 200 | 0 | 0 | 0 | 0 | 0 |
| **Total** | **1,000** | **0** | **0** | **0** | **0** | **0** |

All 1,000 remain on editorial hold. The 127 source-lead review tasks are author-side evidence only, not independent checks: A1 32, A2 15, B1 15, B2 23 and C1 42. There are 254 source-URL references and 183 unique URLs.

The shared source-evidence register now contains 34 author-side records (A1 2, A2 15, B1 5, B2 2, C1 10): 30 explicit publisher CEFR labels, 23 matching the provisional level, 7 differing, 4 unlabelled, and 0 independently approved. These counts are source leads, not reviewer approvals.

### Verified GitHub Actions runs

- [Release-readiness run 46715008188](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46715008188), commit `e8de695b374bd0db4153c92898d7b481c6b20d76`: all **16 preflight jobs passed**. The final “Human evidence and production release gates” job **failed closed**, as required, because independent review, audio/listening, physical iPhone, hosting measurements, deployment and formal production-preservation evidence are still missing.
- [Five-level structural QA run 46714598146](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46714598146): **13/13 jobs passed**.
- [Staging structural QA run 46714598322](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46714598322): **15/15 jobs passed**.
- In run 46715008188, the parallel A1/A2/B1/B2/C1 structural jobs each logged exactly **200 entries**; the whole-manifest job logged **A1=200, A2=200, B1=200, B2=200, C1=200** and passed.
- The new A2 cross-publisher job passed **47 adversarial tests** and its frozen-source audit. The shared-source-register job passed the source-note validator (112 author-side notes and 456 canonical task IDs), **34 source-register tests**, **271 C1 tests**, and the configured C1 provenance-audit loop.
- [Go-live evidence QC run 46714598328](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46714598328) passed its **documentary/report-only** checks. It is not a deployment or launch approval. Its protected-production-path diff check passed: no protected assets were changed by the staging migration.
- [Browser/mobile regression run 46714598355](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46714598355), commit `ba8c38557956f7745815c8570621a9f99f2154a1`, has now completed **success** (15/15 jobs). Logs confirm 5 Playwright tests passed in each of desktop Chromium, mobile Chromium, desktop WebKit and mobile WebKit (20/20). This is an automated staging simulation on an older commit, not physical iPhone Safari QA and not a current approved-manifest release-candidate regression; the release browser/device gate remains NOT_VERIFIED.

Intermediate failures were repaired rather than hidden: the A2 audit's expected-record mapping and field alignment, two A2 example/risk wording assertions, the source-register's updated A2 dates/count tests, and stale current-task SHA pins in the C1 provenance audits. The latest release-readiness run confirms these preflight repairs pass.

### Audio, device, hosting and deployment blockers

- George: **2,000 required clips** (1,000 headwords + 1,000 examples); final-shortlist generation/listening evidence is not verified.
- Emma: **2,000 required clips** (1,000 headwords + 1,000 examples); final-shortlist generation/listening evidence is not verified.
- Both-voice real listening signoffs verified: **0/4,000**. British-accent asset manifests and checksums are missing.
- Physical iPhone Safari: no attested real-device review evidence.
- GitHub Pages guardrail self-tests cover the documented 1 GB source/published size, 600-second deployment, 100 GB soft monthly bandwidth and 10-builds/hour soft limit (with the custom Actions workflow exception). Actual repository/site bytes, deployment duration, bandwidth forecast and build-rate measurements are still missing.
- Production deployment: not confirmed; no production publish or merge was performed.
- Production preservation: the staging diff check found protected production paths untouched, but the required formal before/after evidence covering exactly 54 lessons, the separate IELTS 1,000-word bank and established George/Emma production audio is still incomplete.

### A2 exact-sense research added

The 15-record packet and review-task/source-register updates are retained at:
- `draft/CEFR-1000-EVIDENCE-2026-12-02-A2-CROSS-PUBLISHER-EXACT-SENSE-TRIAGE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-02-A2-CROSS-PUBLISHER-EXACT-SENSE-TRIAGE.md`

Five Cambridge A2/Oxford A2 headword-POS alignments, seven Cambridge A2/Oxford A1 list differences, and five exact-sense/example challenge words (change, future, job, area, team) are documented. All fifteen Cambridge direct page attempts returned HTTP 403; Oxford's PDF was directly opened. No level or approval was changed. Historical WordNet mapping and project-wide named-entity screening remain incomplete.

**Decision: STAGING ONLY.** No merge, main-branch change, public release or production deployment.


### A2 lexical-conflict research added (2026-12-02)

Eight author-side records are linked to pending tasks A2-0256, A2-0257, A2-0260, A2-0261, A2-0267, A2-0268, A2-0273 and A2-0274: idea, community, general, history, reason, within, human and special. See:
- `draft/CEFR-1000-EVIDENCE-2026-12-02-A2-LEXICAL-CONFLICT-TRANCHE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-02-A2-LEXICAL-CONFLICT-TRANCHE.md`

Cambridge extracts show exact-sense labels: community B2; general B1/B2; history A2; reason A2/B2 plus an unlabelled ability sense; within B1/B2 plus unlabelled inside sense; human B1; special A2/B1/B2; idea A2/B1/B2. Oxford wordlist search extracts give headword/POS leads for seven words only; these are not exact-sense labels. Cambridge target pages returned HTTP 403; Oxford target line-level extraction was unavailable after one wordlist page open. The evidence limitations are preserved.

Myanmar/example triage covers idea versus advice, local versus interest community, “not detailed” general, history, reason-for collocation, within deadline usage, human adjective/noun distinction, and special's B1 “different/particular purpose” versus A2 “very good” sense. No shortlist or review-task text was changed. These are author proposals, not independent bilingual signoff.

The new workflow adds a dedicated A2 lexical-conflict research-integrity job. On run [46726797075](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46726797075), job 142926920776 completed **success**: all 38 adversarial tests passed and the frozen-source audit logged PASS on commit `c8dbde84c188e4df95c20bb7fc33fb3e743d1c1d`.


### Latest verified CI on staging commit `c8dbde84c188e4df95c20bb7fc33fb3e743d1c1d`

[Fail-closed release-readiness run 46726797075](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46726797075) completed with **failure by design**: all **17/17 preflight jobs passed**, while the final Human evidence and production release gates job 142927365445 **failed closed** because mandatory human/production evidence is missing. This is not a structural or research-audit failure.

Verified jobs and logs:
- A1, A2, B1, B2 and C1 structural jobs all passed.
- Whole-manifest job 142927180632 passed and logged exactly A1=200, A2=200, B1=200, B2=200, C1=200.
- New A2 lexical-conflict job 142926920776 passed **38/38 adversarial tests** and the frozen-source audit.
- Shared source-register/C1 job 142926922891 passed: 113 author-side notes and 456 task IDs validated; 34 source-register tests and 271 C1 tests passed; all configured C1 audits passed.
- The final gate job 142927365445 explicitly denied release because 1,000 independent approvals/reviewer roster, 4,000 George/Emma British headword/example clips and real listening receipts, release-candidate browser/mobile test-run evidence, physical iPhone Safari attestation, actual GitHub Pages measurements, confirmed production deployment and formal preservation hashes for 54 lessons, the IELTS bank and established George/Emma production audio are still missing.

[Documentary go-live QC run 46726796687](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46726796687) was still in progress at the latest check; it is report-only and is not a deployment. The previously completed browser run 46714598355 is 20/20 automated tests on older commit `ba8c38557956f7745815c8570621a9f99f2154a1`, so it does not satisfy the release-candidate or physical-device gate.

The new commit changed only the workflow, research packet/note, audit/tests, release-gate evidence and staging report. Main remains `dca0db7aa30118ecc18350db8dc406e6cac91554`; protected production paths were not changed.


### Latest rerun and WebKit environment repair (2026-12-02)

- [Fail-closed release-readiness run 46727242374](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46727242374), commit `d0eb6e86aae336bd8921f509ef77fc27a283dee6`, completed with **17/17 preflight jobs passed** and the final Human evidence/production gate failed closed as expected. The A2 lexical-conflict research job, all five level structural jobs, whole-manifest structural job, source-register validator, and C1 audits passed. The final gate still requires genuine independent approvals, complete George/Emma audio and listening, current release browser/device evidence, physical iPhone Safari, measured hosting, deployment and preservation receipts.
- [Browser/mobile staging run 46727242321](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46727242321), same commit, completed **failure**: desktop Chromium and mobile Chromium passed; desktop WebKit and mobile WebKit each failed all five browser launches because the runner lacked GTK/WebKit dependencies, including `libgtk-4.so.1`, `libgraphene-1.0.so.0`, `libwoff2dec.so.1.0.2`, `libvpx.so.9` and GStreamer libraries. This is an environment dependency failure, not evidence that the browser tests passed.
- Repair: `.github/workflows/cefr1000-staging-qa.yml` now installs Playwright browser system dependencies using `npx playwright install --with-deps ${{ matrix.browser }}`. The fail-closed workflow's push path filter now also includes the new A2 lexical-conflict packet, note, audit and tests. The repair is committed on staging; a fresh run must confirm WebKit before the browser gate can progress.
- [Documentary go-live QC run 46726796687](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46726796687) completed **success** on commit `c8dbde84c188e4df95c20bb7fc33fb3e743d1c1d`; its 84-step documentary audit and protected-production-path check passed. It explicitly reports missing real listening, physical iPhone and hosting evidence. It is not a deployment.


### Latest verification on staging head `eda56ccdbbe18ee4893dd829a53c8b19643b3279`

[Fail-closed release-readiness run 46727717712](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46727717712) completed with **17/17 preflight jobs passed** and final human/production gate job 142931136563 **failed closed as required**. The whole-manifest job 142930912462 logged A1=200, A2=200, B1=200, B2=200, C1=200. A2 lexical-conflict job 142930574232 passed 38 adversarial tests and its frozen-source audit. Shared-source/C1 job 142930574043 passed the 113-note/456-task validator, 34 source-register tests and 271 C1 tests; configured C1 provenance audits passed.

[Browser/mobile run 46727717275](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46727717275) is still in progress at the last check. Desktop Chromium, mobile Chromium and mobile WebKit are successful; mobile WebKit's log confirms 5 tests passed after the `--with-deps` repair. Desktop WebKit is still on the system-dependency installation step; no pass is claimed until its test job completes. This is staging browser automation, not physical iPhone Safari or approved-release-manifest evidence.

The final release gate remains blocked: no independent 1,000-word human signoffs/reviewer roster, no complete 4,000 George/Emma British clips with real listening receipts, no completed approved-manifest browser/mobile evidence, no physical iPhone Safari attestation, no actual Pages hosting measurements, no confirmed production deployment, and no formal unchanged-hash receipt for the 54 lessons, IELTS bank and established production audio. Main remains `dca0db7aa30118ecc18350db8dc406e6cac91554`; all work remains staging-only.


## Additional substantive A2 core-sense conflict research (2 December 2026)

A dated eight-record Cambridge exact-sense packet was added:

- `draft/CEFR-1000-EVIDENCE-2026-12-02-A2-CORE-SENSE-CONFLICT-TRANCHE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-02-A2-CORE-SENSE-CONFLICT-TRANCHE.md`

The words are **world, through, part, better, must, show, line and side**. Cambridge publisher-owned search-result extracts provide sense-level evidence for each selected POS/sense. Direct opens of all eight target pages returned HTTP 403; the packet explicitly records search-index extracts only and does not claim direct page inspection. No Oxford evidence was collected for this tranche.

Four records present material challenges to the current A2 entry:
- **world:** the shortlist definition and example select Cambridge's A1 Earth/world sense, while Cambridge's A2 sense is a person's life and experiences. The Myanmar `ကမ္ဘာကြီး` also matches the A1 sense.
- **part:** Cambridge distinguishes an A1 component-of-a-whole sense from an A2 “some but not all” sense. “The final part of the lesson” may select the A1 component sense; A2 would need clearer portion wording and example.
- **better:** the current adjective quality/comparison sense is Cambridge A1. The A2 “had better” label is a fixed advice construction, not this standalone adjective POS.
- **show:** “let someone look at something” is Cambridge A1; the current definition and “show me the picture” example select that A1 sense.

Four entries align with an A2 Cambridge sense:
- **through:** A2 place sense; “walk through the park” fits.
- **must:** A2 necessity/requirement sense; keep B1 suggestion and B2 deduction uses separate.
- **line:** A2 long-thin-mark sense; keep B1 poem/text and B2 telephone uses separate.
- **side:** A2 surface and edge senses; the current example selects the surface/face sense, while the Myanmar gloss may blur surface and edge.

The packet includes reviewer prompts for Burmese precision and original example grammar. Proposed Myanmar translations are explicitly review prompts, not accepted copy. Examples include `တစ်စိတ်တစ်ပိုင်း` rather than generic `အစိတ်အပိုင်း` for the A2 “some but not all” sense of **part**, and `စာရွက်ရဲ့ ဒီဘက်ခြမ်း` as a candidate for the paper-surface sense of **side**.

The research packet retains dated Cambridge source URLs and observation dates for eight A2 task IDs. The canonical review-task file remains byte-identical to its frozen baseline; review dimensions remain `PENDING`, reviewer assignment, identity, signatures and approvals remain absent/false. The canonical shortlist is unchanged and all 1,000 editorial holds remain in place.

New safeguards:
- `scripts/qa/audit_cefr1000_a2_core_sense_conflicts.py` — frozen blob, task linkage, exact-sense label set, source-host/path/date, HTTP-403 provenance, review-pending and release-boundary checks.
- `tests/test_cefr1000_a2_core_sense_conflicts.py` — 37 adversarial test methods.
- Parallel `a2-core-sense-conflict-research-integrity` job added to `.github/workflows/cefr-1000-release-readiness.yml` and made a dependency of the fail-closed release gate.

These checks are author-side provenance safeguards, not independent linguistic review. Their fresh Actions run and logs are not yet verified.

## Browser regression dependency repair and verified workflow evidence

The latest browser matrix attempt, [run 46727717275](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46727717275), tested staging commit `eda56ccdbbe18ee4893dd829a53c8b19643b3279`. Desktop Chromium, mobile Chromium and mobile WebKit jobs succeeded; mobile WebKit logged five passing tests. Desktop WebKit was cancelled during `npx playwright install --with-deps webkit`, while apt was installing a large set of system packages. Its browser test step never started. This is a cancelled dependency-install step, not a failing WebKit assertion.

A first dependency repair removed `--with-deps` from all browser installs (commit `95f3b01d626affb4a432430b436c8ff16a052d10`), but the resulting [run 46737604717](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46737604717) failed both WebKit jobs because the Ubuntu runner lacked required WebKit system libraries. The same run's adversarial jobs exposed stale pinned review-task blob references after an earlier task-metadata experiment. The canonical review-task file has now been restored byte-identically to its original blob `2a4a098a23910ebdf56d1507fe69e5d822848477`; all eight new source URLs remain in the separate research packet, so no task review fields or baseline pins need to change.

The browser workflow was repaired again: only WebKit matrix jobs now run `npx playwright install --with-deps webkit`; Chromium jobs install Chromium without apt dependencies; matrix timeout is 30 minutes. Commit: `fd052d52efa2c6d8b80034eebbbc31c801b75730`. A fresh full desktop/mobile browser matrix on the current release candidate remains required.

The last verified release-readiness run before this tranche is [run 46727717712](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46727717712), tested commit `eda56ccdbbe18ee4893dd829a53c8b19643b3279`. All 17 preflight jobs passed, including five-level structure, whole-manifest 200-per-level counts, A2 lexical-conflict research (38 adversarial tests), and the shared source/C1 integrity job. The final human-evidence/production gate failed closed as expected. Its log explicitly reports missing independent approvals/signatures for the 1,000 entries, 4,000 George/Emma clips and real listening signoffs, current-release browser regression, physical iPhone evidence, hosting measurements, production deployment and preservation receipts.

A prior browser run [46714598355](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46714598355) passed 15/15 jobs on older staging commit `ba8c38557956f7745815c8570621a9f99f2154a1`; this is not current release-candidate evidence and not physical iPhone testing.

## Current inventory and blockers

| Level | Written | Independently checked | Approved | Source-lead tasks |
|---|---:|---:|---:|---:|
| A1 | 200 | 0 | 0 | 32 |
| A2 | 200 | 0 | 0 | 15 |
| B1 | 200 | 0 | 0 | 15 |
| B2 | 200 | 0 | 0 | 23 |
| C1 | 200 | 0 | 0 | 42 |
| **Total** | **1,000** | **0** | **0** | **127** |

There are 254 source-URL references (183 unique URLs) across the 127 author-side source-lead tasks. These remain research leads, not independent verification. All 1,000 entries remain on editorial hold; all five review dimensions and the additional named-entity, historical WordNet, cross-level and CEFR-risk review dimensions remain pending.

**Latest code/evidence commits in this run:**
- The canonical review-task file was restored byte-identically to its frozen baseline in commit `b66d407116ff9e76179dab43b9b199d241c71e17`; source URLs remain in the packet, not in the task file.
- A2 packet: `2fa0d6d7522f00e1f857c1f3d3dbcf9e22926bdc`; packet blob `004b543bf5935eddb454a52322f0fef399eea653`.
- Editorial note: `855e58521959df8c50c62f3b928c8c2044a1beaa`.
- Audit/test additions and repairs: `ebb885f5c90d06c741fdb40d49907a3172099739`, `617ac9bc998e7dd6203a0e00581a826d07af5a96`, `f000b8a9526a459f4d75c449993832ce38261187`, `9ac4c64510f22e0b0e4925ab1577f830f907a934`, `5d39da0ef232b850b6e6e9e7e35f2788d0882b22`, `a675e0f61409858de3d3690a190e3518743554c9`, `79206bd2a584348f2db64d5f360d9500280af781`.
- Parallel release-workflow integration: `9137a3461d73a5b76115ddd507b003e2b222f5fc`.
- Browser install repair: `95f3b01d626affb4a432430b436c8ff16a052d10`, then `fd052d52efa2c6d8b80034eebbbc31c801b75730`.
- Release-gate evidence update: `99d0b1487f2a4ad5549201bf96f478b091cde7f2`, then `be8b30f97862c3c67b633caf4de68c8cfae5b647`.

All seven mandatory release gates remain `NOT_VERIFIED`. No audio generation/listening, physical iPhone QA, hosting measurement, preservation receipt or production deployment is claimed. **STAGING ONLY.**


## Additional A2 contextual noun and quantifier research — 2 December 2026

A new dated eight-record publisher-evidence packet covers **group, public, system, case, person, enough, support and power**:

- `draft/CEFR-1000-EVIDENCE-2026-12-02-A2-CONTEXTUAL-NOUNS-AND-QUANTIFIERS-TRIAGE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-02-A2-CONTEXTUAL-NOUNS-AND-QUANTIFIERS-TRIAGE.md`

Cambridge publisher-owned search extracts give exact-sense labels for the selected and competing senses. Direct opens of all eight Cambridge pages returned HTTP 403; no direct-page inspection is claimed. Oxford word-list search extracts were captured only where visible; those are headword/POS-level labels, not exact-sense proof.

Key challenges for independent adjudication:
- **group** and **person:** the current A2 entries/examples select Cambridge A1 noun senses; Oxford also lists the headword/POS at A1.
- **public:** the example “The library is open to the public” selects Cambridge B1 collective-noun use.
- **system:** the order-tracking example selects the Cambridge B1 equipment/software-system sense, not the B2 method sense.
- **case:** “In this case…” selects Cambridge B1 situation sense; Cambridge's A2 container/bag senses are different. Oxford's A2 noun headword/POS label does not prove the situation sense is A2.
- **enough:** the necessary-quantity use is Cambridge A2, but Oxford distinguishes determiner A1 from adverb A2; the shortlist POS is determiner. The POS taxonomy and level need human adjudication.
- **support:** the current practical-help example selects Cambridge B1; Oxford's A2 verb label is only headword/POS evidence.
- **power:** the definition selects B2 control/influence, while the example selects official authority/right, for which the consulted Cambridge extract did not show an explicit CEFR label.

The packet records proposed Myanmar translations, countability/POS/register notes and original example grammar observations. These are author-side prompts, not accepted copy. The canonical shortlist and review-task file were not modified; all eight tasks remain pending, with no reviewer identity, signature or approval. Historical WordNet provenance remains unresolved and this tranche is not a comprehensive named-entity screen.

New safeguards:
- `scripts/qa/audit_cefr1000_a2_contextual_nouns_quantifiers.py`
- `tests/test_cefr1000_a2_contextual_nouns_quantifiers.py` — 61 adversarial test methods
- Parallel `a2-contextual-nouns-quantifiers-research-integrity` job in `.github/workflows/cefr-1000-release-readiness.yml`, included as a dependency of the final release-gate job.

The audit pins the frozen shortlist, review-task and packet blob SHAs; checks 200-per-level inventories and exact task linkage; validates Cambridge exact-sense versus Oxford headword/POS label scope; and rejects invented reviewer identities, approvals, WordNet mappings, named-entity completion, audio/listening, iPhone or deployment claims. The tests are authored but are **not claimed as executed** until a real Actions run and logs are retrieved. The current packet blob is `c3d0f103f5a2e73ba56412666a258060ce14b1b8`, the current audit blob is `6c57dcf64321a63f7aac8fd9b362a4f6b79aa3c2`, and the current test blob is `824551e15136d755c6f55a841886f5454233294f`. The audit now records explicit CEFR/POS pairs and keeps the C1 `group` verb, B2 `public` adjective, B2 `in person` phrase and A2 `enough` adverb separate from the selected noun/determiner entries; these other-POS labels cannot be counted as exact-sense evidence for the shortlisted POS.

## CI recheck and browser failure analysis — 2 December 2026

Actual job conclusions and logs were retrieved for:

- [Release-readiness run 46727717712](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46727717712), tested commit `eda56ccdbbe18ee4893dd829a53c8b19643b3279`: all 17 preflight jobs passed, including the whole-manifest structural job (200 entries per level) and the A2 lexical-conflict research-integrity job (38 adversarial tests). The final human/production release-gate job failed closed, as required. Its log identifies missing independent approvals, George/Emma audio asset manifests, human listening, final-manifest browser evidence, physical iPhone evidence, measured Pages hosting fields, confirmed deployment, and complete preservation hashes for 54 lessons, the IELTS bank and both production audio sets.
- [Browser/mobile run 46737604717](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46737604717), tested commit `95f3b01d626affb4a432430b436c8ff16a052d10`: desktop/mobile Chromium passed; desktop/mobile WebKit failed to launch because required Ubuntu system libraries were missing. Five level-specific adversarial jobs and the C1 provisional structural job also failed because pinned review-task blob SHA expectations did not match the checked-out canonical review-task file. These failures are not treated as successful regression. The failing snapshot's review-task blob was `03134501097a336007b88b4196aff3e87c88ab20`; the C1 audits expect `2a4a098a23910ebdf56d1507fe69e5d822848477`. The repair-base commit `fd052d52efa2c6d8b80034eebbbc31c801b75730` and current staging branch both contain the expected `2a4a...` blob, so the mismatch is isolated to the older tested snapshot. A fresh post-repair Actions run is still required before marking these jobs passed.
- Browser workflow repair commit `fd052d52efa2c6d8b80034eebbbc31c801b75730` changes WebKit matrix jobs to install their required system dependencies, leaves Chromium on browser-only installation, and increases the timeout to 30 minutes. A fresh post-repair Actions run and logs are still **NOT_VERIFIED**.
- The new A2 contextual noun/quantifier workflow integration is commit `c5015c20788677f8280fffaf6c54ff069a9427ee`; its POS-specific audit update is `6aa72ca82e1f3089debd9595179bd180141d6a69` and its 61-test file is `3631af129a0db14ed1478c067ca4c1aac6cb6311`. The connected commit-status read returned no status records and its workflow-run reader exposes pull-request-triggered runs only. Therefore the new push-run ID, job conclusion and logs remain **NOT_VERIFIED**; the 61 tests are not claimed as CI-passed.
- A stale review-task SHA in the earlier A2 core-sense Markdown note was corrected in commit `33b2220065e172647eff5f3e8de20574f8061331`; the canonical review-task file itself was not changed.

## Inventory and release status after this research

| Level | Written | Independently checked | Approved |
|---|---:|---:|---:|
| A1 | 200 | 0 | 0 |
| A2 | 200 | 0 | 0 |
| B1 | 200 | 0 | 0 |
| B2 | 200 | 0 | 0 |
| C1 | 200 | 0 | 0 |
| **Total** | **1,000** | **0** | **0** |

The canonical review-task inventory remains 1,000 pending tasks, exactly 200 per level. Existing author-side task source leads remain 127 tasks / 254 URL references / 183 unique URLs; the eight new records are retained in a separate packet and do not inflate canonical task evidence counts. All 1,000 entries remain on editorial hold.

Audio remains 0/4,000 final-shortlist clips verified and 0 real both-voice listening signoffs. Final-manifest browser/mobile regression is not verified; physical iPhone Safari evidence is absent; actual Pages hosting measurements and preservation checksums are absent; production deployment is not performed.

**Disposition: STAGING ONLY.** No merge, main-branch write, publish or production deployment was performed.


## Additional A2 comparative lexical-conflict research — 2 December 2026

A new ten-record packet compares the provisional A2 senses of **better, business, must, part, party, possible, show, service, side** and **however** against Cambridge exact-sense publisher extracts and the directly opened Oxford 3000 by CEFR level PDF.

Files:
- `draft/CEFR-1000-EVIDENCE-2026-12-02-A2-COMPARATIVE-LEXICAL-CONFLICTS-TRIAGE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-02-A2-COMPARATIVE-LEXICAL-CONFLICTS-TRIAGE.md`
- `scripts/qa/audit_cefr1000_a2_comparative_lexical_conflicts.py`
- `tests/test_cefr1000_a2_comparative_lexical_conflicts.py`

Key source findings:
- Cambridge labels the selected **better, part, party, possible** and **show** senses A1; Oxford also lists those headwords/POS at A1.
- **Business** has separate Cambridge A1 trade and A2 organisation noun senses. The current definition selects trade while the example selects an organisation; Oxford's A1 noun list is not sense-specific.
- **Must**: Cambridge's selected necessity/obligation modal use is A2; Oxford lists the modal headword at A1. The B1 suggestion and B2 deduction uses are separate.
- **Service**: Cambridge labels customer-help and system/service noun uses B1, while Oxford lists the noun headword at A2. The shortlist definition describes customer help, but its shuttle-service example selects a transport system.
- **Side**: the selected flat-surface sense is Cambridge A2 and Oxford A2; the Myanmar gloss `ဘေးဘက်` may be less natural for the flat side of paper than `ဒီဘက်`.
- **However**: Cambridge's contrastive linking adverb is A2; Oxford lists the adverb headword at A1. The B2 concessive construction is a separate use.

Oxford source: [Oxford 3000 by CEFR level PDF](https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/The_Oxford_3000_by_CEFR_level.pdf). Its A1 section begins at extracted line 4 and A2 at line 919; individual word/POS line references are pinned in the JSON packet. The PDF is an older edition. Oxford list labels are headword/POS guidance only, not exact-sense CEFR certification. Cambridge sources are publisher-owned search-result extracts; target pages were not directly opened in this run, so direct Cambridge page inspection is not claimed.

Bilingual/example notes identify:
- the business trade-versus-organisation gloss mismatch;
- service/customer-help versus shuttle-system sense mismatch;
- possible's A1 feasibility sense versus the separate A2 “as … as possible” construction;
- party's possible preference for `မွေးနေ့ပွဲ` in this example;
- side's `ဒီဘက်` versus `ဘေးဘက်` fluency question;
- correct grammar in `family runs`, `must + bare infinitive`, `show me the picture`, `possible + to-infinitive`, and semicolon + `however`.

The packet is separate from the canonical review-task file so the frozen review-task blob and existing audit pins remain unchanged. All ten task IDs remain pending; reviewer identities and signatures are empty; approval remains false. No shortlist text, provisional level, quota, editorial hold or review flag was changed. No WordNet mapping or comprehensive named-entity screen is claimed.

### New audit and CI integration

- Fail-closed audit: `scripts/qa/audit_cefr1000_a2_comparative_lexical_conflicts.py`
- Adversarial suite: `tests/test_cefr1000_a2_comparative_lexical_conflicts.py` — 43 test methods authored.
- Parallel job: `a2-comparative-lexical-conflict-research-integrity` added to `.github/workflows/cefr-1000-release-readiness.yml` and to the release-readiness dependency list.
- Research packet blob SHA: `922a1bdea4386e9649002762beba9337be204d09`.
- Workflow integration commit: `8ec054c1376478a3f48c2321b6bf36e154b32e06`.
- Audit Git-blob NUL separator repair: `fc04478e54a9df51b045008afb83355d88ee5d39`.
- Test suite commit: `f658e09e6a9df2694c883a73bb2a73e8bb87a3d6`.

The push-run reader and commit-status read returned no records for the new workflow commit; the available workflow-run reader only returns pull-request-triggered runs. The new 43-test job, audit and browser matrix are therefore **AWAITING_ACTIONS_VERIFICATION**. Authored tests are not claimed as passed.

### Fresh inspection of prior Actions failures

- Run [46727717712](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46727717712): all 17 preflight jobs and the whole-manifest structural job passed. The final release gate job `142931136563` failed closed as expected. Its log lists missing independent reviewer roster/signoffs, 2,000 British clips and real listening signoff for each voice, browser/mobile run evidence, real iPhone attestation, measured Pages usage, production deployment and preservation checksums for 54 lessons plus the separate IELTS bank and George/Emma production audio.
- Run [46737604717](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46737604717): desktop and mobile Chromium each passed five tests. Desktop and mobile WebKit each failed before launching tests because `libgtk-4.so.1` was missing. The failed A1 and C1 adversarial jobs also logged a stale review-task blob SHA (`03134501097a336007b88b4196aff3e87c88ab20`) against the current frozen task SHA (`2a4a098a23910ebdf56d1507fe69e5d822848477`). The current staging browser workflow now uses `npx playwright install --with-deps webkit`; a fresh run on the repair commit is still required.
- New push commits have no visible commit-status records through the available read interface. No fresh run ID or job conclusion is invented.

## Current inventory and release decision

| Level | Written | Independently checked | Independently approved |
|---|---:|---:|---:|
| A1 | 200 | 0 | 0 |
| A2 | 200 | 0 | 0 |
| B1 | 200 | 0 | 0 |
| B2 | 200 | 0 | 0 |
| C1 | 200 | 0 | 0 |
| **Total** | **1,000** | **0** | **0** |

The canonical review-task file remains at 1,000 pending tasks. Existing task-file source-lead counts remain 127 tasks, 254 URL references and 183 unique URLs; the new ten-record packet is separately documented and is not silently added to those task-file counts.

**STAGING ONLY.** No merge, main-branch write, public publish or production deployment was performed. All 1,000 entries remain on editorial hold. The independent review, complete George/Emma audio and real listening, browser/mobile verification on a release candidate, physical iPhone Safari evidence, Pages measurements, formal production asset preservation receipt and confirmed production deployment gates remain outstanding.


### Staging change-scope comparison

A GitHub compare from the previously tested implementation commit `eda56ccdbbe18ee4893dd829a53c8b19643b3279` to staging report commit `3624c1ccb2f968a6b66241ba479042fcdfc02ea1` returned **48 commits ahead, 0 behind**. The changed-file list was limited to CEFR-1000 research packets, release-gate/staging documentation, QA scripts/tests and staging workflows. It contained no path for the 54 production lessons, separate IELTS 1,000-word bank or established George/Emma production audio. This is a useful diff-scope check, not a formal before/after checksum receipt; the preservation gate therefore remains NOT_VERIFIED.


## Additional A2 POS, exact-sense and cross-level conflict research — 2 December 2026

A new ten-record author-side packet covers believe, order, course, fact, mind, become, cause, set, mean and matter (existing A2 task IDs CEFR1000-A2-0221, 0226, 0244, 0247, 0250, 0251, 0258, 0278, 0281 and 0291).

Key findings:
- believe / become: Cambridge search extracts label the selected verb senses A2; Oxford's 3000 headword/POS list places the verbs at A1. These are publisher-level differences, not grounds for automatic releveling.
- order: Cambridge's A2 noun sense is a restaurant request for food/drinks. The provisional ten-box commercial-order example is grammatical but does not instantiate that exact sense; Oxford lists the headword at A1.
- course: the classes/study-plan noun sense is A1 in the Cambridge extract and Oxford list, challenging the provisional A2 placement.
- fact: Cambridge's true-thing noun sense is A2; Oxford lists the noun headword at A1. Keep it separate from B1 “in fact” and B2 fact/fiction uses.
- mind: the provisional noun definition selects Cambridge's B1 mental-capacity noun, while the current example selects the B1 phrase “change your mind”; A2 “do you mind/never mind” are different constructions. Oxford's A2 headword/POS listing does not resolve the exact sense.
- cause: the current “make something happen” verb sense is Cambridge B2 in the captured extract, while Oxford lists the noun/verb headword at A2. The noun “cause” meaning reason/principle must not be conflated with the verb.
- set: the current A2 row is a verb. Cambridge's captured put/place verb sense had no visible CEFR label; other verb senses are B1/B2. Oxford's POS-specific search extract says set verb B1 and set noun A2. Do not transfer the noun label to the verb.
- mean: the provisional definition merges Cambridge's A2 “have a particular meaning” with the separate B1 “intend to express” sense; Oxford lists mean v. at A1.
- matter: the current definition/example select Cambridge's B2 situation/subject noun; the A2 evidence found is the fixed expression “what's the matter?”, not the same count-noun use. Oxford lists the headword at A2.

The Oxford 3000 PDF was opened and line-inspected: A1 section begins at line 4; the A2 section begins at line 919. Entries were observed at believe 77, become 69, course 177, fact 270, order 568, mean 476, cause 1044, matter 1401 and mind 1412. The Oxford set wordlist page returned HTTP 403; set noun A2 / set verb B1 remain search-result extracts. Cambridge records are publisher-owned search-result extracts observed 2026-12-02; the dictionary pages were not directly opened in this run. Oxford's headword/POS list is corroboration, not exact-sense certification. No automatic CEFR changes were made.

Myanmar/editorial prompts: distinguish ယုံကြည်သည် from ထင်သည်; မှာယူမှု from အမိန့်; သင်တန်း from သင်ရိုး; အမှန်ဖြစ်ကြောင်း သိထားသည့်အချက် from generic information; စိတ် from anatomical ဦးနှောက်; ဖြစ်လာသည် for change of state; verb ဖြစ်စေသည် from noun အကြောင်းရင်း; ချထားသည် from သတ်မှတ်သည် for different set senses; ဆိုလိုသည် from ရည်ရွယ်သည်; and ကိစ္စ/အကြောင်းအရာ from the A2 question ဘာဖြစ်တာလဲ။. Proposed Burmese translations are editorial prompts, not independently approved.

New files:
- draft/CEFR-1000-EVIDENCE-2026-12-02-A2-VERB-NOUN-POS-AND-EXACT-SENSE-CONFLICTS.json
- draft/CEFR-1000-EVIDENCE-2026-12-02-A2-VERB-NOUN-POS-AND-EXACT-SENSE-CONFLICTS.md
- scripts/qa/audit_cefr1000_a2_verb_noun_pos_conflicts.py
- tests/test_cefr1000_a2_verb_noun_pos_conflicts.py

The new A2 test file has 49 test methods (one baseline plus 48 adversarial mutations). The packet and audit pin the canonical shortlist/task blob SHAs and exact task IDs, validate publisher hosts, CEFR label scope, Oxford PDF line/section provenance, Myanmar/example notes and no-approval boundaries. The Git blob SHA separator was repaired to an actual NUL byte in commit 94556f6453993cb7f86192df384520f9bead47dc. Oxford A1/A2 section-heading metadata and summaries were corrected in commit 2859006316677bf11ecfe89b0ceb53709922f0a7. The canonical shortlist and review-task files remain unchanged.

### Fresh Actions evidence and repairs

- [Run 46773777661](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46773777661), commit 94556f6453993cb7f86192df384520f9bead47dc: 8/8 jobs passed. Actual A1/A2/B1/B2/C1 structural logs each report 200 provisional entries and zero structural errors. The preflight adversarial/default-deny job passed; its log blocks release because the separately approved manifest is missing and three release gates remain failed.
- [Run 46773777581](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46773777581), same commit: 13/13 jobs passed. The five level logs each report 200 provisional entries, 200 review tasks, 0 independently verified and release=BLOCKED.
- [Run 46773777712](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46773777712), same commit: 1/1 job passed because the independent-evidence gate correctly denied release. Its log explicitly reports 1,000 provisional entries and zero independently approved.
- [Run 46773777766](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46773777766), same commit: overall failure. Desktop Chromium, mobile Chromium, desktop WebKit and mobile WebKit each ran and passed five staging UI tests (20 browser tests total), confirming the WebKit system-dependency installation repair. Five broad adversarial-regression jobs failed: the A2 POS packet still had the section-heading metadata now corrected in 2859006316677bf11ecfe89b0ceb53709922f0a7, and the existing A2 contextual-nouns test used a repository-root path one directory too high. The latter is corrected to Path(__file__).resolve().parents[1] in this report commit. This was a staging UI matrix, not an approved-manifest release-candidate regression and not physical iPhone Safari.
- [Run 46773777599](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46773777599), same commit: 1/1 documentary go-live QC job passed as a report-only audit. Its log reports 0/1,000 independent word-review packets, no approved release manifest, no matched final desktop/mobile regression, no formal production-preservation receipt, and no production deployment. It checked the documented Pages limits and passed the protected-production-path diff check (“protected production assets untouched by staging migration”). Artifact: [go-live blocker report](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46773777599/artifacts/15552693339). This does not constitute a formal checksum preservation receipt or deployment.
- [Run 46773674134](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46773674134), commit 497a07c4fc4ac0527c69733649e0a4a87fd3955e: the A2 POS research job failed its baseline because five Oxford A1 section-heading values were incorrectly set to the A2 line; the corrected section metadata is in 2859006316677bf11ecfe89b0ceb53709922f0a7. The A2 contextual-nouns job also failed because its test root was one directory too high; corrected in this commit. These failures are recorded rather than described as passes.
- The fail-closed workflow run [46773777562](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46773777562) on commit 94556f6453993cb7f86192df384520f9bead47dc was cancelled before jobs began. Fresh verification of the corrected A2 POS job on the current staging head is still required.

The new A2 packet is separate from the canonical review-task file; the existing task-file source-lead counts remain 127 tasks, 254 URL references and 183 unique URLs. The new ten-record packet is not silently added to those administrative counts.

### Current release inventory

| Level | Written | Independently checked | Independently approved |
|---|---:|---:|---:|
| A1 | 200 | 0 | 0 |
| A2 | 200 | 0 | 0 |
| B1 | 200 | 0 | 0 |
| B2 | 200 | 0 | 0 |
| C1 | 200 | 0 | 0 |
| **Total** | **1,000** | **0** | **0** |

Final shortlist audio: 0/4,000 clips verified (1,000 headwords + 1,000 examples for each of George and Emma); real listening signoffs: 0. Physical iPhone Safari evidence: none. GitHub Pages production measurements: not verified. Formal production preservation receipt: absent. Production deployment: not confirmed. All entries remain on editorial hold and all mandatory release gates remain NOT_VERIFIED.

**STAGING ONLY.** No merge, main write, public publish or deployment.


## Recheck after A2 audit and test-path repairs — 2 December 2026

Current staging head at this report update: 75d052a867d0d52099b2ef6850d856cf3b2a44ae.

- [Run 46774367272](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46774367272) on this commit: the new A2 POS/sense research-integrity job passed, including all 49 tests and the frozen-source/provenance audit. The A2 contextual-nouns test also passed after changing its repository root to the tests-directory parent. The whole-manifest structural job passed. The overall fail-closed workflow conclusion is failure only because the human-evidence/production-release gate correctly denied release: no 1,000 independent signoffs, no complete George/Emma audio and listening receipts, no physical iPhone evidence, no hosting signoff, and no production/preservation evidence.
- [Run 46774367311](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46774367311): all 15/15 structural, cross-level and release-denial jobs passed on the same staging head.
- [Run 46774367280](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46774367280): browser/mobile staging regression is still in progress at this report update. Desktop Chromium, mobile Chromium and mobile WebKit each passed five UI tests; desktop WebKit was still installing browser/system dependencies, so no full matrix pass is claimed yet.

The A2 research job now passes on the corrected Oxford section metadata. The contextual test root fix is also verified. The overall human release gate remains blocked as intended. These are still staging/structural and simulated browser results, not final approved-manifest signoff or physical iPhone Safari evidence.


## Latest current-head CI recheck — 2 December 2026

The current staging head before this report refresh is 13f21767df7e7b1096e024bd1fc757382f1be472. The latest completed evidence is on its parent staging commit e26d7714bdc3b0c9e1b001f2b728b5990cec10ef.

- [Run 46774951039](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46774951039): **15/15 jobs passed**. Five-level structural checks, five Node cross-level structural checks, corrupted-provisional-data rejection, audio-evidence adversarial checks, approved-manifest release denial and C1 B2-source audit all passed.
- [Run 46774951016](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46774951016): overall conclusion **failure, fail-closed as intended**. All 20 source-integrity/level-structural jobs passed; the whole-manifest structural job passed; only the human-evidence/production-release gate failed. The new A2 verb/noun POS packet job passed all 49 tests and its source/provenance audit. The A2 contextual-nouns job passed all 61 tests and its publisher-source audit. The whole-manifest log reports A1=200, A2=200, B1=200, B2=200, C1=200 with no structural errors.
- The human gate log explicitly identifies the remaining blockers: independent review dimensions and reviewer identities/signatures missing; George/Emma British audio manifests and real listening receipts for all 2,000 clips per voice missing; physical-device iPhone Safari attestation missing; GitHub Pages source/published bytes, deployment duration, monthly bandwidth, build-frequency and custom-workflow measurements missing; confirmed production deployment missing; formal preservation hashes/receipt missing for exactly 54 lessons, the IELTS 1,000-word bank and established George/Emma production audio. The failure is the expected safety denial, not a successful release.
- [Run 46774951040](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46774951040) is the current staging browser/mobile matrix and remains **in progress**. Desktop Chromium and mobile Chromium each passed five tests; all five adversarial structural jobs passed. Desktop and mobile WebKit jobs were still running at this report update. No complete current-head browser matrix pass is claimed.
- [Run 46773981577](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46773981577) remains the latest completed documentary go-live QC: 1/1 report-only job passed, with protected production paths unchanged by the staging migration. Its log still reports no formal preservation receipt and no production deployment.

The A2 POS and contextual-nouns code repairs are now verified by fresh passing jobs. The human evidence gate remains blocked, and the WebKit browser matrix is not yet complete.


## Browser matrix completion and latest fail-closed run — 2 December 2026

Current staging head before this report refresh: d8c5f362edcd38b251ac110b8fc1e7e1592c0da9.

- [Run 46774951040](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46774951040) on commit e26d7714bdc3b0c9e1b001f2b728b5990cec10ef completed **successfully, 15/15 jobs**. Desktop Chromium, mobile Chromium, desktop WebKit and mobile WebKit each ran five tests and passed (20 staging browser tests total). All five adversarial structural jobs and the provisional structural/corruption/release-refusal jobs also passed. This is staging UI simulation, not physical iPhone Safari and not final approved-manifest regression.
- [Run 46775123910](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46775123910) on commit 13f21767df7e7b1096e024bd1fc757382f1be472 completed **successfully, 15/15 jobs** for five-level structural integrity, cross-level checks, corrupted-data rejection and controlled release denial.
- [Run 46775123956](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46775123956) on the same commit is still in progress. All source/research-integrity jobs (including A2 POS/sense, A2 contextual nouns, A2 cross-publisher, A1, B1, B2 and C1) and the whole-manifest structural job have passed; the human evidence/production gate is queued. No final conclusion is claimed yet.
- [Run 46775124009](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46775124009) on the same commit is still in progress. Desktop and mobile Chromium passed five tests each, all five adversarial structural jobs passed, and desktop/mobile WebKit jobs remain in progress.
- [Run 46774951016](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46774951016) completed with the expected fail-closed result: all 20 research/level-structural jobs and whole-manifest structural checks passed; the only failing job was the human evidence and production release gate. The A2 POS job passed 49 tests plus audit; the A2 contextual-nouns job passed 61 tests plus audit. Its human gate log explicitly blocks independent signoffs, reviewer roster/signatures, all George/Emma listening receipts, physical iPhone evidence, Pages measurements, production deployment and formal preservation hashes for 54 lessons, IELTS 1,000-word bank and established production audio.
- [Run 46773981577](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46773981577) remains the latest completed documentary go-live QC: report-only 1/1 passed; protected production paths were unchanged by the staging migration, but formal preservation receipts and deployment remain absent.

The 20-test browser matrix pass does not satisfy the final release gate because it is not the final approved manifest, is not a physical iPhone Safari review, and has no independent human signoff. All 1,000 remain on editorial hold.


## Latest structural, release-gate and A2 research recheck — 2 December 2026

Branch head immediately before this report refresh: `66b222787be2288d1bc13e9903de6f179d0f41bf`.  
Main remains `dca0db7aa30118ecc18350db8dc406e6cac91554`.  
Branch remains `cefr-5000-bilingual-qa-staging`.

### New A2 exact-sense research

A ten-record packet was added for **season, important, price, account, clear, contact, plan, cost, project, offer**:

- `draft/CEFR-1000-EVIDENCE-2026-12-02-A2-NOUN-FUNCTION-WORD-EXACT-SENSE-TRIAGE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-02-A2-NOUN-FUNCTION-WORD-EXACT-SENSE-TRIAGE.md`

Seven records show Cambridge/Oxford CEFR-label differences. Cambridge's selected exact-sense labels are A1 for **important**, A2 for **price, clear, contact, plan, cost, project, offer**, and B1 for **season, account**. The directly opened Oxford 3000 PDF lists **important, price, plan, cost, project** at A1; **season, account, clear, offer** at A2; and **contact** at B1. Oxford evidence is headword/POS-only, not exact-sense proof.

Important bilingual/example risks:
- **important:** the definition blends Cambridge A1 valuable/necessary and B1 influential senses; the example selects A1.
- **season:** “rainy season” selects Cambridge B1 special-time sense, while Oxford lists the noun at A2.
- **account:** the example and definition select the B1 bank sense; keep it distinct from the B2 report sense.
- **clear:** the definition combines understand and see senses; the example selects understand.
- **contact:** Cambridge A2 verb versus Oxford B1 headword/POS; the transitive example is grammatical.
- **plan:** Cambridge A2 decision noun versus Oxford A1 combined noun/verb line.
- **cost:** Cambridge A2 noun versus Oxford A1; “The cost of the ticket includes lunch” is structurally grammatical but semantically awkward.
- **project:** the example selects school/class work; the definition is broader. Cambridge advanced search evidence separately labels a broad planned-work sense B2.
- **offer:** the definition selects Cambridge A2 agree-to-give, but “They offer free lessons” selects the separate B1 provide/supply sense.

Myanmar prompts include `မိုးရာသီ` for the rainy-season context, `အရေးကြီးသော` for the A1 important sense, `ဘဏ်စာရင်း` for bank account, `ရှင်းလင်းသော` for instructions, `ကုန်ကျစရိတ်` for cost, and a more school-contextual rendering for project. These are editorial prompts, not independent Myanmar signoff.

All ten Cambridge target pages returned HTTP 403 on direct open; Cambridge evidence is explicitly recorded as publisher-owned search-result extracts. The Oxford PDF was directly opened and its line references recorded. Historical WordNet mapping and comprehensive named-entity adjudication remain unresolved.

The canonical shortlist and review-task JSON were not changed. The ten new records are a separate research packet, so the canonical task-file source-lead counts remain 127 tasks, 254 URL references and 183 unique URLs; this packet contributes ten additional author-side research records but not ten newly source-populated canonical tasks.

### Commits for this tranche

- Research JSON: `f6effdbc67d5401a73638077805ec48c367be647`
- Research note: `39789d49179577d543a6b6c6e24c56db82e6e2ad`
- Audit: `d895cf99f386025708feabf12291e1852107061c`
- Adversarial tests: `2f7edd81afa37375df83efd374f50f6cb28229bc`
- Audit provenance repair: `98e439f30132ee230800d67815a622eac69c9cd7`
- Test repair: `9a45a7dc65d1ee2625cea7e4102f279ab793b20e`
- Parallel workflow integration: `bef8e045a2d2040b8c3a7fe7934184e71559eba6`
- Release-gate evidence update: `05ac69521d915898a6022e3c777d590bf7cd2c5f`
- Release-gate test-inventory correction: `66b222787be2288d1bc13e9903de6f179d0f41bf`

The new A2 integrity job is wired into the parallel workflow and is a dependency of the final release-readiness gate. The packet has 54 adversarial test methods. Its fresh Actions run ID, job conclusion and logs remain NOT_VERIFIED; the commit-status query for gate-evidence commit `66b222787be2288d1bc13e9903de6f179d0f41bf` returned no status records. No pass is claimed.

### Actual GitHub Actions evidence

- [Run 46775275968](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46775275968) on `d8c5f362edcd38b251ac110b8fc1e7e1592c0da9`: **15/15 jobs passed**. Five-level structural checks, cross-level checks, corruption rejection, release refusal and configured research integrity passed.
- [Run 46775276422](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46775276422) on the same commit: **21/22 jobs passed; overall failure was the expected fail-closed human-evidence gate**. The five level-specific structural jobs and whole-manifest structural job passed. A2 POS/sense passed 49 tests and its audit; A2 contextual nouns passed 61 tests and its audit. Human gate job `143099570399` failed because reviewer identities/signatures, George/Emma British audio manifests and real listening receipts, physical iPhone Safari evidence, GitHub Pages measurements, confirmed production deployment and formal preservation hashes/receipt are absent.
- [Run 46775275956](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46775275956): current browser/mobile matrix remains **in progress**. Desktop Chromium, mobile Chromium, desktop WebKit and all five adversarial level jobs have passed; mobile WebKit remains in progress. No final run conclusion is claimed.
- [Run 46774951040](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46774951040): **15/15 jobs passed**, including 20 staging browser tests across desktop/mobile Chromium and WebKit. This is staging simulation on an older commit, not final approved-manifest regression or physical iPhone Safari QA.
- The new A2 noun/function-word job has no verified run ID or conclusion yet. The commit-status query for the evidence update returned no status records; this is **NOT_VERIFIED**, not a pass.

### Current inventory

| Level | Written | Independently checked | Approved |
|---|---:|---:|---:|
| A1 | 200 | 0 | 0 |
| A2 | 200 | 0 | 0 |
| B1 | 200 | 0 | 0 |
| B2 | 200 | 0 | 0 |
| C1 | 200 | 0 | 0 |
| **Total** | **1,000** | **0** | **0** |

All 1,000 entries remain on editorial hold. The 10 new research records do not count as independent checks or approvals.

### Mandatory release blockers

1. Independent English, fluent Myanmar, original-example, exact-sense and source-backed CEFR review: **0/1,000**.
2. George and Emma British headword/example audio: **0/4,000 verified clips**; real listening signoff: **0/4,000**.
3. Final approved-manifest desktop/mobile browser regression: not verified.
4. Physical iPhone Safari review: no evidence.
5. GitHub Pages hosting-limit measurements: not verified.
6. Formal preservation receipt/checksums for 54 lessons, the separate IELTS 1,000-word bank and established George/Emma production audio: not verified.
7. Confirmed production deployment and live HTTP verification: not present.

No merge, main update, public publish or production deployment was performed. Production lessons, IELTS bank and established production audio were not among the files changed in this tranche; a formal preservation receipt is still missing. **STAGING ONLY.**



## Additional substantive B1 research added this run (2026-12-02)

A dated ten-record B1 cross-publisher packet was added:

- `draft/CEFR-1000-EVIDENCE-2026-12-02-B1-CROSS-PUBLISHER-LEVEL-AND-SENSE-CONFLICTS.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-02-B1-CROSS-PUBLISHER-LEVEL-AND-SENSE-CONFLICTS.md`

The records are **direction, independent, weekend, wonder, cash, clearly, effort, imagine, impact, cancer**. Eight B1-lane entries are challenged by lower-level or cross-publisher evidence; five have Cambridge/Oxford level disagreements; **wonder** has a static-PDF/current-online Oxford discrepancy (legacy PDF B2 vs current online search-index B1); **effort** is the clearest B1 alignment. Oxford labels are headword/POS-level evidence only, not exact-sense certification.

Important editorial prompts:
- **direction:** singular positional sense is Cambridge B1; plural *directions* meaning instructions is A2. Keep `ဦးတည်ချက်` distinct from `လမ်းညွှန်ချက်များ`.
- **independent:** Cambridge distinguishes B1 personal autonomy from B2 not-controlled/not-influenced. The frozen definition appears closer to B2; Myanmar wording should not collapse self-reliance and freedom from outside influence.
- **weekend:** Cambridge and Oxford static PDF both list the common noun at A1; the frozen example is grammatical British English but the B1 lane is unsupported by this selected sense.
- **wonder:** frozen verb/example fit Cambridge B1. Older static Oxford PDF shows B2 while current online search extract shows B1; direct online page access was unavailable, so preserve both observations.
- **cash:** notes-and-coins sense is Cambridge/Oxford A2; Cambridge separately has B1 for money in any form.
- **clearly:** `ရှင်းလင်းစွာ` and “speak clearly” select A2 intelligibility, not the B1 obvious/certain stance adverb.
- **effort:** `ကြိုးစားအားထုတ်မှု` is natural; “regular effort” is uncountable in the example.
- **imagine:** mental-picture sense is Cambridge B1; Oxford lists the headword/POS at A1. Keep separate from the B2 probably-true sense.
- **impact:** powerful-effect noun sense is Cambridge B2; Oxford lists the noun headword/POS at B1. Physical-force noun and verb are distinct.
- **cancer:** Cambridge disease noun sense is B1; Oxford headword/POS is B2. Capitalized Cancer also has a zodiac/constellation use; this is a targeted collision note only.

Cambridge direct opens for all ten pages returned HTTP 403; those are search-result extracts only. The Oxford static PDF was directly opened and line/page locators were pinned. Current Oxford online wordlist search extracts were recorded for seven words, but those pages were not directly inspected. Historical WordNet mapping and comprehensive named-entity screening remain pending.

The ten task IDs are linked in the packet, which retains the dated source URLs and observation provenance. The canonical review-task JSON remains byte-identical to its frozen blob `2a4a098a23910ebdf56d1507fe69e5d822848477`; this preserves compatibility with existing cross-level source audits. All ten tasks remain pending, with no reviewer identity/signature, approval or editorial-hold changes. The canonical shortlist is unchanged.

Safeguards added:
- `scripts/qa/audit_cefr1000_b1_cross_publisher_conflicts.py`
- `tests/test_cefr1000_b1_cross_publisher_conflicts.py` (**33 adversarial tests**)
- Parallel `b1-cross-publisher-level-sense-research-integrity` job, included in the fail-closed release-readiness dependency list.

### CI findings and repair

The first push-triggered Actions batch after the temporary task-file edit exposed compatibility failures: several established audits and regression suites correctly rejected the changed frozen review-task blob or changed task observation dates. The canonical task JSON has now been restored exactly to its previous blob; the new dated source URLs remain in the separate B1 research packet. The C1 current-task pin is reset to the restored baseline, the B1 audit checks the immutable task snapshot rather than requiring new URLs to be copied into that file, and the research note now includes the frozen source SHAs required by the shared evidence-note validator.

The failed temporary-version run [46790599509](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46790599509) is not treated as a pass. Fresh Actions verification after this restoration commit is pending.

### Canonical source-link inventory (review-task file)

| Level | Tasks with existing author-side source leads | URL references |
|---|---:|---:|
| A1 | 32 | 52 |
| A2 | 15 | 32 |
| B1 | 15 | 17 |
| B2 | 23 | 54 |
| C1 | 42 | 99 |
| **Total** | **127** | **254** |

There are **183 unique URLs** across these 127 canonical task source leads. The ten new research records are a separate dated evidence packet and are not counted as changes to the canonical review-task source inventory.


### Historical original-source provenance risk (prior dated audit)

The [2026-11-28 source-provenance gap audit](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/blob/cefr-5000-bilingual-qa-staging/draft/CEFR-1000-EVIDENCE-2026-11-28-SOURCE-PROVENANCE-GAP-AUDIT.md) (blob `3ea7daa91d56378c9dfb57be4e7a8a26a6a3161a`) found **0/1,000 exact-sense CEFR labels in the original source metadata**: A1 had only a generic Oxford wordlist information URL, while the 800 A2–C1 source records had empty original level/English/Burmese fields. The source-status distribution included 704 AI-assisted drafts and one preserved C1 `alacrity` quarantine (original reason `C1_VS_C2_UNSUPPORTED_REQUIRES_GRADED_SENSE_SOURCE`; Oxford A2 signal). The prior surface audit found no literal WordNet marker in the shortlist or seven original source files, but explicitly did not prove the absence of historical WordNet derivation. It also did not complete named-entity homograph screening. These findings are retained as a dated historical snapshot, not presented as current review-task source counts or independent approval.


### Latest Actions results and small test repair (2026-12-02)

On commit `24a35928549dc3d6ae11ce6000ac0cb4f529c46e`:
- [Structural QA run 46791743108](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46791743108): **15/15 jobs passed**, including A1–C1 structural integrity, Node cross-level checks, corrupted-data rejection, audio-evidence adversarial checks and staging release denial.
- [Staging structural checks run 46791743246](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46791743246): **8/8 jobs passed**, including A1/A2/B1/B2/C1 structural checks, adversarial default-deny and provisional review provenance.
- [Independent evidence gate run 46791743083](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46791743083): passed by correctly confirming authenticated evidence is still missing; this is not an approval.
- [Fail-closed run 46791743309](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46791743309): still running at last read. The new B1 research job ran 33 tests; 30 passed and three test assertions expected the old audit-message wording after the audit was expanded to include the historical WordNet and named-entity surface audit. The validation itself returned the intended blockers; the three test expectations have been corrected in the next commit.
- [Browser/mobile regression run 46791743110](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46791743110): desktop Chromium and mobile Chromium passed; desktop/mobile WebKit were still running. Full adversarial suite jobs failed only on the same three B1 assertion-message expectations; rerun pending.
- [Go-live evidence QC run 46791743224](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46791743224): documentary gate was still in progress at last read after adding the missing source URLs and task IDs to the evidence note.

The test repair changes only expected audit-message strings; it does not weaken validation. Fresh Actions verification is pending.


### Follow-up B1 test-message repair

The first rerun on `eb9fcded51979c9f32e2ec8b29f260bc5f4fbf69` reduced the B1 cross-publisher tranche's failures from three to one. The remaining failure was a second assertion in `test_wordnet_lineage_remains_unresolved` that still expected the previous message text `WordNet status`; the audit correctly emitted the more specific `historical WordNet surface finding`. That final assertion has now been aligned with the unchanged audit message. This is a test-expectation-only repair; the 33 validation cases and fail-closed conditions are unchanged. Fresh reruns are pending.


## Latest verified staging QA and release blockers (2026-12-02)

**Latest tested code commit:** `11295e4f3088a28b113252d68fc32c1e57760ac4` on `cefr-5000-bilingual-qa-staging`.

- [Five-level structural QA — run 46792171840](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46792171840): **15/15 jobs passed** on the tested commit. A1/A2/B1/B2/C1 structural jobs, cross-level checks, and release-denial/audio-corruption checks passed.
- [Desktop/mobile browser matrix — run 46792171987](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46792171987): **15/15 jobs passed**. Desktop Chromium, desktop WebKit, mobile Chromium and mobile WebKit passed; all five level-specific adversarial suites and provisional structural jobs passed. This is automated staging UI/browser simulation, not a physical iPhone Safari review and not final regression against an independently approved release manifest.
- [Fail-closed release-readiness — run 46792171907](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46792171907): **22 research/structural preflight jobs passed**, including the new B1 cross-publisher job (33/33 adversarial tests plus audit) and whole-manifest checks (A1–C1 each 200, errors=[]). The final human/production evidence gate failed closed, so the run conclusion is failure by design until genuine evidence is supplied.
- [Documentary go-live QC — run 46791743224](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46791743224): passed as a report-only check on the commit containing the updated B1 evidence note. Source URL/task-ID/observation/SHA validation passed and protected production paths were unchanged. It explicitly does not constitute deployment or release approval.
- [Independent-evidence absence check — run 46792171907](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46792171907): the final gate confirms missing reviewer identities/signatures and no independent approval; no word was promoted.

### Current release blockers confirmed by the final gate log

1. **Independent review:** 0/1,000 approved. English definition, fluent Myanmar, original example, exact-sense/CEFR, pronunciation, named-entity, historical WordNet, cross-level and unsubstantiated-CEFR review fields still lack independent approval; reviewer identities and signed timestamps are missing.
2. **George and Emma audio:** each voice still requires 1,000 headword plus 1,000 example clips (2,000 per voice; 4,000 total), British-English asset manifests/checksums and real human listening signoff for every clip. Verified final-shortlist clips and real listening receipts remain 0.
3. **Physical iPhone Safari:** no real-device model/iOS/Safari/tester/date/routes/results evidence. Automated mobile WebKit is not a physical iPhone.
4. **GitHub Pages hosting:** actual measurements are still missing: source repository bytes, published artifact bytes, deployment duration, forecast monthly bandwidth, builds in the last hour and whether the actual production publish path uses a custom Actions workflow. Dated measurement evidence and reviewer are also missing.
5. **Production deployment:** no confirmed production deployment run, deployed release SHA, production URL/HTTP verification or deployment timestamp for the approved 1,000-word manifest.
6. **Production preservation:** formal before/after hashes and receipt are missing for exactly 54 existing lessons, the separate IELTS 1,000-word bank and established George/Emma production audio. The staging diff check found no protected production paths changed in the documentary-QC commit, but that is not a substitute for the required preservation receipt.

### GitHub Pages policy reference (checked 2026-12-02)

GitHub's current official limits page states: source repositories are recommended to stay at or below **1 GB**; published sites may be no larger than **1 GB**; deployments time out after **10 minutes**; bandwidth has a **100 GB/month soft limit**; and builds have a **10/hour soft limit**, except when the site is built and published using a custom GitHub Actions workflow. [Official GitHub Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits). These are documented policy thresholds only; the actual CEFR release repository/artifact size, deployment duration, bandwidth forecast and build rate have not yet been measured, so the hosting gate remains NOT_VERIFIED.

**Release decision:** STAGING ONLY. No merge, public publish, main-branch modification or production deployment was performed. All 1,000 entries remain on editorial hold.


## AI-reviewed release profile — progress (2 December 2026)

The user selected an AI-reviewed first-release path so the project does not wait for manual human review, manual audio listening or a physical iPhone check. The existing human/production release gate has **not** been weakened; a separate AI-reviewed profile is being built with explicit disclosure that it is not independently human-reviewed.

### AI review coverage

A separate, read-only register is now present:

- `draft/CEFR-1000-AI-REVIEW-REGISTER.json`
- `draft/CEFR-1000-AI-REVIEW-2026-12-02-B2-THIRD-TRANCHE.md`
- `draft/CEFR-1000-AI-REVIEW-2026-12-02-A1-COMMON-VERBS.md`
- Validator: `scripts/qa/validate_cefr1000_ai_review_register.py`
- Adversarial tests: `tests/test_cefr1000_ai_review_register.py`
- Staging workflow: `.github/workflows/cefr-1000-ai-review-register.yml`

| Level | Total | AI-reviewed | Pending AI review | AI-reviewed holds | AI-reviewed pass |
|---|---:|---:|---:|---:|---:|
| A1 | 200 | 10 | 190 | 10 | 0 |
| A2 | 200 | 10 | 190 | 10 | 0 |
| B1 | 200 | 0 | 200 | 0 | 0 |
| B2 | 200 | 10 | 190 | 10 | 0 |
| C1 | 200 | 0 | 200 | 0 | 0 |
| **Total** | **1,000** | **30** | **970** | **30** | **0** |

The first B2 AI tranche covers **broad, heavily, hide, print, reporting, closely, constantly, contest, hardly** and **motor**. All ten remain on AI editorial hold because the tranche found exact-sense CEFR conflicts, a missing CEFR label, source-access limitations or bilingual refinements.

A second, A1 common-verb AI tranche now covers **read, have, like, know, see, want, go, need, work** and **love**. All ten remain on AI editorial hold. The review found several actionable bilingual and sense-alignment issues: *work* combines a paid-job sense with a broader activity definition; *have* uses a family-relationship example with an ownership-only definition and an overly literal Myanmar synonym; *see* includes တွေ့သည် for a visual-perception example; *know* blends factual knowledge with understanding; *love* combines family affection with liking things; and *want/like* need simpler register guidance. The examples for *read, go, need, like* and *love* are grammatical, while the *read* audio must preserve present /riːd/ versus past /red/. The Cambridge A1 labels are official search-index extracts with direct dictionary-page access unconfirmed; they remain author-side leads, not independent verification.

The AI review records English-definition, Myanmar-meaning, example, exact-sense CEFR, cross-level, WordNet-provenance, named-entity and unsubstantiated-CEFR findings. No row is release-eligible.

The AI register is bound to these frozen Git blobs:

- Shortlist: `475e68ae17ab97bd937e73e5ce4794e0dcd76551`
- Review tasks: `2a4a098a23910ebdf56d1507fe69e5d822848477`
- Source evidence register: `0d2f469fa6a79e91725c73a1d7cda3a7518dddac`
- B2 third-tranche packet: `ef03f7c52b5b62e8102247502269b411758e05d5`
- A1 common-verb packet: `acf3b455549f75614c28514c1488735d52c4ec9a`

All 1,000 canonical shortlist entries remain on editorial hold. The separate AI register does not write human review fields, reviewer identities, independent signatures or release approvals.

### A1 common-verb AI review tranche (2 December 2026)

The ten assessments are stored in the separate AI register and bound to `draft/CEFR-1000-EVIDENCE-2026-12-02-A1-COMMON-VERB-EXACT-SENSE-TRIAGE.json` (blob `acf3b455549f75614c28514c1488735d52c4ec9a`). The packet records Cambridge official search-result extracts observed 2026-12-02; direct page access was not confirmed. The A1 tranche has 10 AI_REVIEWED_HOLD, 0 AI_REVIEWED_PASS and 0 release-eligible. The shortlist, review-task file and all canonical human-review fields remain unchanged. No historical WordNet mapping or exhaustive named-entity scan is claimed.

### Latest verified AI-review and staging CI (2 December 2026)

- [AI review register integrity — run 46798432683](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46798432683), commit `c703e1f75649eb95853b289231b8cc62a6c0ad17`: **1/1 job passed**. The actual log confirms the 1,000-row source-bound validator passed, **16 AI-register adversarial tests passed**, **28/28 B2 third-tranche tests passed**, and **32/32 A1 common-verb tests passed**.
- [Staging structural checks — run 46798432687](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46798432687), the same commit: **8/8 jobs passed**, including release-preflight/default-deny checks, fail-closed review provenance, adversarial tests and structural checks for A1, A2, B1, B2 and C1.
- [Documentary go-live QC — run 46798432746](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46798432746), the same commit: **1/1 job passed** as a report-only QC. The log explicitly says release remains blocked: 0/1,000 independent approvals; no verified George/Emma listening receipts; no final matched browser evidence on the current snapshot; no physical iPhone evidence; no actual Pages measurements; and no final preservation/deployment evidence. It confirms protected production assets were untouched by the staging migration. The blocker report was uploaded as [artifact 15564029182](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46798432746/artifacts/15564029182) (SHA-256 `61c035b860e346ee1f7fe6aa63b1077f468ece30729862c1692b833d746ca420`).
- [Legacy fail-closed QA — run 46798432558](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46798432558), the same commit: **24/25 jobs passed**; the final legacy human/production gate failed because independent review, real listening, physical iPhone, hosting, preservation and deployment evidence are absent. This is not the AI-reviewed profile and is not a release approval.
- The earlier pre-fix run [46798100955](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46798100955) failed because the AI test import referenced the missing `A1_PACKET_PATH` constant. The constant was added and source-bound validation plus all AI-register, A1 and B2 tests passed in run 46798432683.
- The staging QA workflow now includes the source-bound AI register validator and its adversarial/A1/B2 test suites. On the latest tested code commit `7dc7440af16ea25f8dbb26ea8dc99a3aed1522c1` (the subsequent commit updates only this staging report), [AI register run 46798806205](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46798806205) passed **1/1 job**. [Structural run 46798806303](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46798806303) passed **15/15 jobs**. The integrated [staging QA/browser run 46798806249](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46798806249) has **15 of 16 jobs completed successfully** at the time of this report: all five provisional structural jobs, all five adversarial jobs, the mutation suite and AI-register suite passed; desktop Chromium, mobile Chromium and mobile WebKit each passed **5/5** browser tests. Desktop WebKit is still installing its browser dependencies, so its final result and the overall run conclusion are not yet verified.
- [Legacy fail-closed QA run 46798806295](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46798806295) completed with **24/25 jobs passed**; its final human/production gate failed because independent human approvals, real listening, physical iPhone evidence, actual hosting measurements, preservation receipts and deployment evidence are absent. This is the legacy gate, not an AI-profile pass.
- The latest verified `main` SHA remains `dca0db7aa30118ecc18350db8dc406e6cac91554`; only `cefr-5000-bilingual-qa-staging` was updated. No production deployment or physical iPhone test is claimed.


### Verified automation on the new staging work

- [AI review register integrity — run 46795366022](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46795366022), validator commit `2fad1586764784ad0cbd3aa825202133a21357a0`: **1/1 job passed**. The log reports the 1,000-row binding check passed, **13 AI-register adversarial tests passed**, and **28/28 B2 third-tranche integrity tests passed**.
- [Staging structural/browser regression — run 46795280813](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46795280813), tested commit `b6e5de7a384de586d30714ddb454e5decfa0c6ef`: **15/15 jobs passed**. Five level-specific structural jobs and five adversarial jobs passed. Desktop Chromium, desktop WebKit, mobile Chromium and mobile WebKit each passed **5/5** browser tests (20/20 total).
- [Whole-manifest structural regression — run 46795280833](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46795280833), commit `b6e5de7a384de586d30714ddb454e5decfa0c6ef`: **15/15 jobs passed**, including the per-level structural and fail-closed checks.
- [Legacy fail-closed release-readiness — run 46795280804](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46795280804): research and structural jobs passed, but the final human/production gate failed as expected because its human-review, human-listening, physical-iPhone, hosting, preservation and deployment evidence is absent. This is not evidence that an AI-reviewed release is ready.

### Audio design correction for the AI profile

The existing staging generator maps the 1,000-word list to **1,996 distinct text passages** because some headword/example strings are exact duplicates. With George and Emma, that is **3,992 unique physical recordings**, while the manifest must map all **2,000 headword/example uses per voice** (4,000 voice-use slots). The current human gate's flat 4,000-physical-clip expectation should be replaced in the AI profile by unique-file counts plus complete use-to-file mapping; it must not generate duplicate MP3s just to satisfy a misleading count.

The existing full-audio candidate workflow is staging-only and technically validates MP3 format, decode and SHA-256. No audio candidate has been generated yet. Generation is deferred while the 30 AI editorial holds remain unresolved, because changes to the English/Myanmar translation/example text would make the candidate stale. Once the source text is stable, the existing 16-shard Kokoro workflow can produce the 3,992 unique George/Emma MP3 candidates without touching production assets. The AI profile still needs an automated speech-recognition/transcript and media-integrity gate; those checks are not human listening signoff and must be labelled accordingly.

### AI-reviewed release policy

The separate policy is recorded in `draft/CEFR-1000-AI-RELEASE-POLICY.md`. Manual independent review, human listening and physical iPhone review are not prerequisites for the selected AI-reviewed profile, but their absence must be disclosed. Automated editorial coverage, machine audio QA, desktop/mobile browser regression, actual GitHub Pages measurements, production-asset preservation hashes and deployment verification remain required. No merge, public deployment, main-branch change or production-asset modification was performed.

**Current decision:** STAGING ONLY. AI review is 35/1,000; 35 holds remain unresolved; 965 entries are still pending AI review; 0 entries are release-eligible.


### A2 cross-publisher AI review tranche (2 December 2026)

Fifteen A2 entries have now been assessed against the existing dated Cambridge/Oxford packet: **actually, company, someone, health, information, story, area, team, change, job, almost, able, available, while** and **future**. All fifteen remain `AI_REVIEWED_HOLD`.

Key findings:
- Publisher-level differences: Cambridge A2 exact-sense labels versus Oxford A1 headword/POS placements for company, someone, health, information, story, area and team. These are not automatic releveling instructions.
- Sense/example mismatches: area and team examples select B1 uses; change's meeting-time example selects the A1 switch sense; job's paid-employment sense is A1 while a separate task sense is A2.
- Bilingual refinements: health's definition/gloss adds a mind component beyond the selected body-condition sense; story needs a Myanmar gloss broad enough for real and imagined narratives; information should preserve uncountable grammar and may use the concise gloss အချက်အလက်.

The Cambridge observations remain official search-index extracts with direct page access unconfirmed (HTTP 403); Oxford word-list evidence is headword/POS only. No historical WordNet mapping, exhaustive named-entity screen or independent signoff is claimed. The shortlist and canonical human-review tasks remain unchanged.


## Current verified snapshot — 2 December 2026

### AI editorial coverage

The source-bound AI review register currently records the following counts. The canonical shortlist remains unchanged at 200 entries per CEFR level, all still on editorial hold. AI review is separate from independent human approval.

| Level | Written | AI reviewed | AI pass | AI hold | Pending AI review | Independently approved |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 10 | 0 | 10 | 190 | 0 |
| A2 | 200 | 15 | 0 | 15 | 185 | 0 |
| B1 | 200 | 0 | 0 | 0 | 200 | 0 |
| B2 | 200 | 10 | 0 | 10 | 190 | 0 |
| C1 | 200 | 0 | 0 | 0 | 200 | 0 |
| **Total** | **1,000** | **35** | **0** | **35** | **965** | **0** |

All 30 AI-reviewed entries remain HOLD. No AI pass, release eligibility, human reviewer identity, human signature or canonical approval has been written. The AI register now supports a future `AI_REVIEWED_PASS` state only when all eight review dimensions have resolved findings; statuses such as HOLD, REVISE, UNVERIFIED, SURFACE_SCAN_ONLY and unresolved limitations block an AI pass. An AI pass still cannot set independent approval or release eligibility.

### AI-reviewed release profile

A separate fail-closed AI release profile is now implemented:
- Evidence: `draft/CEFR-1000-AI-RELEASE-GATE-EVIDENCE.json`
- Policy: `draft/CEFR-1000-AI-RELEASE-POLICY.md`
- Validator: `scripts/qa/validate_cefr1000_ai_release.py`
- Adversarial tests: `tests/test_cefr1000_ai_release.py`
- Workflow: `.github/workflows/cefr-1000-ai-release-readiness.yml`

The AI profile does not require manual independent review, human listening or physical iPhone Safari. It requires explicit public disclosure that those checks were not performed. It still requires 1,000 AI pass entries with zero HOLD/pending, complete George/Emma British-English machine-audio generation and ASR, exact-candidate desktop/mobile regression, actual Pages measurements, protected-asset before/after hashes and confirmed production deployment. The workflow performs no merge, deployment or production writes. Its final release-verification job runs only after an explicit manual workflow-dispatch input.

### Verified CI evidence

- [AI review register integrity — run 46812104137](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46812104137): **1/1 job passed**. The log reports 20 AI-register adversarial tests, 32 A1 common-verb tests, 28 B2 third-tranche tests and 47 A2 cross-publisher tests passed. The validator confirms 35 source-packet-bound AI assessments (35 HOLD, 0 PASS), 965 pending and no human/release approval writes.
- [AI-profile preflight — run 46812104112](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46812104112), tested commit `e1d613a7a21d8f6190af341dcab00ef6c7d885c8`: **8 jobs total, 7 success and 1 intentionally skipped**. All five CEFR structural jobs and AI register integrity passed; the staging-blocked assertion passed with 13 AI-release-gate adversarial tests and confirmed 35 AI assessments (35 HOLD, 965 pending). Final release verification was skipped because no release dispatch was requested.
- [Staging structural/browser regression — run 46811140782](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46811140782), tested commit `c7c5fe8b42b2d3d2d7a941f4fd9b8541aa8578ab`: **16/16 jobs passed**. Desktop Chromium, desktop WebKit, mobile Chromium and mobile WebKit each passed **5/5** tests (20/20 total). This is staging regression evidence only, not final AI-manifest release-candidate regression.
- A transient frozen-input SHA framing defect caused [run 46811401387](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46811401387) to fail its staging assertion. The Git blob delimiter was corrected; [run 46811439464](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46811439464) then verified the actual shortlist, review-task and AI-register blob SHA bindings successfully.
- Earlier AI validator runs also exposed a summary-print variable error; this was fixed in commit `c7c5fe8b42b2d3d2d7a941f4fd9b8541aa8578ab`, after which the AI register and AI-profile preflight workflows passed.

### Remaining release blockers

The AI release evidence file remains `STAGING_HOLD_NOT_RELEASE_READY` with six blockers:
1. Only 30/1,000 entries have AI assessments; all 30 remain HOLD and 970 are pending.
2. Final George/Emma British-English audio has not been generated; manifests, media-integrity reports and ASR reports are absent.
3. Final AI-manifest desktop/mobile regression has not been run against a release-candidate commit.
4. GitHub Pages repository/site size, deployment duration, monthly bandwidth and build-rate measurements are missing.
5. Before/after hashes are missing for the 54 lessons, separate IELTS 1,000-word bank, established George/Emma production audio and privacy-sensitive assets.
6. No authorised production deployment evidence exists.

No audio or ASR run, formal preservation receipt, hosting clearance or production deployment is claimed. No physical iPhone Safari review is required for this AI profile, and none is claimed. Main remains at `dca0db7aa30118ecc18350db8dc406e6cac91554`; staging work remains on `cefr-5000-bilingual-qa-staging`. Protected production assets were not included in the commits made during this run, but a formal before/after preservation hash receipt is still required.


### A2 cross-publisher tranche — additional five AI assessments

The remaining five records in the same frozen packet were assessed: **almost, able, available, while** and **future**. All five remain `AI_REVIEWED_HOLD`.

- `almost`: Cambridge A2 exact-sense and Oxford A2 headword/POS evidence align; the example `The classroom was almost empty` correctly uses almost as a degree adverb. Keep `နီးပါး` as the broad gloss.
- `able`: Cambridge A2 and Oxford A2 align for the `be able to` ability/possibility construction. The example uses `be able to + bare infinitive`; Myanmar gloss needs a more natural register choice.
- `available`: Cambridge A2 and Oxford A2 align for ready-to-use/obtain. `အသုံးပြုနိုင်သော` is closer for a meeting room than the broader `ရရှိနိုင်သော`.
- `while`: Cambridge A2 and Oxford A2 align for the temporal conjunction. `နေစဉ်` is the concise Myanmar gloss; B1 comparing and B2 although uses remain separate.
- `future`: the current definition/example select the time-to-come noun (Cambridge B1; Oxford A1 headword/POS), not the A2 grammatical future form. The row remains held until the intended sense is changed and re-sourced.

All five retain the same Cambridge direct-access limitation (official search extracts, HTTP 403) and Oxford headword/POS-only scope. WordNet lineage and exhaustive named-entity screening remain unresolved; no independent approval was written.


### Latest post-tranche CI update

The additional five A2 AI assessments were committed in `d5731e7738ff119636d9713c3db7b6fbc6bcf3e2`; a test-fixture hold-count mismatch was corrected in `e1d613a7a21d8f6190af341dcab00ef6c7d885c8`. The corrected [AI register run 46812104137](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46812104137) passed 1/1 job, including 20 AI-register tests and the 47-test A2 source-packet suite. The corrected [AI-profile preflight 46812104112](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46812104112) passed all required staging checks (7 success, 1 final-release job skipped by design).

A newer staging browser/structural run `46812104125` on the current code commit was still in progress at report time. Until it completes, the latest fully verified browser matrix remains run `46811140782` (16/16 jobs, 20/20 browser tests) on the earlier staging commit `c7c5fe8b42b2d3d2d7a941f4fd9b8541aa8578ab`. Neither run is final AI-manifest release-candidate QA.


---

## Latest AI-reviewed staging update — 2 December 2026

**Observed:** 2026-12-02  
**Current staging snapshot at report preparation:** branch head `bbe0a9e6df8c18abe1b21ddc3abc7ee2029d2485`.  
**Release state:** `STAGING_HOLD_NOT_RELEASE_READY`.

### B1 next-tranche research and AI assessment

A new ten-record packet covers B1 provisional tasks `CEFR1000-B1-0411`–`CEFR1000-B1-0420`:

- `draft/CEFR-1000-EVIDENCE-2026-12-02-B1-NEXT-TRANCHE-EXACT-SENSE-TRIAGE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-02-B1-NEXT-TRANCHE-EXACT-SENSE-TRIAGE.md`
- Audit: `scripts/qa/audit_cefr1000_b1_next_tranche.py`
- Adversarial tests: `tests/test_cefr1000_b1_next_tranche.py`

The packet retains 18 unique Cambridge/Oxford source URLs and 2 December observation dates. Evidence was captured from official search-index or indexed dictionary/wordlist extracts; direct page opening was not verified. Oxford wordlist labels are recorded as headword/POS evidence only, never exact-sense proof.

The ten entries are **civil, none, ship, worst, band, fan, lack, multiple, operation** and **organization**. Findings: ship and worst are A2 in both captured publisher markers; band is A1; fan has a Cambridge B1 device-sense label versus Oxford A2 noun/POS; lack has B1 noun alignment (while a separate Cambridge verb sense is B2); operation's current business-operations sense is not the Cambridge B1 planned-activity sense and Oxford lists the noun at B2; organization has Cambridge B1 versus Oxford A2; civil, none and multiple have no captured exact-sense CEFR label. The civil-rights example does not cleanly illustrate the selected civil adjective definition. The none example's plural agreement is acceptable informally, but the note records the formal-style variation.

All ten B1 rows were added to the separate AI review register as `AI_REVIEWED_HOLD`. No canonical shortlist or independent-review task was changed. No human reviewer, independent signoff, WordNet mapping or exhaustive named-entity screening is claimed.

### Current exact AI-review counts

| Level | Written | AI reviewed | AI HOLD | AI PASS | Pending AI review | Independently approved |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 10 | 10 | 0 | 190 | 0 |
| A2 | 200 | 15 | 15 | 0 | 185 | 0 |
| B1 | 200 | 10 | 10 | 0 | 190 | 0 |
| B2 | 200 | 10 | 10 | 0 | 190 | 0 |
| C1 | 200 | 0 | 0 | 0 | 200 | 0 |
| **Total** | **1,000** | **45** | **45** | **0** | **955** | **0** |

The 1,000 canonical entries remain on editorial hold. The 45 AI assessments are separate author-side AI editorial assessments, not independent approval or release eligibility.

### Automation and CI changes

The source-bound AI register validator and tests now include the B1 packet SHA/path and all ten B1 AI HOLD rows. A dedicated B1 audit/test suite checks frozen shortlist/task identity, publisher label scope, observation dates, no-approval boundaries, and WordNet/named-entity limitations. The AI-register workflow, AI release preflight and fail-closed staging workflow now invoke the B1 checks; the final legacy release job also depends on the B1 research-integrity job.

Historical issues found during integration were repaired:
- A first B1 audit run exposed a typo in the frozen review-task blob SHA and an insufficiently explicit Oxford fan headword/POS scope. Both were corrected in the packet and register binding.
- A B1 test assertion for the separate lack verb sense was corrected to match the packet's exact wording.
- The evidence-note guard rejected the first Markdown packet because it lacked a machine-readable ISO observation date; `Observed: 2026-12-02` was added.
- The AI release preflight rejected a stale AI-register blob SHA and stale 35-entry counts; the AI release evidence file was rebound to the current register and updated to 45 HOLD / 955 pending.

At report preparation, the corrected current-head workflows were still queued or pending, so no final conclusion is claimed for them:
- [AI review register integrity run 46813726483](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46813726483) — queued; includes the B1-specific audit and tests.
- [AI-reviewed release readiness run 46813726486](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46813726486) — pending; final release gate remains conditional and fail-closed.
- [Fail-closed QA run 46813726526](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46813726526) — pending.
- [Structural/browser regression run 46813726568](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46813726568) — queued; its desktop/mobile jobs are staging regression only, not physical iPhone testing.
- [Whole-manifest structural run 46813726532](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46813726532) — queued.

Earlier run [46813474872](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46813474872) passed the generic AI-register integrity job before the B1-specific audit job was integrated; it is not treated as final verification of this B1 tranche.

### Remaining blockers

1. 955 entries remain pending AI assessment; all 45 assessed entries remain HOLD and 0 are AI PASS.
2. Final George/Emma British-English audio, unique-file/use manifests, media integrity and ASR are not generated or verified.
3. Final release-candidate desktop/mobile regression has not passed against a completed AI-reviewed manifest.
4. GitHub Pages size, build-duration, bandwidth and build-rate measurements remain missing.
5. Before/after preservation hashes for the 54 lessons, separate IELTS 1,000-word bank, established George/Emma production audio and privacy-sensitive assets remain missing.
6. No production deployment evidence exists.

No production assets were changed, no merge or deployment was made, and `main` was not modified. The current browser automation is not physical iPhone Safari. The release remains staging-only and fail-closed.


---

## Latest AI-reviewed staging update — C1 cross-publisher tranche (2 December 2026)

**Observed:** 2026-12-02 05:36 UTC  
**Staging branch head at report preparation:** `a8649a0f0de373495b2f2c28eef42681311ab26a`  
**Main branch:** `dca0db7aa30118ecc18350db8dc406e6cac91554` (unchanged)  
**Release state:** `STAGING_HOLD_NOT_RELEASE_READY`.

### C1 research packet

Added a ten-row source packet for provisional C1 tasks `CEFR1000-C1-0826`–`CEFR1000-C1-0835`:

- `draft/CEFR-1000-EVIDENCE-2026-12-02-C1-CROSS-PUBLISHER-EXACT-SENSE-TRIAGE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-02-C1-CROSS-PUBLISHER-EXACT-SENSE-TRIAGE.md`
- `scripts/qa/audit_cefr1000_c1_cross_publisher_tranche.py`
- `tests/test_cefr1000_c1_cross_publisher_tranche.py`

The packet records 12 unique source URLs and 2 December observation dates. Cambridge evidence is from official dictionary search-result extracts; direct Cambridge page access was not confirmed. The Oxford 5000 static PDF was directly inspected, and the discipline noun was checked against Oxford's online wordlist. Oxford level markers are headword/POS evidence only, not exact-sense certification.

The ten rows are **asset, burden, charter, civilian, coalition, controversial, discipline, dominant, furthermore** and **invasion**. Findings:
- **burden** has Cambridge C1 selected-sense and Oxford C1 noun headword/POS alignment.
- **asset** has Cambridge C1 selected noun senses but Oxford B2 noun headword/POS evidence; its current definition says owns/has while the example uses reliable staff as a valuable asset.
- **civilian** has Cambridge C2 exact noun evidence and Oxford C1 noun/adjective headword/POS; its example uses civilian adjectivally although the shortlist POS is noun.
- **controversial, discipline, furthermore** and **invasion** have Cambridge B2 exact-sense labels; Oxford B2 headword/POS evidence aligns for controversial, discipline and invasion. Furthermore was not located in the inspected Oxford 5000 static PDF; absence is not treated as a CEFR signal.
- **charter** and **coalition** have Oxford C1 headword/POS markers but no Cambridge CEFR label captured for the selected sense.
- **dominant** has Oxford B2 headword/POS evidence and no Cambridge CEFR label captured.

Myanmar/example notes flag asset's gloss-definition mismatch, charter's possible confusion between charter and constitution, civilian's noun/adjective mismatch, discipline's blended noun senses, and furthermore's missing “more importantly” nuance. All ten remain HOLD; no canonical shortlist or independent-review task was changed.

### Current AI-review counts

| Level | Written | AI reviewed | AI HOLD | AI PASS | Pending AI review | Independently approved |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 10 | 10 | 0 | 190 | 0 |
| A2 | 200 | 15 | 15 | 0 | 185 | 0 |
| B1 | 200 | 10 | 10 | 0 | 190 | 0 |
| B2 | 200 | 10 | 10 | 0 | 190 | 0 |
| C1 | 200 | 10 | 10 | 0 | 190 | 0 |
| **Total** | **1,000** | **55** | **55** | **0** | **945** | **0** |

The AI register validator reports 55 source-packet-bound assessments, all HOLD, 945 pending, and no human or release approvals. The canonical shortlist remains 1,000 editorial holds and independently approved remains 0.

### Automation and CI integration

The source-bound AI validator now binds the C1 packet path/blob SHA, ten task IDs, dated Cambridge/Oxford observations, publisher label scopes, source snapshots, and AI HOLD assessments. Adversarial tests cover C1 packet tampering, publisher-label changes, Oxford scope inflation, human approval writes, and AI independence/release-eligibility claims. C1 checks were added to the AI review-register workflow, AI-reviewed release-readiness workflow, and legacy fail-closed QA workflow.

An intermediate run `46818287204` failed because the C1 packet had been updated before the AI register's frozen packet SHA was rebound. The register and AI release evidence were then rebound in commits `2cdb3a637e4cec8b631414af5617dd2e945ecd5b` and `a8649a0f0de373495b2f2c28eef42681311ab26a`. That intermediate failure is not treated as current verification.

At report preparation, corrected current-head runs were still queued/pending; no success is claimed:
- [AI review-register integrity run 46818313784](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46818313784) — queued; includes the C1 source and AI HOLD checks.
- [AI-reviewed release-readiness run 46818319229](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46818319229) — queued; five CEFR level-structure jobs plus AI source-binding checks.
- [Staging structural/browser regression run 46818313776](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46818313776) — queued; includes desktop Chromium/WebKit and mobile Chromium/WebKit jobs.
- [Fail-closed structural/release QA run 46818313633](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46818313633) — queued.
- [Additional current-head staging structural run 46818319283](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46818319283) — queued.

### Remaining blockers

1. 945 entries remain pending AI assessment; all 55 assessed entries remain HOLD and 0 are AI PASS.
2. George/Emma final British-English audio candidates, unique-file/use manifests, media-integrity checks and ASR reports are not generated or verified.
3. Final-manifest desktop/mobile regression has not yet passed on a completed AI-reviewed candidate commit; physical iPhone Safari is not claimed.
4. GitHub Pages source/site size, deployment duration, bandwidth and build-rate measurements remain missing.
5. Before/after preservation hashes remain missing for the 54 lessons, separate IELTS 1,000-word bank, established George/Emma production audio and privacy-sensitive assets.
6. No production deployment evidence exists.

No merge, production deployment, main-branch change or production asset modification was made. This remains staging-only and fail-closed.


## Corrected C1 integrity pass — latest snapshot (2 December 2026)

**Branch head before this report update:** `e4ecac634daa69690678ca5d3e7da9166e8d137c`  
**Main:** `dca0db7aa30118ecc18350db8dc406e6cac91554` (unchanged)  
**Current register blob:** `c2128cd26e2602d57ee67c8813234b327dce921e`  
**C1 packet blob:** `3d695d060cc9757320bf23e1ddf818e366f63195`.

A C1 tranche audit exposed two provenance mistakes in the new packet: the review-task SHA and starter-source SHA had been transcribed incorrectly, and the adversarial test expected unpadded task IDs while the canonical IDs are zero-padded (0826–0835). The packet's frozen task/source SHAs and all ten row source SHAs were corrected; the C1 audit now checks the actual frozen starter SHA; the task-ID test now expects the exact canonical IDs. The AI register's C1 packet binding and the AI release evidence's register SHA were then refreshed.

The first C1 test run (run `46818699612`) failed on those two test/audit issues; that failure is retained as history and is not counted as a passing run. A separate integration run (run `46818313784`) also exposed a stale B1 audit invariant hard-coded to 45 AI holds/955 pending. That invariant was corrected to 55 holds/945 pending in `scripts/qa/audit_cefr1000_b1_next_tranche.py`. In the subsequent run `46818699612`, the B1 next-tranche tests and audit both passed, but the C1 tranche tests failed as described above.

**Corrected current-head checks were still queued/pending at report preparation; no final success is claimed:**
- [AI review-register integrity run 46818903667](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46818903667) — queued on the corrected C1 packet/register.
- [AI-reviewed release-readiness run 46818908206](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46818908206) — pending; AI source-binding plus A1–C1 structural jobs queued.
- [Browser/structural regression run 46818908300](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46818908300) — queued; browser suites not yet concluded.
- [Five-level structural QA run 46818908303](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46818908303) — queued.
- [Fail-closed QA run 46818903639](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46818903639) — pending.

Current editorial counts remain unchanged: A1 10 AI HOLD/190 pending; A2 15/185; B1 10/190; B2 10/190; C1 10/190. Total 55 AI HOLD, 945 pending, 0 AI PASS, 0 independently approved. No shortlist/task approval flags, main branch, production assets, merge or deployment were changed.


## Verified AI-register integrity and latest release-preflight queue — 2 December 2026

**Staging branch head before this report update:** `8c5c9e2fa01721c3ed25fc3687d2c310fdee9d92`  
**Main branch:** `dca0db7aa30118ecc18350db8dc406e6cac91554` (unchanged).

<badge>PASS — AI register integrity</badge> [Run 46818903667](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46818903667) completed successfully on commit `e9af05c29af2eb90e71f610ec7900f1f844b4e89`. The job validated 55 source-packet-bound AI assessments (55 HOLD, 0 PASS), 945 pending and no human/release approval writes. All steps passed:
- AI register adversarial tests: 26/26
- B2 third-tranche source tests: 28/28
- A1 common-verb source tests: 32/32
- A2 cross-publisher source tests: 47/47
- B1 next-tranche source tests: 24/24
- C1 cross-publisher tranche tests: 10/10
- C1 source/AI-HOLD audit: PASS
- B1 source/AI-HOLD audit: PASS
- A2 source/provenance audit: PASS

The run's result was recorded in `draft/CEFR-1000-AI-RELEASE-GATE-EVIDENCE.json` with job ID `143247376229`. This validates the AI register and its source/approval boundaries only; it does not make any entry AI PASS or release-ready.

### Current editorial counts (unchanged)

| Level | Written | AI reviewed | AI HOLD | AI PASS | Pending AI review | Independently approved |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 10 | 10 | 0 | 190 | 0 |
| A2 | 200 | 15 | 15 | 0 | 185 | 0 |
| B1 | 200 | 10 | 10 | 0 | 190 | 0 |
| B2 | 200 | 10 | 10 | 0 | 190 | 0 |
| C1 | 200 | 10 | 10 | 0 | 190 | 0 |
| **Total** | **1,000** | **55** | **55** | **0** | **945** | **0** |

### Remaining current-head CI

The AI-reviewed release-preflight and structural/browser jobs have not concluded at report preparation:
- [AI-reviewed release readiness run 46819182625](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46819182625) — pending; AI source binding and A1–C1 structural matrix.
- [Staging structural/browser run 46819182427](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46819182427) — queued.
- [Five-level structural run 46819182446](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46819182446) — queued.
- [Fail-closed QA run 46819062736](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46819062736) — pending.

No audio candidate generation/ASR, final-manifest browser pass, hosting measurement, preservation receipt or production deployment has been verified. The 54 lessons, separate IELTS bank, existing production audio and privacy assets remain untouched. No merge or main-branch change was made. Status remains **STAGING ONLY — NOT RELEASE READY**.


## C1 next-tranche research packet — 2 December 2026

A new author-side packet covers CEFR1000-C1-0801–0810: tribute, trigger, racism, signature, abortion, consistently, conversion, copyright, diverse and exclusively. It records Cambridge exact-sense labels where captured, Oxford wordlist headword/POS labels, dictionary definition URLs, retrieval references, Myanmar gloss observations and example grammar notes. Four publisher-level conflicts were found; trigger and copyright have no Cambridge CEFR label in the returned extract; racism and diverse are B2/B2. The C1/C1 cases abortion and exclusively remain held pending historical WordNet/source-lineage and exhaustive named-entity/homonym checks.

The packet is now integrated into the separate AI Review Register as ten AI_REVIEWED_HOLD rows. The canonical shortlist and human-review tasks remain unchanged; no independent approval is claimed. The canonical shortlist and review tasks remain unchanged. Cambridge pages were not confirmed open; Oxford labels are headword/POS only. No CI success is claimed for this new packet until its audit is wired into the workflow and run.


## CI evidence and provenance-note repair — 2 December 2026

On commit `ff3d2f4620467e1907969afea0f3f9e07629c7fa`, the new evidence note was picked up by the existing evidence-note validator. The first run correctly rejected the Markdown note because it lacked an ISO observation date, retained source URL and 40-character provenance SHA. Those fields have now been added to the C1 packet Markdown; the next staging run must confirm the repair.

- [Independent evidence gate run 46827105618](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46827105618) — **success**; it correctly asserted that authenticated release evidence is missing and verified controlled release denial. Artifact: [15576289973](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46827105618/artifacts/15576289973).
- [Go-live evidence QC run 46827105665](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46827105665) — **failure**, specifically because the new Markdown note lacked the three provenance fields listed above; no deployment occurred.
- [Staging structural checks run 46827105605](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46827105605) — **failure** in the provisional evidence-note provenance job for the same reason; all five level-structure jobs and the release-preflight default-deny check succeeded.
- [Fail-closed QA run 46827105623](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46827105623) — at report time, 4/24 jobs had completed successfully, including A2, B1 and existing C1 research-integrity checks; remaining jobs were still running.
- [Browser/staging regression run 46827105690](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46827105690) — 16 jobs were still in progress at report time; no final pass is claimed.
- [Five-level structural run 46827105731](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46827105731) — queued at report time.

The new C1 packet is still research-only and not integrated into the AI Review Register; AI register totals remain 55 assessed, 55 HOLD, 945 pending, 0 PASS and 0 independently approved. No main-branch or production assets were modified.


## C1 tranche integrated into AI Review Register — 2 December 2026

The ten C1 research records CEFR1000-C1-0801–0810 are now source-bound AI assessments. All ten remain HOLD; no entry was made release-eligible. The AI register validator now loads the C1 next-tranche packet, binds its blob SHA and task IDs, and checks the frozen source observations. The AI release-readiness workflow now triggers on this packet.

| Level | Written | AI reviewed | HOLD | PASS | Pending | Independently approved |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 10 | 10 | 0 | 190 | 0 |
| A2 | 200 | 15 | 15 | 0 | 185 | 0 |
| B1 | 200 | 10 | 10 | 0 | 190 | 0 |
| B2 | 200 | 10 | 10 | 0 | 190 | 0 |
| C1 | 200 | 20 | 20 | 0 | 180 | 0 |
| **Total** | **1,000** | **65** | **65** | **0** | **935** | **0** |

Release eligibility remains zero. The canonical editorial holds and independent-review tasks were not changed.


## AI-register integration test repair — 2 December 2026

The first integrated AI-register run on commit `71b79e9c17bada85726b6d3917f21644ab2960b7` exposed two stale test assumptions: the test suite still expected 55 reviewed rows, and its fixture did not load the newly registered C1 next-tranche packet. The source-bound validator itself loaded the packet, but the test fixture reported ten unbound observations. No approval flags were written. The tests are being updated to expect 65 AI-reviewed HOLD rows, 20 C1 rows, and to include the C1 next-tranche packet in the validator fixture. The next run must confirm these repairs.

- [AI register integrity run 46827748338](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46827748338) — failed in the adversarial test suite due to the stale 55-row expectation and missing C1-next fixture binding.
- [AI-reviewed release readiness run 46827748490](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46827748490) — same test failure; final release verification was not run.
- [Staging structural QA run 46827748333](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46827748333) — source-bound AI-register job also encountered the same stale tests; browser jobs were still running at report time.

Current register: 65 AI reviewed, 65 HOLD, 935 pending, 0 PASS, 0 independently approved; release-eligible remains zero.


## Cross-packet AI-count assertion repair — 2 December 2026

The next AI-review run exposed one additional stale summary assertion in the existing B1 next-tranche audit: it still expected the previous register total of 55 HOLD / 945 pending. The C1 integration correctly increased the shared register to 65 HOLD / 935 pending, so the B1 audit was updated to assert the current global total while keeping its B1-specific 10/190 counts unchanged.

- [AI register integrity run 46827931546](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46827931546) — failed in the B1 next-tranche source-integrity test because of that stale global-count assertion; the C1-integrated AI register source-binding job in [run 46827931532](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46827931532) completed its source-bound register job successfully.
- [AI-reviewed release readiness run 46827931534](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46827931534) — still running at report time; no final pass is claimed.

The corrected B1 audit is queued for verification in the next workflow run. Current counts remain 65 AI reviewed, all 65 HOLD, 935 pending, 0 PASS, 0 independently approved and 0 release-eligible.


## C1 cross-packet count assertion repair — 2 December 2026

The first post-integration AI-register run also found an outdated count in the existing C1 cross-publisher audit: it expected only the earlier ten C1 records. The shared register now correctly contains 20 C1 AI assessments (20 HOLD, 180 pending, 0 PASS), so the C1 audit's aggregate count assertion has been updated. The original ten-row C1 packet test remains scoped to its own ten task IDs.

- [AI register integrity run 46828050890](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46828050890) — failed because the existing C1 audit still expected 10 reviewed C1 rows after the new ten-row tranche was integrated.
- [AI-reviewed release readiness run 46828050857](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46828050857) — in progress at report time; source-bound AI-register job had not completed.

The corrected C1 audit is queued for the next CI run. Overall register remains 65 AI reviewed, all HOLD, 935 pending, 0 PASS, 0 independently approved, 0 release-eligible.


## AI release evidence-count schema repair — 2 December 2026

The integrated AI-reviewed release preflight successfully validated the 65-row AI register and all five level-specific structural jobs, but its fail-closed staging assertion found that the gate-evidence count object omitted the required `total: 1000` field. The evidence object has been corrected to exactly mirror the register validator's expected shape: total 1,000; AI reviewed 65; pending 935; HOLD 65; PASS 0. The release gate remains STAGING_HOLD_NOT_RELEASE_READY; no deployment or release approval is asserted.

- [AI-reviewed release readiness run 46828168721](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46828168721) — AI source-binding/no-approval job succeeded and all five A1–C1 structural jobs succeeded; the staging fail-closed assertion failed only because the evidence count object lacked total 1,000. Final release verification was skipped as designed.
- [AI review register integrity run 46828168690](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46828168690) — success, including the 65-row source-bound register validator, adversarial AI-review tests, and B1/C1 tranche integrity checks.
- [Five-level structural run 46828168611](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46828168611) — success; all 15 jobs passed.

The count-schema repair is queued for a fresh run. Audio/ASR, final-manifest automated browser QA, hosting measurements, preservation hashes and production deployment remain outstanding.


## Current C1 fourth-tranche research and AI register update — 2 December 2026

A new ten-record C1 exact-sense packet was added for **terrorism, treasury, upgrade, warrant, actively, legendary, regulatory, subsequently, integration, integrity** (task IDs C1-0821–0825 and C1-0836–0840):

- `draft/CEFR-1000-EVIDENCE-2026-12-02-C1-FOURTH-TRANCHE-EXACT-SENSE-TRIAGE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-02-C1-FOURTH-TRANCHE-EXACT-SENSE-TRIAGE.md`
- `scripts/qa/audit_cefr1000_c1_fourth_tranche.py`
- `tests/test_cefr1000_c1_fourth_tranche.py`

The latest Cambridge search-result extracts and Oxford dictionary/wordlist observations are dated 2026-12-02, supplemented by retained 2026-11-02 and 2026-12-01 source observations for upgrade, warrant, treasury and legendary. The Oxford 5000 PDF was directly opened and its headword/POS lines were inspected: terrorism 1851 (B2), upgrade 1951 (C1), warrant 2003 (C1), legendary 1072 (C1), regulatory 1530 (C1), subsequently 1773 (B2), integration 1003 (C1), and integrity 1004 (C1). Cambridge and the current OALD dictionary-page opens were not confirmed. The earlier Oxford warrant page inspection is retained with its 2026-11-02 date and line range. Oxford wordlist levels are headword/POS corroboration only. Oxford topic tags (Money c2, Law and justice c1, Time b2, People in society c1) are topic labels, not CEFR levels.

Important level conflicts and sense risks:
- **terrorism:** Cambridge exact noun B2 and Oxford 5000 B2; C1 is challenged.
- **upgrade:** Cambridge verb B2 versus Oxford 5000 headword/POS C1; publisher conflict. The current definition is too narrow because improvement need not require literal replacement.
- **actively:** Cambridge B2 sense versus Oxford 3000 A2 headword marker; the current example selects a broad participation sense that needs disambiguation.
- **subsequently:** Cambridge C1 exact adverb versus Oxford 5000 B2 headword/POS; direct conflict.
- **integrity:** Cambridge C2 honesty sense versus Oxford 5000 C1 headword/POS; C1 is challenged.
- **treasury:** no exact-sense CEFR label was captured; Oxford Money c2 is only a topic tag and no Oxford 5000 marker was captured in the static-list scan.
- **warrant:** Oxford 5000 C1 headword/POS marker exists, but no exact-sense CEFR label was captured; Law and justice c1 is a topic tag.
- **legendary:** Cambridge C1 and Oxford 5000 C1 headword/POS align, but the Myanmar gloss risks suggesting only mythical/ancient stories.
- **regulatory:** Oxford 5000 C1 headword/POS marker exists, but Cambridge/OALD exact entries captured no exact-sense CEFR label.
- **integration:** Cambridge C1 exact combining sense and Oxford 5000 C1 align; Oxford People in society c1 belongs to the separate social-integration sense.

The AI register now has **85/1,000** source-packet-bound assessments: A1 10, A2 15, B1 10, B2 10, C1 40. All **85 are AI_REVIEWED_HOLD**, 915 are pending, AI PASS 0, release-eligible 0. Per-level written counts remain exactly 200 each. Independent checks and approvals remain 0/1,000. The canonical shortlist and independent-review task file were not changed; every human review dimension, identity, signature and approval remains pending/empty/false.

The C1 fourth-tranche audit/tests and the complete AI-register validator/tests were added to the staging release-readiness workflow's shared source-integrity job. CI results for the new integration must be verified from the resulting run's actual job conclusions and logs before claiming these tests passed.

**Current blockers remain:** 915 AI assessments pending; all 85 completed assessments held; no final George/Emma audio generation or ASR verification; no real listening signoff; no final-manifest browser/mobile regression; no physical iPhone Safari evidence; no Pages hosting measurements; no formal protected-asset hash receipt; and no production deployment. Staging only.


### Historical source reconciliation and CI integration status

Seven earlier source observations are retained in the fourth-tranche JSON with their original dates and prior packet blob SHAs:
- **upgrade:** Cambridge B2 verb evidence from 2026-11-02, including the verb/noun stress distinction.
- **warrant:** Oxford's legal noun sense was directly opened on 2026-11-02 (lines 88–119); Law and justice c1 remains a topic tag, not a CEFR badge.
- **treasury:** 2026-12-01 Cambridge/Oxford extracts record the capitalized institutional form “the Treasury” and Oxford Money C2 topic metadata; neither provides an exact-sense CEFR label.
- **legendary:** 2026-12-01 Cambridge C1 and Oxford's separate famous/ancient-story sense observations are preserved.

The fourth-tranche checks are now wired into:
- `.github/workflows/cefr-1000-ai-review-register.yml`
- `.github/workflows/cefr-1000-ai-release-readiness.yml`
- `.github/workflows/cefr-1000-release-readiness.yml`
- `.github/workflows/cefr-1000-five-level-structural-qa.yml`

The five-level matrix remains A1/A2/B1/B2/C1 with fail-fast disabled. The AI register validator and its adversarial tests now bind the fourth packet SHA and 85 reviewed rows; a dedicated C1 fourth-tranche job checks historical source dates, the Treasury capitalization risk, the warrant direct-page line range, frozen shortlist/task identity and no-approval boundaries.

For the latest code commit `a3883f7bb78bc7c8f4e0892b3ce245a93cf2136f`, the repository's combined commit-status read returned no status/check records, and no workflow-run record or job logs were available for that commit. The new 85-row validator/tests and C1 fourth-tranche audit are therefore **NOT_VERIFIED in CI**; they are not reported as passed. The workflows are configured to run on staging-branch pushes and manual dispatch, but the latest run's job conclusions remain unconfirmed. The previously cited 75-row runs remain historical only.

The latest source/integration commit is on the staging branch; the main branch remains at `dca0db7aa30118ecc18350db8dc406e6cac91554`. No merge, production write, public deployment or protected-asset modification was made.

## Additional substantive A2 level/sense research added this run — 2 December 2026

A fourteen-record author-side packet was added for **life, through, part, better, must, show, group, system, case, enough, later, service, season and however**:

- `draft/CEFR-1000-EVIDENCE-2026-12-02-A2-FOUNDATIONAL-LEVEL-AND-SENSE-CONFLICTS.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-02-A2-FOUNDATIONAL-LEVEL-AND-SENSE-CONFLICTS.md`
- `scripts/qa/audit_cefr1000_a2_foundational_level_sense_conflicts.py`
- `tests/test_cefr1000_a2_foundational_level_sense_conflicts.py`

Cambridge official search-result extracts observed 2026-12-02 and a directly opened Oxford 3000 by CEFR level PDF were compared. Cambridge direct dictionary/grammar page access was not confirmed; those observations remain search-indexed extracts. Oxford PDF line/page evidence is stored per record and is headword/POS placement only, not exact-sense CEFR certification.

Key results:
- Cambridge A2 exact-sense evidence: **must, enough, however, later**. Oxford lists these headword/POS entries under A1, so retain the publisher difference rather than automatically changing the shortlist.
- Cambridge B1 selected-sense challenges: **case, season, service, system**. Their Oxford headword/POS placements are A2. The selected examples/definitions need sense-specific review; notably, the service definition and shuttle-service example currently select different senses.
- Cambridge A1 selected-sense challenges: **part, better, show, group**. The A2 entries currently select A1 senses. For show, Cambridge A2 is a noun sense and B1 is a different verb sense.
- **life** remains ambiguous across Cambridge A1 lifetime, B1 way-of-living and B2 existence senses; its current definition/example do not uniquely identify one.
- **through** is Oxford A1; the Cambridge spatial grammar extract gives no CEFR label for that selected sense. Cambridge B1 labels for other through senses are not transferred.

The packet contains 14 A2 task-linked snapshots, Cambridge exact-sense/other-sense distinctions, Oxford PDF line evidence, Myanmar gloss observations and example grammar notes. Historical WordNet lineage remains unmapped and named-entity/homograph screening remains non-exhaustive. The canonical shortlist and independent-review task file were not modified; all 14 review tasks remain pending, editorial holds remain, and independent approvals remain 0. The separate source-lead task counts in the table above therefore remain unchanged.

The new audit/tests were wired into both the AI review-register workflow and the five-level fail-closed release-readiness workflow. The new A2 research-integrity job is a prerequisite of the final release-readiness job; it cannot approve or promote any word.


### Latest A2 tranche integration and CI verification boundary

The A2 foundational level/sense packet and its audit/test corrections are integrated on the staging branch. The latest source/audit code commit is `49e66bdbac40fe83bd121356763fd5a6bfc101d3`. The packet now records four Cambridge A2 selected-sense leads, four Cambridge B1 selected-sense challenges, four Cambridge A1 selected-sense challenges, one unresolved multi-sense life entry, and one spatial through sense without a Cambridge CEFR label; Oxford has ten A1 and four A2 headword/POS placements. The packet audit explicitly distinguishes selected senses from alternate senses and non-matching POS/constructions.

For `49e66bdbac40fe83bd121356763fd5a6bfc101d3`, the repository combined commit-status read returned no status records, and the available workflow-run reader returned no runs because it exposes only pull-request-triggered runs. No push-run ID, job conclusions or logs could be verified through the available GitHub connection. Therefore the new A2 audit/tests and the integrated workflow jobs are **NOT_VERIFIED in CI**; they are not reported as passed. The workflow files were fetched after the edits and contain the new A2 paths, test/audit steps, and a release-readiness dependency, but no runner result is claimed.

The canonical shortlist and review-task blobs remain unchanged (`475e68ae17ab97bd937e73e5ce4794e0dcd76551` and `2a4a098a23910ebdf56d1507fe69e5d822848477`). The 1,000 editorial holds and zero independent approvals remain unchanged. No merge, main-branch write, production deployment, audio generation, physical iPhone QA or protected production asset modification was performed.


Subsequent metadata-only corrections: commit `134d2f8ee14cf4bdada1521351fd1f49f35ce555` corrected the Oxford explanatory-source URL in the JSON packet, and `b5a110c9117ba8a07a6ff699fcff8dfa07e36490` corrected the matching Markdown link. These edits did not change any headword, CEFR observation, shortlist snapshot, review task, editorial hold or approval state. Combined commit-status reads for `49e66bdbac40fe83bd121356763fd5a6bfc101d3`, `134d2f8ee14cf4bdada1521351fd1f49f35ce555` and `b5a110c9117ba8a07a6ff699fcff8dfa07e36490` all returned no status records; the available workflow-run reader still exposes only pull-request-triggered runs. Consequently, push-triggered Actions job conclusions and logs remain unavailable and **CI_NOT_VERIFIED** for this tranche.


The Oxford explanatory-source wording was subsequently tightened in packet commit `ffb9fcb49ae93350a129ebe5b036b9280723c67b` and matching Markdown commit `4bba415a89e9ba26c4c9d71dc9eca815458dc60d`: it now describes the Oxford 3000/5000 as CEFR-aligned learner word lists and explicitly limits the PDF evidence to headword/POS placements. No Cambridge label, Oxford level, exact-sense finding, shortlist entry, task or review/approval state changed. Combined status reads for both follow-up commits also returned no status records. The latest source/documentation commit before this report refresh is `4bba415a89e9ba26c4c9d71dc9eca815458dc60d`; CI remains **NOT_VERIFIED** for the new A2 tranche.



## Additional substantive B1 early-tranche research — 2 December 2026

Ten entries were triaged: **independent, wonder, clearly, imagine, cancer, protect, secret, address, learning and anyway**. Cambridge evidence supports five selected B1 senses (**wonder, imagine, cancer, protect, secret**) and challenges five current B1 selections (**independent** selects B2 control/rule rather than B1 self-reliance; **clearly** selects A2 understandable rather than B1 certainty; **address** selects A1 location-details noun; **learning** selects B2 process noun; **anyway** selects A2 despite rather than B1 reason-giving). Oxford dictionary extracts corroborate meaning but provide no selected-sense CEFR labels. Oxford topic tags are not CEFR grades.

Files: `draft/CEFR-1000-EVIDENCE-2026-12-02-B1-EARLY-TRANCHE-EXACT-SENSE-TRIAGE.json`, `draft/CEFR-1000-EVIDENCE-2026-12-02-B1-EARLY-TRANCHE-EXACT-SENSE-TRIAGE.md`, `scripts/qa/audit_cefr1000_b1_early_tranche.py`, `tests/test_cefr1000_b1_early_tranche.py`. Source URLs and observation dates are retained in the new research packet and separate AI register; the canonical review-task file remains byte-for-byte unchanged. All human review fields remain PENDING, reviewer identities null, approvals false and editorial holds unchanged. The separate AI register now contains **95 assessments** (A1 10, A2 15, B1 20, B2 10, C1 40); all 95 HOLD, 905 pending, 0 PASS and 0 release-eligible. This is AI-assisted author-side assessment, not independent approval.

**CI for this tranche is pending verification after the staging commit.** Do not treat its audit/tests as passed until actual GitHub Actions job conclusions and logs are inspected.


## CI repair note — 2 December 2026

The first push attempt exposed three integration issues. AI review-register run [46875054941](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46875054941) failed one synthetic adversarial test because its simulated one-row PASS case still set the old 85-row HOLD total; the expected synthetic HOLD total is now 94. Source-scope guard run [46875054956](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46875054956) rejected the new Markdown packet because it lacked explicit source URLs and a 40-character provenance SHA; those are now added. A C1 audit in five-level structural run [46875054950](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46875054950) detected that editing the canonical review-task file invalidated earlier frozen task hashes; the canonical task file has been restored to its original blob SHA `2a4a098a23910ebdf56d1507fe69e5d822848477`, and the new packet/AI register now bind to that unchanged file. Re-run conclusions remain pending; do not treat these repairs as passed until new job logs confirm them.


## Follow-up aggregate-count integration fix — 2 December 2026

The corrected AI-register workflow run [46875449960](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46875449960) reached the existing B1 next-tranche audit and exposed stale aggregate assertions there: it still expected 85 reviewed/915 pending and only 10 B1 assessments. The C1 third- and fourth-tranche audits also pinned the previous 85/915 global summary. These three author-side audits now expect the actual 95 HOLD / 905 pending total and B1 20 HOLD / 180 pending; their per-packet source checks remain unchanged. This is a consistency repair only; it does not pass or approve any vocabulary. New CI runs must verify the changes.


## Additional CI integration repair — 2 December 2026

The first full fail-closed run [46875450182](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46875450182) completed the five level-structural checks and whole-manifest structural check successfully, but exposed stale packet-bound test assumptions and an import-path issue. The B1 early-tranche test now adds `scripts/qa` to Python's import path. The B1 foundational packet's frozen AI-register SHA is updated to the current 95-row register blob `1a1ffba6446621822b5d45621da1968efe6c2aff`. The C1 third-tranche adversarial test now expects the current 95 reviewed / 905 pending / 95 HOLD summary. The B1 next-tranche and C1 third/fourth audit scripts were aligned in the preceding commit. The production release gate still correctly fails closed because all independent review fields remain pending and no final audio/device/hosting/deployment evidence exists.


## B1 foundational overlap reconciliation — 2 December 2026

The B1 foundational packet overlaps five words now included in the new early-tranche AI assessment: **independent, wonder, clearly, imagine and cancer**. Its audit previously expected every corresponding AI row to remain pending, which became stale when those five entries were correctly added as AI_REVIEWED_HOLD. The audit and adversarial tests now distinguish those five packet-bound HOLD rows from the other five foundational words that remain PENDING_AI_REVIEW. All canonical human review fields, editorial holds and approval flags remain unchanged; AI HOLD is not independent signoff.


## AI release-evidence count reconciliation — 2 December 2026

The AI release-readiness workflow exposed a stale evidence-manifest count (75/925) after the separate AI register advanced to 95/905. The AI release-gate evidence file now binds to the current register blob SHA `1a1ffba6446621822b5d45621da1968efe6c2aff`, records 95 HOLD / 905 pending, and lists the nine source packets represented in the 95 AI assessments. Per-level counts are A1 10/190, A2 15/185, B1 20/180, B2 10/190 and C1 40/160 (reviewed/pending); all 95 remain HOLD and zero PASS. The canonical review-task file remains byte-for-byte unchanged; author-side URLs remain in the research packet and AI register. The early-tranche audit no longer incorrectly requires packet URLs to be copied into the frozen administrative task file.

Earlier failures: AI release readiness [46876039659](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46876039659) reported stale release-evidence counts; fail-closed QA [46876039357](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46876039357) reported the task-source mismatch. Re-run results are pending; no release gate has been waived.


## Additional substantive A1 household and room noun research (2 December 2026)

A dated ten-record A1 exact-sense packet was added for table, chair, door, window, bed, room, kitchen, bathroom, clock and desk.

- draft/CEFR-1000-EVIDENCE-2026-12-02-A1-HOME-AND-ROOM-NOUNS-EXACT-SENSE-TRIAGE.json
- draft/CEFR-1000-EVIDENCE-2026-12-02-A1-HOME-AND-ROOM-NOUNS-EXACT-SENSE-TRIAGE.md

Official Cambridge Learner's Dictionary search-result extracts show A1 for the selected physical noun senses. All ten direct Cambridge page opens returned HTTP 403 on 2 December; the packet records the extracts and URLs but does not claim direct Cambridge page inspection. The Oxford 3000 by CEFR level PDF was opened directly and lists all ten as A1 nouns; its evidence is restricted to headword/POS corroboration, not exact-sense certification. Oxford PDF line/page pointers are table 767/p.3, chair 137/p.1, door 219/p.1, window 893/p.3, bed 70/p.1, room 667/p.3, kitchen 426/p.2, bathroom 64/p.1, clock 153/p.1 and desk 202/p.1.

Important bilingual and sense observations:
- chair: ထိုင်ခုံ is broad; ကုလားထိုင် may more specifically denote a chair with a back.
- kitchen: မီးဖိုခန်း is understandable; မီးဖိုချောင် may be more idiomatic everyday Myanmar.
- bathroom: the current gloss may merge British bathroom (bath/shower room, often with a toilet) and US bathroom (which can mean a toilet room). This remains HOLD.
- table, room and window: the A1 furniture/building senses must remain separate from B1 information-table, available-space and computer-window senses.
- chair, door, bed, clock and desk: meeting-role/verb, doorway, flower/seabed, vehicle/verb and service/specialist senses are separately noted.
- All ten current examples are grammatical simple statements or a polite imperative. Their independent originality, learner suitability and Myanmar fluency remain unverified.

Ten corresponding review tasks now carry Cambridge and Oxford source URLs with observation date 2026-12-02. All review dimensions remain PENDING, reviewer identities/signatures remain null, task approvals remain false and shortlist editorial holds remain true. Ten AI-only assessments were added as AI_REVIEWED_HOLD; none is independent approval or release eligibility.

New safeguards:
- scripts/qa/audit_cefr1000_a1_home_room_nouns.py
- tests/test_cefr1000_a1_home_room_nouns.py
- The central AI register validator now binds the ten A1 rows to the packet SHA and updated review-task SHA.
- The AI-register workflow and parallel release-readiness workflow now run the new audit/tests. The A1 job is included in the release-readiness dependency set.

The new workflow jobs have not yet been executed on the resulting commit at the time this report revision was prepared. Their actual conclusions and logs must be checked before claiming CI success. Historical successful runs listed above predate this tranche.

The review-task source-lead totals now calculate to 137 tasks, 274 URL references and 193 unique URLs: A1 42/72, A2 15/32, B1 15/17, B2 23/54 and C1 42/99. These are author-side leads only.

## Latest verified staging snapshot — 2026-12-02

### Canonical inventory and review counts

Staging branch: cefr-5000-bilingual-qa-staging. CI-tested source snapshot before this report append: 7a61d12dda513a5fcd75d1ca297c99116aeb4d5f.

Canonical shortlist: 1,000 entries, 200 at each level, all 1,000 still on editorial hold, 0 release-approved. Canonical independent-review task file: 1,000 tasks, all 1,000 still PENDING_INDEPENDENT_REVIEW. The canonical shortlist and task files were not modified in this run; their Git blob SHAs remain 475e68ae17ab97bd937e73e5ce4794e0dcd76551 and 2a4a098a23910ebdf56d1507fe69e5d822848477.

| Level | Written | AI assessed | AI HOLD | AI pending | Independently checked | Independently approved |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 20 | 20 | 180 | 0 | 0 |
| A2 | 200 | 15 | 15 | 185 | 0 | 0 |
| B1 | 200 | 20 | 20 | 180 | 0 | 0 |
| B2 | 200 | 10 | 10 | 190 | 0 | 0 |
| C1 | 200 | 40 | 40 | 160 | 0 | 0 |
| **Total** | **1,000** | **105** | **105** | **895** | **0** | **0** |

AI assessment is author-side triage only. The 105 AI-assessed entries remain HOLD; 895 have no AI assessment in the register. AI PASS = 0, release eligible = 0. Independent English, Myanmar, original-example, exact-sense CEFR, pronunciation, WordNet, named-entity and cross-level human signoffs remain 0 at every level.

### New A2 source research tranche

Added ten author-side A2 noun/pronoun research records for world, team, someone, company, business, case, season, service, system and power. The packet includes Cambridge exact-sense CEFR extracts, Oxford dictionary/wordlist sense context where available, observation dates, source URLs, search-result provenance, English definition/example analysis, Myanmar gloss notes, cross-level conflicts and explicit limits. Direct dictionary-page access was not confirmed; all captured source observations are identified as official search-result extracts.

Key issues recorded: world's current example selects Cambridge A1 earth/world rather than A2 life/experience; team merges A2 sports and B1 work-group senses and its example selects B1; business definition selects A1 trade while the countable example selects A2 organisation; case and season examples select B1 senses; service selects B1 senses; system's definition/example split between B1 equipment and B2 method; power's example selects an official-right sense without a captured CEFR label. Someone and company have source-aligned selected senses, but remain on hold. Oxford's world A1 and case A2 wordlist markers are headword/POS evidence only; Oxford's Time A2 tag for season is not a CEFR label.

Files:
- draft/CEFR-1000-EVIDENCE-2026-12-02-A2-FOUNDATIONAL-NOUN-POLYSEMY-TRIAGE.json (Git blob SHA f0f65ae633c91e5af3d48b8c00535cf3efbfe334)
- draft/CEFR-1000-EVIDENCE-2026-12-02-A2-FOUNDATIONAL-NOUN-POLYSEMY-TRIAGE.md
- scripts/qa/audit_cefr1000_a2_foundational_noun_polysemy.py
- tests/test_cefr1000_a2_foundational_noun_polysemy.py

The ten canonical review tasks remain pending and the shortlist wording/level flags were not changed. No historical WordNet mapping or exhaustive named-entity screening is claimed.

### Verified GitHub Actions evidence

- [Run 46889678277 — CEFR-1000 staging structural QA](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46889678277): SUCCESS on 7a61d12dda513a5fcd75d1ca297c99116aeb4d5f. All five level structural jobs passed; each reported 200 provisional entries, 200 pending review tasks, 0 independently verified and RELEASE BLOCKED. Each A1/A2/B1/B2/C1 adversarial suite ran 1,324 tests and passed. Desktop Chromium, desktop WebKit, mobile Chromium and mobile WebKit each passed 5/5 Playwright checks (20/20 total).
- [Run 46889455877 — CEFR-1000 fail-closed QA](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46889455877): overall FAILURE is the intended final-gate denial, not a source/structural regression. All 30 source-integrity and structural jobs succeeded, including the new A2 noun/polysemy job (23 tests plus frozen-input audit) and shared source register (42 tests; 105 AI HOLD, 895 pending, 0 PASS). The Human evidence and production release gates job failed because independent review, audio/listening, final browser/device evidence, hosting measurements, production deployment and preservation receipts are absent.
- [Run 46888886294 — CEFR 1000 go-live evidence QC](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46888886294): SUCCESS as a report-only documentary audit, explicitly NO deployment. It rejected synthetic source/reviewer/audio/device forgeries, reported 200 written per level and 0 independent English/Myanmar/example/CEFR checks, 0 two-voice listening signoffs and actual production confirmation false. It also passed the staging diff check that protected production asset paths were untouched.
- [Run 46888886217 — independent evidence gate](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46888886217): SUCCESS means the controlled release denial was verified; all five levels remain 0 independently approved.
- [Run 46888886548 — five-level structural QA](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46888886548): SUCCESS; the level jobs confirmed 200 written and 0 independently verified for A1 through C1.

Earlier failed runs 46888553241, 46888553256, 46888553180 and 46888553257 are historical regressions from stale 95/905 counters, the A1 room assertion and missing source-note provenance. The counter/URL/provenance assertions were repaired; the current 46889678277 structural run and 46889455877 source-integrity jobs pass. The final release gate remains red by design.

### Remaining hard blockers

- Independent human English, fluent Myanmar, example, exact-sense CEFR, pronunciation, WordNet lineage, named-entity and cross-level signoffs: 0/1,000.
- George and Emma British audio asset manifests and SHA receipts are absent; 2,000 word/example clips per voice are not confirmed generated, and real listening signoff is absent for all clips.
- Desktop/mobile Playwright staging regression passed, but it is not evidence for the final independently approved manifest. Physical iPhone Safari review evidence remains absent.
- GitHub Pages policy thresholds are checked (1 GB site size, 100 GB/month bandwidth, 600-second deployment, 10 native builds/hour), but actual dated measurements are missing: source repository bytes, published site bytes, deployment duration, forecast bandwidth, build count and custom Actions workflow evidence.
- Confirmed production deployment is false. Final preservation receipts/hashes for 54 lessons, the separate IELTS 1,000-word bank, established George/Emma production audio and privacy-sensitive assets remain incomplete. The staging diff guard reports protected production paths untouched, but this is not a full preservation-hash receipt.

### Safety

Main remains dca0db7aa30118ecc18350db8dc406e6cac91554. No merge, main modification, production deployment or public publication occurred. The new research packet does not alter the approved 1,000-entry scope, the canonical shortlist, the independent-review tasks, the 54 lessons, the IELTS bank or established production audio. Status remains STAGING ONLY — NOT RELEASE READY.
  
## Additional substantive A1 article/copula/first-person research — 2 December 2026

A four-entry author-side source packet now covers a, an, be and I (canonical task IDs CEFR1000-A1-0001 to CEFR1000-A1-0004). Cambridge official indexed search extracts show A1 for the selected article, linking-verb and first-person subject-pronoun senses. The directly opened Oxford 3000 by CEFR level PDF lists a/an at line 5, be at line 65 and I at line 391 in its A1 section. Oxford evidence is headword/POS list placement only, not exact-sense CEFR certification. Cambridge direct-page access was not confirmed.

The packet records three material editorial issues without changing the frozen shortlist:
- a/an are sound-conditioned forms in one indefinite-article system, so the manifest needs an explicit policy for whether the two written forms count as separate headwords or one sense family.
- The canonical shortlist stores the first-person subject pronoun as lower-case i. The display form is I; do not silently normalize the frozen shortlist. This needs an authorised editorial correction before a final manifest.
- The Myanmar glosses for a/an are grammatical explanations rather than direct word equivalents; be has context-sensitive translations; I requires register-sensitive Myanmar equivalents and is not gender-marked in English.

The four tasks remain PENDING_INDEPENDENT_REVIEW and PENDING_AI_REVIEW. The source packet is author-side research only; no reviewer, approval, WordNet mapping or exhaustive named-entity scan is claimed. The canonical shortlist, review tasks and AI Review Register were not modified.

## Latest verified staging CI snapshot before this report update — 2 December 2026

- [Five-level staging structural QA run 46890397923](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46890397923) — **success** on commit 8f7601ca911b4e652c7533f8638284f237b577b1. The five A1/A2/B1/B2/C1 structural-integrity jobs all concluded success; each emitted mode=structural, the expected level and errors=[]. The Node cross-level structural jobs for all five levels also concluded success.
- [Fail-closed release QA run 46890397912](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46890397912) — **failure at the final Human evidence and production release gates job**, as required while evidence is missing. Its log explicitly reports absent independent signoff, complete George/Emma British audio manifests and real listening for 2,000 clips per voice, browser/mobile test-run evidence, physical iPhone Safari attestation, dated GitHub Pages measurements, confirmed deployment and preservation receipts for 54 lessons plus the separate IELTS bank and established George/Emma production audio. The whole-manifest structural job in this run passed and logged A1=200, A2=200, B1=200, B2=200, C1=200. This failure is a truthful release blocker, not a structural-test failure.

These CI runs predate the new four-entry A1 research packet and its dedicated workflow job. The next push must verify the new audit/test job in an actual run. All 1,000 entries remain on editorial hold; independently checked=0; independently approved=0; AI PASS=0; release-eligible=0.

  
## Provenance-validator correction and A1 regression integration — 2 December 2026

The first CI run of the new A1 note exposed a genuine documentation-integrity failure: the shared evidence-note validator requires retained source URLs and at least one 40-character provenance SHA in each Markdown note. The JSON packet had both, but the Markdown note did not. The note now explicitly lists the four Cambridge URLs, the directly inspected Oxford PDF URL and five frozen blob SHAs. Cambridge is still labelled as search-extract-only; no direct-page verification is claimed.

The new A1 author-side workflow job now also runs the pre-existing 10-word A1 pronoun/determiner packet audit and adversarial tests. This closes a previous CI integration gap: that older packet/test existed but was not part of the fail-closed release-readiness workflow.

Observed failures that prompted the correction:
- [Staging structural checks run 46893244153](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46893244153), job “Fail-closed provisional review provenance” (job 143502670469), failed only at the shared evidence-note validator because the new Markdown note lacked a retained source URL and 40-character SHA. The log had already reported provisional intake consistency and zero independent approvals.
- [Go-live evidence QC run 46893244311](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46893244311), job “documentary-launch-gate” (job 143502671480), also stopped at the same missing-URL/SHA note validation. No deployment was attempted.

The corrected note and integrated A1 audit/tests are in the next staging commit; their post-fix CI outcome must be read from the subsequent run before claiming a pass.

  
## Post-fix CI evidence — 2 December 2026

- [Fail-closed QA run 46893244376](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46893244376), A1 articles/copula/first-person job 143502673640 — **success** on commit 22a2206f4f93fc3f82882f05c1bcda0ba29025ff. The dedicated author-side suite ran **17/17 adversarial tests** and the audit printed PASS for all four frozen source snapshots, Cambridge exact-sense labels, Oxford headword/POS lines and no-approval boundaries. The overall run still failed because the shared source-note validator found the Markdown URL/SHA omissions; that specific issue was fixed in the next commit.
- [Staging structural checks run 46893529292](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46893529292) — the provisional-review provenance job now **passed** after the Markdown source URLs and frozen SHAs were added. Its intake consistency check reported zero independent approvals; the structural A1, A2, B1, B2 and C1 jobs and adversarial fail-closed checks also completed successfully.
- [Independent-evidence denial run 46893529115](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46893529115) — **success by design**: the authenticated-evidence-missing assertion verified that the 1,000 entries remain provisional and zero independently approved. It produced a denial artifact, not a release approval.
- The go-live evidence QC run 46893529204 was still in progress at report capture. Its final conclusion must be checked before any claim about the documentary launch gate.

The A1 release-readiness job now also runs the pre-existing ten-word pronoun/determiner audit and adversarial tests, so both A1 function-word packets are dependencies of the fail-closed release-readiness job. This integration is part of the current workflow change and still requires its own post-commit run.

  
## Verified post-fix CI on current staging commit — 2 December 2026

Current verified code commit before this report-only update: c524dc716b63b2b9607931020459618e5a241a86. Main remains dca0db7aa30118ecc18350db8dc406e6cac91554.

- [Five-level staging structural QA run 46893761079](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46893761079) — **success, 15/15 jobs**. The five level structural jobs, five Node cross-level jobs, release-denial checks and audio-evidence adversarial checks all concluded success.
- [Fail-closed QA run 46893761032](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46893761032) — overall **failure only at the final Human evidence and production release gate**, with structural and author-side research jobs passing. The whole-manifest job 143504990589 logged A1=200, A2=200, B1=200, B2=200, C1=200 and PASS. The shared-source/C1 provenance job 143504630088 passed, including the evidence-note URL/SHA validator, C1 source audits and source-bound AI-register validator. The final gate job 143505157346 failed closed because no independent approvals/signoff, British George/Emma audio manifests and real listening for 2,000 clips per voice, browser/mobile regression, physical iPhone Safari evidence, dated Pages measurements, confirmed production deployment or preservation receipts for exactly 54 lessons plus the separate IELTS bank and existing George/Emma audio were present.
- In the same fail-closed run, A1 articles/copula/first-person job 143504630061 — **success**. Its new four-entry suite passed **17/17 tests** and its source audit printed PASS. The same job ran the existing ten-word A1 pronoun/determiner suite (**13/13 tests**) and audit; the audit confirmed 10 editorial holds, 0 independent approvals and no shortlist/task/reviewer/audio/device/hosting/production/release mutation.
- [Independent-evidence denial run 46893529115](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46893529115) — success by design: authenticated evidence was absent, so the controlled Node gate verified 1,000 provisional entries and zero independently approved, then uploaded a denial artifact.
- [Go-live documentary evidence QC run 46893529204](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46893529204) — **success as a report-only blocker audit**, not a release approval. It listed missing independent signoff, complete George/Emma audio/listening, desktop/mobile Chromium and WebKit regression, physical iPhone Safari, hosting measurements, preservation evidence and formal release-candidate approval. It separately passed the protected-production-assets diff check; no deployment occurred.

The A1 source packet is four research records, not four AI-reviewed or approved words. AI Review Register remains A1 20, A2 15, B1 20, B2 10, C1 40: **105 AI-reviewed, all 105 HOLD; 895 pending; AI PASS 0; independent checks 0; independent approvals 0; release-eligible 0**. Canonical shortlist and independent-review task files remain unchanged and all 1,000 remain on editorial hold.


## A1 body-part publisher evidence and CI correction — 2 December 2026

Current staging code commit for this tranche: `7f478b39b79169d29437c9a4a9a1e70a98ffe187`. The branch remains `cefr-5000-bilingual-qa-staging`; no production branch or deployment was changed.

- Added nine separate author-side research records for the frozen A1 noun tasks: **head, hand, eye, ear, nose, mouth, face, hair, foot**. Packet: `draft/CEFR-1000-EVIDENCE-2026-12-02-A1-BODY-PARTS-EXACT-SENSE-TRIAGE.json`, with a companion Markdown provenance note.
- Each record retains the Cambridge dictionary URL, the 2026-12-02 observation date and an official search-result extract reporting the selected anatomical/body-part noun sense at A1. The Oxford 3000-by-CEFR static PDF supplies a second A1 headword/POS placement only; it is **not** represented as exact-sense CEFR proof. Cambridge pages and the Oxford PDF were not directly inspected in this run; direct access is explicitly unconfirmed.
- Editorial risks retained for later independent review: `ear` example “She has a small ear.” is grammatically possible but weakly idiomatic; `hair` must distinguish uncountable head hair from the higher-level countable single-strand sense; `foot` Burmese gloss may overstate the scope because ခြေဖဝါး is the sole while ခြေထောက် can include the leg; `hand` လက်/arm boundary also needs fluent Myanmar review. No shortlist wording or example was silently changed.
- Added a dedicated fail-closed Python auditor and 28 adversarial tests, wired into both the five-level structural QA and release-readiness workflows. The audit pins the frozen shortlist/task blob SHAs, exact task IDs, publisher URLs, source dates, Oxford page references, snapshots, and the still-pending reviewer/approval fields. It rejects fabricated direct-page access, WordNet mapping, named-entity clearance, project-wide conflict screening, listening, iPhone review and deployment.
- Initial packet commit `a9a12f6dd5d4e10696e4ceeba29c1dd31cbf83f6` exposed a Git-blob SHA calculation bug in the new auditor: the 28 tests passed, but the SHA audit failed. The bug was corrected in `7f478b39b79169d29437c9a4a9a1e70a98ffe187`; the corrected run then passed all **28/28** tests and printed the expected audit PASS. The initial failure was not hidden.

### Verified workflow evidence

- [Five-level structural QA run 46904372156](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46904372156) — **success, 15/15 jobs** on corrected commit `7f478b39b79169d29437c9a4a9a1e70a98ffe187`. All five structural-level jobs and the existing author-side research/release-denial jobs concluded successfully. New A1 body-part job **143542382732** passed **28/28** tests and the pinned evidence audit.
- The earlier five-level run **46904173194** on `a9a12f6` failed only at the newly added A1 body-part auditor because of the SHA calculation defect; the test suite itself passed 28/28. The fix is on the branch and the corrected run above passed.
- [Fail-closed QA run 46904371962](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46904371962) on `7f478b39` — **completed failure only at the final human-evidence/production gate**. GitHub reported 33 jobs: 32 succeeded and the final gate job **143543794594** failed closed. Whole-manifest structural job **143543648002** passed; the new A1 body-part job **143543207762** passed; all author-side source and structural jobs succeeded. The final-gate log explicitly found zero independently approved entries, no verified British George/Emma audio manifests or real listening for 2,000 clips per voice, no matched browser/mobile regression signoff, no physical iPhone Safari attestation, missing dated Pages measurements (source bytes, published bytes, deployment duration, forecast bandwidth, builds/hour and Actions-workflow scope), incomplete confirmed production deployment, and missing preservation receipts for exactly 54 lessons plus the separate IELTS bank and established George/Emma production audio/privacy. This is the intended fail-closed result, not a structural QA failure.
- [Go-live documentary evidence QC run 46904173648](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46904173648) — **success as a report-only blocker audit, not release approval**. It logged 200 provisional written entries in each level and zero independent English, Myanmar, example, exact-sense CEFR or fully checked entries; both-voice listening receipts were zero and actual production was false. Its protected-production-assets diff check passed.
- That go-live audit explicitly blocked on: the independently approved 1,000-entry manifest; independent review packets and per-level signoffs; complete British George/Emma audio plus real listening; matched desktop/mobile Chromium and WebKit regression evidence; physical iPhone Safari and British-audio evidence; actual measured Pages size/bandwidth/deployment limits; preservation receipts for the 54 lessons, separate IELTS bank, established George/Emma audio and privacy; and formal release-candidate approval. The documented Pages policy ceilings were checked (1 GB site size, 100 GB monthly bandwidth, 600-second deployment, native 10 builds/hour with the scoped Actions exception), but actual site measurements remain absent.
- Browser regression workflow **46904173694** on the earlier staging commit had desktop Chromium, desktop WebKit and mobile Chromium completed successfully; mobile WebKit was still in progress at report capture. This is not a complete matched browser/mobile signoff and is not physical iPhone Safari evidence.

### Manifest and release state at report capture

| Level | Written shortlist | Independently checked | Independently approved |
|---|---:|---:|---:|
| A1 | 200 | 0 | 0 |
| A2 | 200 | 0 | 0 |
| B1 | 200 | 0 | 0 |
| B2 | 200 | 0 | 0 |
| C1 | 200 | 0 | 0 |
| **Total** | **1,000** | **0** | **0** |

AI Review Register remains **105 AI-reviewed, all 105 HOLD; 895 pending; AI PASS 0; release-eligible 0** (A1 20, A2 15, B1 20, B2 10, C1 40). The central source register remains 34 records (A1 2, A2 15, B1 5, B2 2, C1 10; 23 explicit-label matches, 7 mismatches, 4 without explicit labels); the new nine-word body-part packet is separate and is not added to that register's count.

All 1,000 entries remain on editorial hold. Independent approvals remain zero. No CEFR-1000 George/Emma listening signoff, physical iPhone Safari review, actual Pages measurement, formal release approval or confirmed production deployment is present. Existing protected production assets were not changed. **Staging only; no merge, publication or deployment.**


## 2026-12-02 update — A1 family and relationship exact-sense tranche

Final research/code commit at this report snapshot: `0d6f0f36b46cc505c2551c38970f3bf32309849f` (staging branch only).

- Added `draft/CEFR-1000-EVIDENCE-2026-12-02-A1-FAMILY-RELATIONSHIPS-EXACT-SENSE-TRIAGE.json` and its Markdown companion, covering the twelve frozen A1 noun tasks: family, mother, father, child, brother, sister, son, daughter, grandmother, grandfather, uncle and aunt. The JSON packet blob SHA is `ade0849c20a9d86811f0d989ba2c28a014140e31`.
- Cambridge selected-sense evidence is A1 for eight words (family, mother, father, child, brother, sister, son, daughter) and A2 for four (grandmother, grandfather, uncle, aunt). The four A2/A1 placement disagreements remain unresolved: Oxford 3000 A1 is headword/POS evidence, Oxford A1 family-topic tags are topic context, and LanguageCert's uncle A1 entry is from its Young Learners ESOL syllabus. None is silently promoted to exact-sense approval.
- Additional sense risks are recorded: family has a distinct B1 children-only sense; child has another A1 adult-offspring sense; brother/sister require a same-parents versus half-/step-sibling boundary decision. Myanmar notes flag register, sibling age, maternal/paternal side and kinship-by-marriage distinctions. Existing examples have grammar observations only; originality is not checked.
- Parent, mum and dad are recorded as possible replacement candidates because they are absent from the frozen shortlist. They were not inserted.
- All source URLs, 2026-12-02 observation dates, retrieval references and capture limitations are retained. Direct Cambridge/Oxford page/PDF access was not confirmed; these are official search-result extracts, not direct page inspection. One pre-existing Cambridge URL/date/source-blob record in the independent-review task file was snapshotted and preserved; the shortlist and task file were not edited.
- Added a pinned Python auditor and 25 adversarial tests, with jobs in both the release-readiness and five-level structural workflows. The family audit passed on the final research commit: release-readiness job **143576913546** passed 25/25 tests and the pinned evidence audit; five-level job **143576767824** also passed. Shared source-note validation passed in job **143576914412**.

### Workflow evidence on the final research commit

- [Five-level structural QA run 46913986579](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46913986579): **success, 16/16 jobs**.
- [Structural QA run 46913986332](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46913986332): **success, 15/15 jobs**.
- [Staging structural checks run 46913986471](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46913986471): **success, 8/8 jobs**.
- [Release-readiness run 46913986791](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46913986791): **completed failure, 33/34 jobs succeeded**. Only human-evidence/production gate job **143578128904** failed closed. Its log confirms no independent reviewer roster or dated signoffs, no verified British George/Emma audio manifests or real listening for 2,000 clips per voice, incomplete release-evidence browser/mobile test_runs, no physical iPhone Safari attestation, missing dated Pages measurements, incomplete confirmed deployment, and missing matching preservation receipts for exactly 54 lessons, the separate IELTS bank and established George/Emma production audio.
- [Go-live documentary QC run 46913986444](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46913986444): **success as a report-only blocker audit, not release approval or deployment**. The protected production-path diff check passed.
- [Automated browser/staging run 46913987028](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46913987028): **15/16 jobs succeeded at report capture; mobile WebKit remained in progress**. The earlier completed run [46913644263](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46913644263) passed 16/16 jobs including desktop Chromium, desktop WebKit, mobile Chromium and mobile WebKit. Neither run is physical iPhone Safari evidence.
- [Independent evidence gate run 46913986269](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46913986269) succeeded only in asserting that authenticated independent evidence is missing; it is not an approval.

### Current manifest and release blockers

| Level | Written shortlist | Independently checked | Independently approved |
|---|---:|---:|---:|
| A1 | 200 | 0 | 0 |
| A2 | 200 | 0 | 0 |
| B1 | 200 | 0 | 0 |
| B2 | 200 | 0 | 0 |
| C1 | 200 | 0 | 0 |
| **Total** | **1,000** | **0** | **0** |

All 1,000 remain on editorial hold. AI Review Register: **105 AI-reviewed, 105 HOLD; 895 pending; AI PASS 0** (A1 20, A2 15, B1 20, B2 10, C1 40). The new twelve-word packet is separate from the central source register.

The final release gate still reports these unverified items: independent English/Myanmar/example/source-backed CEFR signoffs and reviewer roster; George and Emma British English audio manifests with 1,000 headword plus 1,000 example clips each and real listening receipts for all 2,000 clips per voice; a complete release-evidence browser/mobile test_runs array; real physical iPhone Safari review; dated source/published Pages byte counts, deployment duration, forecast monthly bandwidth, builds/hour and Actions-workflow scope; confirmed production deployment; and hash-matched preservation receipts for exactly 54 lessons, the separate IELTS 1,000-word bank, established George/Emma production audio and privacy. Automated browser tests and a protected-path diff check do not substitute for these release receipts.

No shortlist or review-task entry was approved or re-levelled. No merge, publication, production deployment or main-branch modification was made. **Staging only.**


### Browser matrix completion after the report snapshot

The final research commit's [staging/browser regression run 46913987028](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46913987028) subsequently completed **success, 16/16 jobs**. Desktop Chromium, desktop WebKit, mobile Chromium and mobile WebKit all concluded successfully, along with all five provisional structural checks and adversarial regressions. This remains automated browser evidence only; it does not attest to a physical iPhone Safari session or fill the release gate's separate signed browser/mobile evidence record.


## 2026-12-03 update — B2 publisher-level and exact-sense conflict tranche

Latest research packet: `draft/CEFR-1000-EVIDENCE-2026-12-03-B2-PUBLISHER-LEVEL-AND-SENSE-CONFLICTS-TRIAGE.json` (blob `12b4b611350a13b0c74d24e97f8cb8fd242af80f`) with a Markdown companion. The packet is dated 2026-12-03 and covers ten existing B2 shortlist entries: **absolute, advertising, constant, personality, relief, resistance, retail, shame, somewhat, surely**.

### Research findings

- **Eight unresolved publisher/sense conflicts:** advertising (Cambridge B2 vs Oxford A2 headword/POS), personality (Cambridge B2 character sense vs Oxford A2 headword/POS), constant (Cambridge B2 frequent sense vs C2 unchanged-state sense), resistance (Cambridge C2 broad noun entry vs Oxford C1 topic/headword evidence), retail (Cambridge C1 noun vs Oxford B2 headword/POS), shame (selected C1 feeling sense vs separate A2 disappointment sense and Oxford B2 headword/POS), somewhat (Cambridge C1 vs Oxford B2 headword/POS), surely (Cambridge B2 vs Oxford B1 headword/POS).
- **Two broad B2 alignments, not approvals:** absolute and relief.
- Cambridge observations are official search-index extracts; direct Cambridge page opens were inaccessible and are not claimed as direct inspection. The official Oxford 3000 PDF was directly opened; its labels are headword/POS evidence only. Oxford 5000 and Oxford dictionary extracts remain search-index evidence. URLs, 2026-12-03 observation dates, capture methods and retrieval references are retained in the packet.
- English/Burmese editorial observations identify the constant definition's B2/C2 sense merge, the shame guilt-versus-disappointment distinction, resistance's possible over-physical Burmese gloss, somewhat's `တစ်စိတ်တစ်ပိုင်း` versus degree nuance, retail/wholesale contrast, and the rhetorical stance in surely. All ten example grammar notes are author-side; **example originality was not checked** and no independent English or fluent Myanmar signoff is claimed.
- Historical WordNet lineage/synset mapping was not recovered. Named-entity screening is not exhaustive; the capitalized historical/political “the Resistance” and the separate famous-person sense of personality are flagged.

### Files and safeguards changed

- Added the dated JSON and Markdown research packet without changing any shortlist row or level.
- Added one author-side evidence-update pointer to the independent-review task file. The ten task rows retain their prior source URL/date snapshots; review dimensions remain `PENDING`, reviewer identity/signature remain null, approvals remain false, and the 1,000-entry task inventory remains intact.
- Added a dedicated B2 auditor and **43 adversarial tests**. The auditor pins the frozen shortlist, current task file, packet blob, exact task IDs, source dates/hosts/label scopes, bilingual/example snapshots, unresolved conflicts and no-approval boundary. It rejects fabricated direct access, independent signoff, WordNet clearance, named-entity clearance and production evidence.
- Wired `b2-publisher-level-sense-conflict-research-integrity` into `.github/workflows/cefr-1000-release-readiness.yml`, including the job in the final release-readiness dependency list. The existing parallel A1–C1 structural matrix remains in place.
- New B2 Actions verification is **NOT YET VERIFIED**: no run ID/job log for the new B2 job has been returned as of this report update. The 43 tests and auditor are authored, not claimed as passed.

### Current manifest and AI register

| Level | Written shortlist | Independently checked | Independently approved |
|---|---:|---:|---:|
| A1 | 200 | 0 | 0 |
| A2 | 200 | 0 | 0 |
| B1 | 200 | 0 | 0 |
| B2 | 200 | 0 | 0 |
| C1 | 200 | 0 | 0 |
| **Total** | **1,000** | **0** | **0** |

AI Review Register: **105 AI-reviewed, all 105 HOLD; 895 pending; AI PASS 0** (A1 20, A2 15, B1 20, B2 10, C1 40). AI assessments remain author-side assistance only, not independent checks.

### Latest inspected CI evidence (historical to the new B2 workflow change)

- [Five-level structural QA 46913986579](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46913986579): **success, 16/16 jobs**.
- [Staging structural QA 46913986332](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46913986332): **success, 15/15 jobs**.
- [Staging structural checks 46913986471](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46913986471): **success, 8/8 jobs**.
- [Automated browser/mobile matrix 46913987028](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46913987028): **success, 16/16 jobs**; desktop Chromium, desktop WebKit, mobile Chromium and mobile WebKit all succeeded. This is staging browser simulation, not a physical iPhone Safari attestation or final approved-manifest release-candidate signoff.
- [Fail-closed release-readiness 46913986791](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46913986791): **33/34 jobs succeeded; only final human-evidence/production gate job 143578128904 failed closed**. Its inspected log reports no independent reviewer roster/signoffs; no George/Emma British audio manifests or real listening receipts for 2,000 clips per voice; missing matched release-evidence browser/mobile `test_runs`; no physical iPhone Safari attestation; missing dated Pages measurements; no confirmed production deployment; and incomplete hash-matched preservation receipts.
- [Go-live documentary QC 46913986444](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46913986444): **success as report-only blocker audit**, not release approval or deployment; protected production-path diff check passed.

These runs predate the new B2 publisher-conflict auditor/workflow job. They do not validate the new 43-test tranche.

### Remaining release blockers

1. Independent reviewer roster and dated signoffs for English, fluent Myanmar, original example grammar, exact-sense CEFR, pronunciation, named-entity, historical WordNet and cross-level risk remain absent. Independent checks/approvals remain zero.
2. George and Emma British English audio manifests/checksums and real listening receipts remain absent for the full headword/example set (1,000 headwords + 1,000 examples per voice; 2,000 voice-use clips per voice). No listening is claimed.
3. Final approved-manifest browser/mobile regression evidence is absent. The successful staging matrix is not physical iPhone QA.
4. Physical iPhone Safari evidence is absent; simulator/WebKit cannot substitute.
5. GitHub Pages actual source/published bytes, deployment duration, monthly bandwidth forecast, builds/hour and Actions workflow scope are not measured. Documented limits remain 1 GB repository/site, 600-second deployment, 100 GB/month soft bandwidth and 10 builds/hour soft limit (with the custom Actions workflow exception).
6. Confirmed production deployment evidence is absent.
7. Formal before/after hash receipts are absent for exactly 54 lessons, the separate IELTS 1,000-word bank, established George/Emma production audio and privacy. A protected-path diff pass is not a complete preservation receipt.

Research/code commits on the staging branch include: task evidence pointer `6577d943278a821d51021c7f8b4847335ca45613`; workflow integration `4bc7f2821d5c09b5edeaaddf8b1e93e4ae4cd112`; final B2 auditor `8a5c76c06ae27455f222abaf72f09af5de71742d`; release-gate evidence update `b48e54a1d95a383ea76b497c736f0b2ef8fa2616`. The B2 packet/notes are separately pinned by the hashes above.

All 1,000 entries remain on editorial hold. No shortlist level was changed, no independent review or approval was manufactured, and no audio listening, physical iPhone review, merge, publication, main-branch modification or production deployment is claimed. **Staging only.**


## 2026-12-03 update — C1 publisher-level and exact-sense conflict tranche

Latest packet: draft/CEFR-1000-EVIDENCE-2026-12-03-C1-PUBLISHER-LEVEL-AND-SENSE-CONFLICTS-TRIAGE.json (blob 2990e8fc7dd9b6ddd6cb0eb209ba5b852547e7d3) with a companion Markdown note. It records 17 existing C1 shortlist entries: **consistently, conversion, exclusively, naval, neutral, popularity, suspension, charter, invasion, syndrome, continuous, evaluation, imperial, vulnerable, precisely, diagnosis, transformation**.

### Research findings

- **Four Cambridge selected-sense labels above the provisional C1 target:** consistently (C2), conversion (C2), naval (C2), vulnerable (C2).
- **Four Cambridge selected-sense labels below the provisional C1 target:** popularity (B2), invasion (B2 military sense), continuous (B2 uninterrupted sense), precisely (B2 exactness sense). Cambridge's C1 use of *precisely* is a separate conversational agreement response; its C2 uses of *invasion* are separate figurative senses.
- **Four Cambridge C1 selected-sense labels:** exclusively, neutral, evaluation, transformation. Oxford 5000 gives C1 headword/POS markers for exclusively and transformation but B2 markers for neutral and evaluation.
- **Five Cambridge captures without a visible CEFR label:** suspension, charter, syndrome, imperial and diagnosis. Oxford 5000 marks suspension, charter, syndrome and diagnosis C1 at headword/POS level; imperial was not found in the searchable PDF text. These observations do not independently substantiate exact-sense C1.
- **Two broad publisher alignments, not approvals:** exclusively and transformation.
- Oxford 5000 PDF markers: 9 C1, 5 B2, 3 searchable-text non-matches. They are headword/POS evidence only. Cambridge captures are official search-result extracts; direct Cambridge page access was not confirmed. The Oxford 5000 PDF was directly opened and exact line ranges retained.
- Previously documented C1 entries **actively, legendary, sacred and regulatory** were deliberately excluded to avoid duplicating earlier C1 research packets.

### Bilingual and example triage

- **charter:** the current Myanmar gloss may be too legalistic/narrow for an organisation's statement of aims and values.
- **vulnerable:** the Myanmar gloss captures physical harm but may not fully express susceptibility to influence or attack.
- **conversion, imperial and precisely:** the Myanmar wording needs fluent review for semantic scope and possible redundancy.
- **precisely:** the existing measurement example is grammatical but selects the B2 exactness sense, not the C1 agreement response.
- **syndrome:** the example is grammatical; “the syndrome” assumes the condition is already identifiable in context.
- The other examples were checked for basic grammar and sense fit on an author-side first pass. No corpus/plagiarism or example-originality check, independent English review or fluent Myanmar signoff is claimed.

### Files and safeguards

- Added the 17-record JSON packet and companion Markdown note; no shortlist entry or CEFR level was changed.
- Added Cambridge and Oxford source URLs plus the 2026-12-03 observation date to 17 task rows. A single author-side evidence pointer links those task IDs. Review dimensions remain PENDING; reviewer assignments, identities and signatures remain null; approvals remain false.
- Added scripts/qa/audit_cefr1000_c1_publisher_level_sense_conflicts.py and tests/test_cefr1000_c1_publisher_level_sense_conflicts.py with **42 adversarial tests**. The auditor pins the frozen shortlist/task/source blobs, 17 task IDs, bilingual/example snapshots, publisher labels and scopes, Oxford PDF line ranges, unresolved conflicts, source dates/URLs and the no-approval boundary.
- Added parallel job c1-publisher-level-sense-conflict-research-integrity to .github/workflows/cefr-1000-release-readiness.yml and added the new artifacts to its path filters. The job is a dependency of the final fail-closed release-readiness gate.
- **CI execution is not yet verified for this new job:** the GitHub connector returned no workflow-run record for workflow integration commits e83638f9023bc5821e106ea27c1eaf22057fb811 and b49e31d9db6e21118bb3447e2726c55f32c82718. The 42 tests and audit are authored, not claimed as passed.
- A repository read-back consistency check confirmed the 1,000-entry / 200-per-level manifest, 17 packet-to-task-to-shortlist snapshots, source dates/URLs, and unchanged pending/unsigned/zero-approval states. This is a data-integrity spot-check only; it does not execute or pass the 42 Python tests or the GitHub Actions job. The latest report commit has no combined status checks returned.

### Current inventory and release decision

| Level | Written shortlist | Independently checked | Independently approved |
|---|---:|---:|---:|
| A1 | 200 | 0 | 0 |
| A2 | 200 | 0 | 0 |
| B1 | 200 | 0 | 0 |
| B2 | 200 | 0 | 0 |
| C1 | 200 | 0 | 0 |
| **Total** | **1,000** | **0** | **0** |

AI Review Register remains **105 AI-reviewed, 105 HOLD; 895 pending; AI PASS 0** (A1 20, A2 15, B1 20, B2 10, C1 40). Current author-side source leads are **144 task-manifest records / 288 URL references / 201 unique URLs**: A1 32/52, A2 15/32, B1 15/17, B2 23/54, C1 59/133.

Remaining gates are unchanged: genuine independent review and signoffs; full George/Emma British headword/example audio plus real listening receipts; final-manifest browser/mobile evidence; physical iPhone Safari review; dated GitHub Pages size/build/bandwidth measurements; confirmed production deployment; and hash-matched preservation receipts for 54 lessons, the separate IELTS 1,000-word bank, established production audio and privacy.

Research and safeguard commits:
- Task evidence update: 7ca39f852fbe969c17f784705b6f79210aec5d56
- Packet initial creation: abaa40c27175bad374958344d3c39d356804bd70
- Corrected packet counts/conflict scope: 52d49b1458e3da6d3df846bb0c5ba6c2103361ed
- Companion note hash refresh: 7be0a31378a063f8a6d664019348c0d4ae3e3713
- Auditor initial commit: ba0daf771c93189cbf552b410352915eb965a0bd
- Auditor shortlist-identity fix: d37db2d8381bf122b548f665d66e1a7735e1a9d8
- Adversarial tests: c4bd0b004027bcb896af81803f4a5302d4ee3022
- Workflow job integration: e83638f9023bc5821e106ea27c1eaf22057fb811
- Workflow path filters: b49e31d9db6e21118bb3447e2726c55f32c82718

All 1,000 remain on editorial hold. No independent approval, audio listening, physical iPhone review, merge, publication, main-branch change or production deployment is claimed. **Staging only.**


## 2026-12-03 A1 education, reading and social-noun cross-publisher supplement

This run added a dated eight-record A1 research packet:
- `draft/CEFR-1000-EVIDENCE-2026-12-03-A1-EDUCATION-READING-SOCIAL-NOUNS-TRIAGE.json` (blob `af78bdbac621024db8a5c7655c4a3d64caab2f0b`)
- Companion note `draft/CEFR-1000-EVIDENCE-2026-12-03-A1-EDUCATION-READING-SOCIAL-NOUNS-TRIAGE.md` (blob `ce8ea7b8f0bdb7a1721471e1f442ac2f8d90e489`)

The eight records cover **home, house, school, teacher, student, book, friend and name**. Five overlap the 2026-11-30 A1 yes/no-to-not-exact-sense packet (home, school, teacher, student and book); this is a supplementary Oxford headword/POS and additional Cambridge-edition cross-check, not five new task records. Only **house, friend and name** are new task IDs in this tranche. The packet and auditor explicitly prevent double-counting.

### Publisher evidence and editorial findings

Cambridge official search-result extracts observed 2026-12-03 show A1 selected-sense labels for all eight records. Eight direct Cambridge dictionary page opens were inaccessible through the web reader, so these remain search-indexed publisher extracts, not direct page receipts. The Oxford University Press *Oxford 3000 by CEFR level* PDF was directly opened; it lists all eight A1 headword/POS entries, with exact PDF line locators (book 94/p.1; friend 317/p.2; home 375/p.2; house 383/p.2; name 511/p.2; school 676/p.3; student 751/p.3; teacher 772/p.3). Oxford evidence is **headword/POS only**, not sense-specific CEFR approval.

- **home:** The frozen entry is a noun but “I go home after school” uses directional adverbial *home*. Cambridge labels the live/place noun A1 and the directional adverb A2. This mismatch had already been noted in the prior A1 packet; the new tranche adds the Oxford A1 n., adv. locator and a candidate noun example for reviewer consideration.
- **house:** The A1 physical-building noun is distinct from *home* as a place of belonging. The Burmese gloss “အိမ်” may need refinement to “လူနေအိမ်” or “အိမ်အဆောက်အအုံ” to preserve that distinction.
- **school:** The example selects the place/building sense; keep it distinct from school as a period/activity of education and from the time during a school day.
- **teacher:** The frozen definition “a person who helps students learn” may be too broad; the publisher sense is someone whose job is to teach. Myanmar “ဆရာ၊ ဆရာမ” is natural but needs register/context review.
- **student:** The Cambridge A1 sense includes school and university study. The Burmese gendered forms need a clear treatment for unspecified or mixed groups.
- **book:** The A1 reading-text noun must remain distinct from a writing book and the verb *book* meaning reserve.
- **friend:** The A1 person-you-know-and-like sense must remain distinct from A2 old friend, B1 be/make friends and the digital-network verb.
- **name:** The frozen definition mentions only identifying someone, while the A1 publisher sense includes people, things and places. B1 name verbs and the B2 reputation sense are separate.

The packet includes author-side Myanmar notes and candidate examples. No example originality/plagiarism check, independent English review or fluent Myanmar signoff is claimed.

### Safeguards and CI boundary

Added:
- `scripts/qa/audit_cefr1000_a1_education_social_nouns.py` (blob `c12fc1534f44c25d131b1a611ec9a215100d46d3`)
- `tests/test_cefr1000_a1_education_social_nouns.py` (blob `a016873f0f59f336595b98eb1ac8cba50437c845`), **43 adversarial test methods**
- A parallel `a1-education-social-nouns-research-integrity` job in `.github/workflows/cefr-1000-release-readiness.yml`, also added as a dependency of the final release gate. Workflow integration commit: `8dcb54914bb8983ad2ad0b6a9bbe850a0a8c628f`.

The audit pins the frozen shortlist/task blobs, the new packet, all eight task links, Cambridge exact-sense versus Oxford headword/POS evidence scopes, publisher access limits, the five-record overlap, Myanmar/example snapshots and the no-approval boundary. The canonical shortlist and independent-review task file were not edited.

**New A1 job CI is NOT VERIFIED yet.** The latest test commit is `470953443c224291f7f7116cb385d546952af8b6`. The available GitHub Actions reader returned no push-run ID and no combined status records for that commit; therefore the 43 tests and new A1 audit are authored but not claimed as passed. The note is present in the repository, but shared evidence-note validation for the new note is also not yet confirmed by a new Actions log.

### Verified staging baseline (older tested commit)

These results are from commit `11295e4f3088a28b113252d68fc32c1e57760ac4`, **before** the new A1 research changes; they are baseline evidence, not verification of this new job:

- [Five-level structural QA run 46792171840](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46792171840): **15/15 jobs succeeded**, including A1–C1 structural checks and release-denial regressions.
- [Browser/mobile matrix run 46792171987](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46792171987): **15/15 jobs succeeded**. Desktop Chromium, mobile Chromium, desktop WebKit and mobile WebKit each passed **5/5** browser tests (20/20). This is staging simulation, not physical iPhone Safari QA or approved-manifest release-candidate signoff.
- [Fail-closed release-readiness run 46792171907](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46792171907): 22 research/structural preflight jobs passed; final human-evidence job **143157633884 failed closed**. Its log confirms missing independent signoffs, George/Emma audio/listening receipts, final-manifest browser evidence, physical iPhone Safari, hosting measurements, confirmed deployment and formal preservation hashes. This is an expected release denial, not permission to publish.

### Current inventory and release decision

| Level | Written shortlist | Independently checked | Independently approved |
|---|---:|---:|---:|
| A1 | 200 | 0 | 0 |
| A2 | 200 | 0 | 0 |
| B1 | 200 | 0 | 0 |
| B2 | 200 | 0 | 0 |
| C1 | 200 | 0 | 0 |
| **Total** | **1,000** | **0** | **0** |

All 1,000 entries remain on editorial hold. The separate AI Review Register remains 105 AI-reviewed / 105 HOLD / 895 pending / AI PASS 0. The three new task IDs are author-side evidence leads only; all human review dimensions remain PENDING, reviewer identities/signatures remain empty and approvals remain false.

Outstanding gates remain unchanged: independent English/Myanmar/example/CEFR and risk signoffs; complete George/Emma British headword/example audio plus real listening receipts; final approved-manifest browser/mobile regression; physical iPhone Safari review; dated GitHub Pages measurements; confirmed production deployment; and formal hash-matched preservation receipts for 54 lessons, the separate IELTS 1,000-word bank, established George/Emma production audio and privacy.

No shortlist level was changed, no review task was approved, no main-branch change or merge occurred, and no audio listening, physical iPhone review, public publication or production deployment is claimed. **Staging only.**


## 2026-12-03 update — A2 temporal/quantifier publisher and exact-sense tranche

Added six author-side source records for ago, maybe, less, hope, local and video in draft/CEFR-1000-EVIDENCE-2026-12-03-A2-TEMPORAL-QUANTIFIER-PUBLISHER-TRIAGE.json, with a companion Markdown note. The packet preserves task IDs, shortlist snapshots, Cambridge/Oxford source URLs, 2026-12-03 observation dates, exact PDF line locators and author-side provenance. The frozen shortlist and review-task manifest were not edited.

Cambridge official search extracts give exact-sense labels: A2 for ago, maybe, less, hope and video; B1 for the selected local adjective sense. Direct Cambridge page opens were inaccessible, so these remain official search-result extracts. The official Oxford 3000 PDF was directly opened: ago A1 adv. (p.1 line 22), hope A1 v. (p.2 line 379), local A1 adj. (p.2 line 453), maybe A1 adv. (p.2 line 473), video A1 n. (p.3 line 858), and less A2 det./pron., adv. (p.5 line 1367). Oxford rows are headword/POS placements only, not exact-sense CEFR certificates.

Five publisher-level differences are retained for independent resolution (ago, maybe, hope, local, video); less is a broad A2 alignment. Myanmar/example first-pass notes flag ago word order and past-simple grammar, maybe versus may be, less/fewer countability, hope plus finite-clause grammar, local adjective naturalness, and video countability. These are author-side observations, not independent English/Myanmar reviews or example-originality checks.

Added scripts/qa/audit_cefr1000_a2_temporal_quantifier_publisher_triage.py and tests/test_cefr1000_a2_temporal_quantifier_publisher_triage.py with 30 adversarial checks. Added parallel job a2-temporal-quantifier-publisher-triage-integrity to the release-readiness workflow and made the final human-evidence gate depend on it. Tests and workflow wiring are authored; CI execution must be checked separately before claiming PASS.

CI diagnosis: run 46934659643 executed on commit 825bc8f128d964e80b27190c734a568971ef8707 before the branch's later auditor-pin repairs. Its A2 foundational test and A2 contextual-noun audit logs show stale frozen review-task blob SHA 2a4a098a23910ebdf56d1507fe69e5d822848477 while the frozen task file at that commit is b69eb17ce4bef363c774024439c2e2f928e68500. The branch subsequently advanced 37 commits beyond 825bc8, including updates to affected auditor SHA pins. A new head run is required; the old run is not evidence that the repaired branch passes.

The frozen review-task manifest still contains 144 source-bearing task rows, 288 URL references and 201 unique URLs: A1 32/52, A2 15/32, B1 15/17, B2 23/54, C1 59/133. The new A2 tranche is six additional packet-only records with 12 source-observation URL references across 7 distinct URLs; the six task rows themselves retain empty source_evidence_urls and null source_observed_on to avoid mutating the frozen task manifest. AI Review Register remains 105 AI-reviewed / 105 HOLD / 895 pending / AI PASS 0.

Inventory remains A1 200 written / 0 independently checked / 0 approved; A2 200 / 0 / 0; B1 200 / 0 / 0; B2 200 / 0 / 0; C1 200 / 0 / 0. All 1,000 remain on editorial hold. Independent review, full George/Emma British headword/example audio and real listening receipts, final browser/mobile evidence, physical iPhone Safari review, dated GitHub Pages measurements, confirmed production deployment and formal hash-matched preservation receipts for 54 lessons, the separate IELTS bank, established production audio and privacy remain outstanding. Staging only.


Implementation commits for the 2026-12-03 A2 temporal/quantifier tranche:
- Research JSON: f05428e2905c2e40c6276187e787d6a89622b9c4
- Companion notes: 2276c6b9861a41a88265f155b825ef738abc0f15
- Auditor initial commit: 76a079b8d75a886d3eb164ca63f42be87d4b1145
- Adversarial tests: 0d0891108fd9b8eb328b6dcd5ec70c0ce57242b0
- Workflow integration: 393a1560941633000487afb231d502d5a711f07b
- Auditor escape correction: 5f499119eb9bd5b9d3f3fd13281a7eb2c9c55b91
- This report update is the current staging record; no new Actions run record was returned for the research, workflow or auditor-fix commits. The new 30-test suite and auditor are authored but NOT CI-verified. Do not claim PASS until an actual run and logs are available.


### Source-provenance accounting clarification

A fresh read-back of the frozen task manifest confirms 144 source-bearing task rows, 288 URL references and 201 unique URLs; per-level task-manifest counts remain A1 32/52, A2 15/32, B1 15/17, B2 23/54 and C1 59/133. The new A2 temporal/quantifier packet contributes six additional author-side records, 12 publisher-source observations and 7 distinct URLs, but these are recorded in the packet only. The six task rows still have empty source_evidence_urls and null source_observed_on. This is intentional: the independent-review task manifest was left unchanged so its pinned blob SHA and all review statuses remain stable. Do not add the packet-only URLs to task-manifest totals without a separately audited task-manifest update.


## Verified QA baseline and current-branch verification boundary

The last fully recorded staging baseline in release-gate evidence is structural run 46792171840 (15/15 jobs success; five levels and cross-level checks), and browser/mobile run 46792171987 (15/15 jobs success across desktop Chromium, desktop WebKit, mobile Chromium and mobile WebKit). The browser matrix scope is STAGING_UI_SIMULATION_NOT_APPROVED_MANIFEST_REGRESSION; physical iPhone Safari is explicitly false. Documentary go-live QC run 46791743224 passed source-note validation and protected-path diff (54 lessons/IELTS/production assets unchanged in that staging diff), but formal before/after hash receipts remain NOT_VERIFIED and this was not deployment. Release-readiness run 46792171907 passed 22 preflight jobs and correctly failed the human/production gate closed.

A later push run 46934659643 on 825bc8f128d964e80b27190c734a568971ef8707 failed because stale frozen review-task SHA pins remained in older auditors; representative A2 foundational and contextual-noun logs confirm the mismatch. The branch is now 45 commits ahead of that base with auditor-pin repairs and the new A2 tranche, but fetch_commit_workflow_runs returned no run records for the new research/workflow/auditor/report commits (latest report commit before this note: 09314f323254dc67fd0b425b1bd066c3b1db00db). Therefore current-head tests are NOT VERIFIED. No new PASS is claimed.


## B1 foundational exact-sense research tranche — 3 December 2026

A separate author-side packet now records six frozen B1 entries: **direction, independent, wonder, effort, imagine, impact**. It does not alter the shortlist or independent-review task statuses.

- Cambridge selected-sense evidence places **direction** (position), **wonder** (question/curiosity), **effort** (energy/activity), and **imagine** (mental picture) at B1.
- **independent**: Cambridge distinguishes B1 self-reliance/not needing help from B2 not controlled/not influenced. The frozen shortlist wording (“not controlled by another person or organisation”) fits B2 more closely than B1.
- **impact**: the selected “powerful effect” noun sense is B2; the collision-force noun sense is C2. The frozen B1 placement conflicts with its own effect definition.

Research files:
- [B1 JSON evidence packet](CEFR-1000-EVIDENCE-2026-12-03-B1-FOUNDATIONAL-EXACT-SENSE-TRIAGE.json)
- [B1 Myanmar and editorial notes](CEFR-1000-EVIDENCE-2026-12-03-B1-FOUNDATIONAL-EXACT-SENSE-TRIAGE.md)

The six records include author-side Myanmar proposals, original example drafts, grammar notes, source URLs, observation date 2026-12-03, and source-result provenance. They are not independent verification, example originality clearance, or approval. Oxford placements were not retrieved for this tranche; historical WordNet lineage and exhaustive named-entity screening remain unverified. The packet is separate from the review-task manifest, so the existing 144 source-bearing review tasks / 288 URL references / 201 unique URLs remain unchanged. New research packet records: 6; Cambridge source observations: 12; unique URLs in packet: 8. All six words remain editorial hold.


## Additional B1 exact-sense research — notice / basic (3 December 2026)

A two-record source packet was added:
- `draft/CEFR-1000-EVIDENCE-2026-12-03-B1-NOTICE-BASIC-SENSE-CONFLICTS.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-03-B1-NOTICE-BASIC-SENSE-CONFLICTS.md`

**notice** (task `CEFR1000-B1-0443`): the shortlist selects the noun meaning a written information/sign message. Cambridge explicitly labels that INFORMATION/SIGN sense A2; its distinct WARNING and ATTENTION noun senses are B1. This is a material exact-sense mismatch, not evidence that the selected A2 sense is B1. The example must not borrow the CEFR label of a different sense. Editorial decision remains open.

**basic** (task `CEFR1000-B1-0445`): Cambridge Learner's Dictionary explicitly labels the selected “only the things most necessary” adjective sense B1. Cambridge Essential British English gives B1 for related main/important and simple senses. This is a source-supported B1 lead, not universal CEFR certification.

The packet includes original author-side example drafts, grammar notes, Myanmar sense distinctions, source URLs and observation dates. It records that Oxford exact-sense corroboration, independent Myanmar review, historical WordNet lineage and exhaustive named-entity screening remain incomplete. No task review field, reviewer identity, approval, or shortlist entry was changed.

A fail-closed packet auditor and 10 adversarial tests were added:
- `scripts/qa/audit_cefr1000_b1_notice_basic.py`
- `tests/test_cefr1000_b1_notice_basic.py`

The new packet, auditor and tests are included in the release-readiness workflow's push path filters. The report's inventory remains unchanged: 200 written per level, 0 independently checked, 0 approved; all 1,000 remain on editorial hold. The new auditor/test job has not yet produced a verified Actions run in this update.


## CI repair — stale A2 task-manifest pins (3 December 2026)

The previously unreported push run [46966155894](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46966155894) was inspected at job and log level. All five level-specific structural jobs passed (A1, A2, B1, B2, C1), as did the other research integrity jobs except two A2 research jobs. The A2 comparative lexical-conflict job (143769217014; 42/43 tests passed) and A2 noun/function-word job (143769217239; 53/54 passed) each failed only because their frozen-task test constant still expected the obsolete task blob `2a4a098a23910ebdf56d1507fe69e5d822848477`, while the unchanged current review-task manifest blob is `b69eb17ce4bef363c774024439c2e2f928e68500`. The log confirms the mismatch; it does not indicate a content or review-status mutation.

Repaired the two auditor constants to pin the actual current manifest:
- Comparative auditor commit: `c83a31c31a4636784999fd35203b25f6520445c2`
- Noun/function-word auditor commit: `6d559142de6a4a8c11f2ae810fd818ad82c1ad83`

Added both auditor paths and the noun/function-word test path to the release-readiness workflow push filters so auditor-only changes trigger verification:
- Workflow commit: `b640f34c23df14e6d4309707c1bc8494a09429f7`

A new Actions run for the workflow/path-filter repair commit was not returned by the GitHub run lookup at report time. Therefore the repaired A2 jobs and the current combined workflow remain **NOT YET VERIFIED**; do not infer a pass from the code change. The earlier run 46966155894 remains failed and must not be relabelled.

The canonical shortlist remains blob `475e68ae17ab97bd937e73e5ce4794e0dcd76551`; the independent-review task manifest remains blob `b69eb17ce4bef363c774024439c2e2f928e68500`. Both were read back unchanged. All 1,000 entries remain on editorial hold; independent checks and approvals remain zero. No production files, main branch, merge, publication or deployment were changed.


## CI failure triage and narrow repairs — 3 December 2026

The push-triggered run [46982543290](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46982543290) completed with 30 jobs; 28 succeeded and two failed. This is not an all-green release-readiness result.

1. **Shared source register / C1 provenance job** (job 143827510569) failed at source-note validation. Its log identified one issue: the C1 publisher-level Markdown note contained no retained raw source URL, although the JSON packet had the URLs. Added the 17 Cambridge dictionary entry URLs and official Oxford 5000 PDF URL to the note, with the 2026-12-03 observation date and explicit limits on direct Cambridge access and Oxford headword/POS scope. Repair commit: 17b53e0eba280d18b13c2501e00c3d50d9847a25.
2. **A1 education/social noun adversarial tests** (job 143827510759) ran 43 tests and failed two assertions for the name noun. The packet accurately said “not things and places”; the auditor and test required the semantically equivalent but narrower literal “thing or place”. Updated the auditor and test to accept either wording without changing the research packet, shortlist, or review tasks. Auditor commit: b537e16ab46991fb10e1bd2585820f6cb32b8b84; test commit: 7baa611f300f7196e4f87db1ca2cffe0005368bd.

These are targeted documentation/test-alignment repairs only. They do not change review or approval status. The repair commits require a new push-triggered Actions run; until that run and its job logs are inspected, both repairs remain NOT CI-VERIFIED.

## Current frozen-manifest read-back

Read directly from the staging branch on 2026-12-03:
- Shortlist blob: 475e68ae17ab97bd937e73e5ce4794e0dcd76551; 1,000 rows; A1/A2/B1/B2/C1 exactly 200 each; no duplicate (headword, part_of_speech) keys; no missing headword, POS, English definition, Myanmar meaning or example fields.
- Review-task blob: b69eb17ce4bef363c774024439c2e2f928e68500; 1,000 tasks; exactly 200 per level; sampled review dimensions pending and reviewer/signature fields empty.
- Shortlist flags: 1,000 editorial holds; reviewed English 0, Myanmar 0, examples 0, level 0, pronunciation 0; release approvals 0.
- The two frozen files remain unchanged. New C1 note and A1 audit/test repairs are separate author-side documentation/QA changes.

The prior known CI failures remain historical failures; no repaired result is inferred from code changes. All 1,000 entries remain editorial hold. Audio generation/listening, final approved-manifest browser/mobile regression, physical iPhone Safari evidence, hosting measurements, production deployment and production-asset preservation receipts remain outstanding. Staging only.


## Additional stale-pin and task-provenance repairs — 3 December 2026

Further job-log review found three distinct causes in the then-current staging runs:

- C1 misconstrue audit job 143862557565 failed because its actual frozen review-task SHA pin still expected 2a4a098a23910ebdf56d1507fe69e5d822848477. The auditor now pins the actual unchanged task-manifest blob b69eb17ce4bef363c774024439c2e2f928e68500. Commit: bfd1ea20dfd2c5b0012ec8de0a604ce131253538.
- AI review register integrity job 143862556838 failed because the register's frozen_inputs.review_tasks_blob_sha was stale. Updated only that provenance pointer to b69eb17ce4bef363c774024439c2e2f928e68500; AI review statuses, 105 HOLD rows, 895 pending rows and zero PASS rows were not changed. Commit: eae65049aa8a091425df78bc97c7eb65c30c8066.
- C1 invasion/terrorism job 143862556994 showed that task CEFR1000-C1-0835 (invasion) already carries two author-side source URLs and observation date 2026-12-03 in the separate review-task manifest, while the packet auditor incorrectly demanded empty source fields. The auditor now accepts exactly those two expected publisher URLs and that date for this task only, while continuing to reject unexpected source pointers on other tasks and keeping every review dimension pending. Commit: 7667f00971e49e6e8adbddfede9aa05783f0da6d.

The C1 misconstrue and invasion auditor repairs, plus the AI register provenance pointer update, are not independent review and do not confer approval. Their new Actions results must be read from completed runs before any PASS claim.

## Current Actions observations after repairs

- Run 46992379348 (fail-closed QA) was still executing when queried; 30 jobs were present, with research and structural jobs queued/in progress. No final conclusion was available.
- Run 46992379417 (five-level structural QA) had a C1 misconstrue SHA-pin failure in job 143862557565; that auditor pin has since been repaired.
- Run 46992379365 (staging structural QA) had a source-bound AI register failure in job 143862556838; the register's frozen task SHA pointer has since been repaired. Browser jobs were still running at query time.
- Run 46992379364 (staging structural QA) had a C1 invasion/terrorism source-pointer assertion failure in job 143862556994; the auditor has since been corrected to match the documented author-side pointer.
- Run 46992379427 (staging structural checks) had a fail-closed provisional provenance job failure. Its log also showed a C1 packet source audit failure; the exact underlying C1 packet check remains to be re-run after the provenance updates.
- Go-live documentary run 46992583716 failed its documentary-launch gate (job 143863285025). It remains a blocker audit, not a deployment.
- The AI register integrity run 46992591188 and AI-reviewed release-readiness run 46992591178 were queued/in progress after the register update; no conclusions were available when queried.
- The report update itself is documentation only. No new all-green run or production evidence is claimed.

The latest C1 invasion audit repair is commit 7667f00971e49e6e8adbddfede9aa05783f0da6d. The frozen shortlist and task blobs remain 475e68ae17ab97bd937e73e5ce4794e0dcd76551 and b69eb17ce4bef363c774024439c2e2f928e68500 respectively. All 1,000 entries remain on editorial hold; 0 independently checked and 0 approved. No production deployment, merge, publication or main-branch change occurred.


## Additional substantive A1 research added — 3 December 2026

A dated four-record publisher-evidence packet covers **school, teacher, student, book**:
- `draft/CEFR-1000-EVIDENCE-2026-12-03-A1-SCHOOL-STUDY-EXACT-SENSE-TRIAGE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-03-A1-SCHOOL-STUDY-EXACT-SENSE-TRIAGE.md`

Cambridge publisher extracts show A1 for the selected count-noun senses of **teacher**, **student** (with a school/university distinction between Learner's Dictionary and standard-entry wording), and **book** (reading-book sense; a separate writing-book sense also exists). Cambridge's captured **school** A1 label is for the uncountable schooling/activity sense; the shortlist's countable institution/place sense is not clearly assigned a CEFR level in the captured extract and remains unresolved. The official Oxford 3000 PDF lists school, teacher, student and book as A1 nouns (extracted lines 2356, 2698, 2624 and 323 respectively); this is headword/POS corroboration only, not exact-sense certification.

Bilingual and example observations:
- teacher: current “helps students learn” definition is broader than the occupational teaching sense; Myanmar ဆရာ၊ ဆရာမ needs a fluent reviewer for contextual/gender-neutral use.
- student: Cambridge notes UK school learners are usually called pupils in the standard entry; Myanmar ကျောင်းသား၊ ကျောင်းသူ works for school contexts, while university contexts may need တက္ကသိုလ်ကျောင်းသား/ကျောင်းသူ.
- book: reading-book and writing-book senses should not be collapsed; စာအုပ် is natural for the reading sense, with ဗလာစာအုပ်/မှတ်စုစာအုပ် potentially needed for writing books.
- school: keep the selected countable institution sense distinct from the A1 schooling/activity sense; no CEFR level change proposed.

All source URLs and observations are dated 2026-12-03. Cambridge evidence is recorded as publisher search extracts, not direct page verification. Oxford evidence is recorded with PDF line locators. The new author-side auditor and 10 adversarial tests are:
- `scripts/qa/audit_cefr1000_a1_school_study_exact_sense.py`
- `tests/test_cefr1000_a1_school_study_exact_sense.py`

The evidence packet and auditor preserve the original shortlist and review tasks. The independent-review task file was restored byte-for-byte to its frozen blob SHA `b69eb17ce4bef363c774024439c2e2f928e68500`; source leads remain in the separate research packet. All four review tasks remain pending; no reviewer, signoff or approval fields were changed.

## CI investigation and repairs — 3 December 2026

- Run [46992676757](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46992676757): all 15 listed jobs succeeded, including five provisional structural QA levels, five Node cross-level structural levels, release-refusal checks and audio-evidence adversarial checks.
- Run [46992676883](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46992676883): C1 racism/spy/treasury and C1 obfuscate research auditors failed because their `CURRENT_TASKS_SHA` pins referenced an obsolete blob. Updated to the frozen task blob in commits `1fff6b8a71c8c7bbd63e17e06d6ec6e09376c305` and `0d5641abc57d4efe8d66faddd20d62b488fadc04`.
- Run [46992676960](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46992676960): desktop Chromium/WebKit and mobile Chromium/WebKit passed; provisional structural A1/A2/B1/B2 jobs passed. Six adversarial/structural jobs failed because two additional C1 evidence auditors pinned the obsolete task SHA `2a4a098a23910ebdf56d1507fe69e5d822848477`. Logs identified the shared root cause in C1 tenth-four Oxford-topic-conflicts and C1 dignity/harassment auditors; updated their current-task pins to frozen SHA `b69eb17ce4bef363c774024439c2e2f928e68500` in commits `f811000614119f45e7ab74a8b791c1bc15198fc3` and `709d7afca306340d1fe01a4d0a48f616bff3d588`. These repairs await a fresh Actions run; they are not yet claimed as passing.
- Run [46992677034](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46992677034): documentary launch gate failed, as release evidence is still incomplete.
- New A1 school/study research workflow integration: `3afa6ea6950027c2bf02778030fe2bb527849b23`. The new workflow and auditor/tests have not yet returned an Actions run result; no PASS is claimed.

The task-manifest restoration and C1 pin repairs are author-side integrity maintenance only. They do not create independent review evidence or release approvals.


## 3 December 2026 — latest Actions failure triage and provenance repairs

Inspected the completed push run [46992727999](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/46992727999) at staging commit `9662c7468a90a3e67746c171aa604404c9faced8`, including job conclusions and decoded logs. The five level-structure jobs (A1, A2, B1, B2, C1) succeeded. Several author-side research jobs also succeeded, including A1 food/animal, A1 locomotion, A1 home/room nouns, A1 family relationships, A1 body parts, A2 temporal/quantifier, A2 core-sense, A2 foundational, B1 cross-publisher and C1 publisher-conflict checks.

Four concrete stale-provenance/validator failures were diagnosed and repaired on this staging branch:

- B1 foundational audit baseline failed because its packet pinned an obsolete AI Review Register blob. Updated the packet pin to current register blob `f3ab220b52af4691384f31681ddec69916f9fdd8` (commit `400d35e40c30a39ba5f6574d6f47ba13bee90809`).
- A1 article/copula/first-person audit baseline failed for the same obsolete AI-register pin; updated the auditor's frozen pin to the current register blob (commit `f45907864d7117754709ec8a544016c3f3e37079`).
- A2 comparative lexical-conflict audit conflated the packet's historical task snapshot (`2a4a098a23910ebdf56d1507fe69e5d822848477`) with the current task manifest (`b69eb17ce4bef363c774024439c2e2f928e68500`). Corrected the expected historical packet SHA while retaining the separate current-manifest pin (commit `a5b0af39e4701c3b91ee45fa96cc0dd71ddbec4d`).
- A1 education/reading/social-noun audit computed the Git blob header with a literal backslash-zero rather than a NUL byte, causing a false shortlist SHA mismatch. Corrected the hash header to use an actual zero byte (commit `82cbaeb6723fa3703da5fb81ec66a1cecf74e8dc`). Its 43 adversarial tests passed in run 46992727999; the subsequent audit step was the failing step.

The initial run also had a B1 foundational baseline failure, an A2 comparative frozen-packet failure and A1 article baseline failure; their decoded logs confirm the precise pin mismatches above. A1 education's test suite itself passed (43 tests), but the follow-on audit failed at the Git blob SHA check. These are repairs, not evidence of independent review or release approval.

Workflow reads for the repair commits showed the first consolidated push-triggered runs queued/in progress or cancelled while successive commits arrived; no post-repair successful run/log has yet been verified. In particular, do not treat the repairs as CI-passed until a completed run checks these jobs against the repaired tree. The research packet and review task state remain unsigned/pending; no shortlist rows or approval flags were changed.

Current AI-register accounting remains 105 AI assessments (A1 20, A2 15, B1 20, B2 10, C1 40), all HOLD; 895 pending; AI PASS 0. Independent checks and approvals remain 0/1,000. The five structural jobs passed in run 46992727999, but that run overall failed and is not a release pass.


## 3 December 2026 — latest CI failure investigation and provenance repairs

Inspected push run [47021651671](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47021651671) on branch commit `3829fe40ea9618b32ffc4bcd926a4a976b4faeff`. The five parallel structural jobs (A1, A2, B1, B2, C1) all completed SUCCESS. Research-integrity jobs also passed for A2 exact-sense, A2 contextual nouns, A2 core-sense, A2 lexical-conflict, A2 cross-publisher, A2 verb/noun POS, A2 foundational noun/polysemy, B1 foundational, B1 early/next tranche, C1 second-pass and C1 publisher-conflict, A1 food/animal, A1 school/study, A1 body-parts, A1 family, A1 common verbs and B2 core/second/third/publisher-conflict.

Three jobs failed and their decoded logs were inspected:

1. Shared source-register/C1 provenance job `143965030686`: A1 school/study Markdown note lacked explicit non-independent-signoff wording and a 40-character provenance SHA. Repaired the note with an explicit author-side/non-signoff boundary and the frozen shortlist SHA. Commit `d7464c58ea2fbf4307d4d4930b0e7c86dec8cc42`.
2. A1 articles/copula/first-person job `143965030843`: baseline fixture exposed stale frozen task and AI-register hashes in its research packet. Updated only the packet's read-only provenance pointers to the current frozen review-task SHA `b69eb17ce4bef363c774024439c2e2f928e68500` and the observed AI-register blob SHA `f3ab220b52af4691384f31681ddec69916f9fdd8`. Commit `6c418436ed02c17e3eab63278ea06e2d7345898d`.
3. A2 noun/function-word job `143965030921`: one of 54 adversarial tests failed because its packet's review-task pointer still named the superseded `2a4a098a23910ebdf56d1507fe69e5d822848477`. Updated the packet pointer to the frozen task SHA and refreshed the auditor's expected packet blob pin to `82a1d6724f6ef7a1cbbda33ac48001579139fae8`. Packet commit `a5101c996515472626ed8de392c944063a1dd6d5`; auditor commit `400e64a147fdcb24eccc230e0a3bbf11576987a7`.

The repairs update author-side provenance only. They do not alter the canonical shortlist, independent-review task manifest, reviewer fields, approval flags or CEFR placements. The run's overall conclusion was FAILURE; repaired changes require a fresh completed Actions run before any PASS claim. The branch head at the start of this investigation was `3829fe40ea9618b32ffc4bcd926a4a976b4faeff`; the repair commits above are staging-only.

No independent human review, real George/Emma listening, physical iPhone Safari review, final-manifest mobile/browser regression, measured Pages capacity, production-preservation receipts or production deployment is evidenced by this run. All 1,000 entries remain on editorial hold; independent approvals remain zero.


## Additional substantive A2 degree-adverb and quantifier research — 3 December 2026

A four-record author-side exact-sense packet covers the existing A2 shortlist entries **almost, enough, quite, rather**:

- `draft/CEFR-1000-EVIDENCE-2026-12-03-A2-DEGREE-ADVERBS-QUANTIFIER-TRIAGE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-03-A2-DEGREE-ADVERBS-QUANTIFIER-TRIAGE.md`

The official Oxford 3000 PDF was opened and exact headword/POS line locations recorded: **almost** A2 adverb (line 90), **enough** A1 determiner/pronoun/adverb (line 916), **quite** A1 adverb (line 2145), **rather** A2 adverb (line 2162). These are Oxford list labels, not exact-sense CEFR certification. Cambridge search-index evidence for **quite** labels the selected “a little or a lot but not completely” sense A2 and a separate “completely” sense B1. Cambridge Grammar Today explains how *quite* varies with gradable/non-gradable complements. Direct Cambridge entry-page access was not confirmed for this tranche; no unsupported Cambridge level was inferred for *almost*, *enough* or *rather*.

The most important unresolved conflict is **enough**: the provisional A2 determiner sense (“as much or as many as needed”) is listed by Oxford at A1. **Quite** also has a publisher-list A1/A2 discrepancy, but Cambridge's selected partial-degree sense is A2 while its separate complete-degree sense is B1. **Almost** and **rather** receive Oxford A2 headword/POS support only. English examples are grammatically sound in context; Myanmar nuance notes are author-side observations only and need fluent review.

The packet retains publisher URLs, observation date 2026-12-03, exact task IDs, frozen bilingual/example snapshots and explicit evidence limitations. No historical WordNet lineage or exhaustive named-entity screening is claimed. The shortlist and review-task manifest were not edited; all four tasks remain pending, with no reviewer identity, signature or approval.

New safeguards:
- `scripts/qa/audit_cefr1000_a2_degree_adverbs_quantifier.py`
- `tests/test_cefr1000_a2_degree_adverbs_quantifier.py` — 10 adversarial checks
- Parallel `a2-degree-adverbs-quantifier-research-integrity` job added to `.github/workflows/cefr-1000-release-readiness.yml`, included in the final gate dependencies and push path filters.

The auditor pins the actual Git blob SHAs of the frozen shortlist and review-task files, checks each of the four entry snapshots and task IDs, requires all independent review dimensions to remain pending, and rejects reviewer/signature/approval fabrication. Its Git blob SHA separator was corrected to the required NUL byte before workflow integration. The new tests and auditor are **not claimed as passed** until a real Actions run completes and its job logs are checked.

## Current verified inventory and release blockers — 3 December 2026

| Level | Written shortlist | Independently checked | Independently approved |
|---|---:|---:|---:|
| A1 | 200 | 0 | 0 |
| A2 | 200 | 0 | 0 |
| B1 | 200 | 0 | 0 |
| B2 | 200 | 0 | 0 |
| C1 | 200 | 0 | 0 |
| **Total** | **1,000** | **0** | **0** |

The prior report snapshot lists 105 AI-reviewed records, all HOLD, 895 pending and AI PASS 0; AI assessments are author-side and do not count as independent checks. The frozen shortlist blob remains `475e68ae17ab97bd937e73e5ce4794e0dcd76551`; the frozen review-task blob remains `b69eb17ce4bef363c774024439c2e2f928e68500`.

Release remains blocked by missing independent human signoffs, final George/Emma audio generation and real listening receipts, final-manifest browser/mobile regression, physical iPhone Safari evidence, measured GitHub Pages hosting capacity, formal production-asset preservation receipts, and confirmed production deployment. No merge, publication, main-branch change or deployment is authorized before every required gate is genuinely evidenced.


## A2 exact-sense research tranche — 3 December 2026

Added author-side publisher evidence for two existing A2 shortlist entries in [the JSON packet](CEFR-1000-EVIDENCE-2026-12-03-A2-FOLLOW-FILM-EXACT-SENSE-TRIAGE.json) and [editorial notes](CEFR-1000-EVIDENCE-2026-12-03-A2-FOLLOW-FILM-EXACT-SENSE-TRIAGE.md). Cambridge Learner's Dictionary explicitly supports the selected GO sense of **follow** at A2. The selected movie/story noun sense of **film** is explicitly A1 in Cambridge Learner's Dictionary, creating an unresolved A2 shortlist placement conflict; the Cambridge A2 Key headword list is not treated as exact-sense certification. Oxford extracts support lexical meanings but supplied no CEFR label in the observed material. Source observations dated 2026-12-03. No shortlist or review-task changes and no approval flags were set. The new evidence files are included in the release-readiness workflow path triggers.

This research does not count as independent review. Both rows remain on editorial hold; the film level conflict requires independent adjudication. WordNet historical provenance, exhaustive named-entity screening and independent Myanmar/example review remain open.


## Additional B1 exact-sense research — 3 December 2026

A source-triangulated author-side packet was added for **avoid** (task `CEFR1000-B1-0469`). Cambridge Learner's and standard English Dictionary entries distinguish a B1 *stay away* sense from B2 *prevent* and B2 `avoid + -ing`; Cambridge Essential British English groups the senses more broadly under B1. The current shortlist definition merges the B1 and B2 meanings. The research recommends narrowing the B1 sense and using a place-focused example, while preserving the source-granularity conflict for independent adjudication. No Oxford exact-sense level was retrieved. Myanmar wording remains a proposal only.

Files: `draft/CEFR-1000-EVIDENCE-2026-12-03-B1-AVOID-EXACT-SENSE-TRIAGE.json` and `.md`. The packet records four official publisher/reference URLs, observation date 2026-12-03, source access type, limitations and frozen input SHAs. Workflow path filters include both packet files. The frozen shortlist and review-task manifest were not changed; all review fields and approval flags remain pending/false.

The current branch inventory remains A1–C1 written 200 each (1,000 total), independently checked 0 and independently approved 0. This author-side source packet does not change those counts. CI for this new integration must be verified from the actual Actions run and job logs before claiming success.


## Additional C1 publisher-level conflict research — 3 December 2026

Added author-side research for two existing C1 shortlist tasks in:
- `draft/CEFR-1000-EVIDENCE-2026-12-03-C1-SIGNATURE-SUBSEQUENTLY-PUBLISHER-TRIAGE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-03-C1-SIGNATURE-SUBSEQUENTLY-PUBLISHER-TRIAGE.md`

The official Oxford 5000 by CEFR level PDF search extract places **signature** (noun) and **subsequently** (adverb) in its B2 section, conflicting with their provisional C1 shortlist placements. This is headword/POS-level list evidence, not exact-sense CEFR certification; the PDF page was not visually inspected in this run. The conflict is recorded for independent adjudication, with no automatic level change. The notes also flag Myanmar nuance for *signature* (handwritten mark versus act of signing) and the formal connective register of *subsequently*. Current examples are grammatical; this is not independent example approval.

Source URL: https://www.oxfordlearnersdictionaries.co.uk/external/pdf/wordlists/oxford-3000-5000/American_Oxford_5000_by_CEFR_level.pdf (Oxford University Press; observed 2026-12-03; search extract, page 3). Oxford's word-list overview: https://www.oxfordlearnersdictionaries.com/us/about/wordlists/oxford3000-5000.html. Cambridge exact-sense evidence was not obtained for these two entries in this tranche. Historical WordNet provenance and exhaustive named-entity screening remain unresolved.

Task IDs: `CEFR1000-C1-0804` (*signature*) and `CEFR1000-C1-0838` (*subsequently*). The frozen shortlist blob `475e68ae17ab97bd937e73e5ce4794e0dcd76551` and frozen review-task blob `b69eb17ce4bef363c774024439c2e2f928e68500` were read-only inputs and remain unchanged. Both tasks remain pending; no reviewer, signature or approval was added. Workflow path filters now include both research files (workflow commit `8b0681dcadaed7e731380ef9dafc17bf8c51b4b5`).

CI for this new integration must be checked from the actual Actions run and job logs before any PASS claim.


## Additional C1 unlabelled-entry and explicit C2 conflict research — 3 December 2026

Added six author-side records for inadvertent, obfuscate, perpetuate, superfluous, salience and alacrity in the new JSON/Markdown packet. Cambridge explicitly labels superfluous C2, directly conflicting with provisional C1. For the other five, definitions were found but no CEFR badge was visible in the captured results; they are recorded as CEFR NOT OBSERVED, not assumed C1. The B2 label for accidental is not transferred to inadvertent merely because Cambridge lists it as a synonym. The packet also flags unsupported cheerful nuance in alacrity, possible overstatement of intentional concealment for obfuscate, added duration in perpetuate, and added prominence nuance in salience.

Sources and access provenance are dated 2026-12-03 in the packet. Cambridge help explains CEFR badge scope. Task IDs CEFR1000-C1-0988, -0991, -0992, -0994, -0995 and -1000 remain pending. Frozen shortlist and review-task blob SHAs remain unchanged. No WordNet lineage or exhaustive named-entity review is claimed. The packet paths were added to the staging workflow push filters. CI must be checked from a completed Actions run and actual logs before any PASS claim.

## Additional C1 common-word exact-sense research — 3 December 2026

A four-record Cambridge source packet was added for trigger, racism, tribute and conversion. Cambridge's selected trigger verb sense is C1 and broadly aligns with the shortlist. Racism is B2 in both learner and main dictionary extracts. Tribute is C2 in the main dictionary; its learner entry is unlabelled. Conversion is C2 in the main dictionary; its learner entry is unlabelled. These publisher-specific observations challenge three provisional C1 placements; they do not establish universal CEFR truth.

Research files: `draft/CEFR-1000-EVIDENCE-2026-12-03-C1-COMMON-WORD-EXACT-SENSE-TRIAGE.json` and `.md`. Observation date 2026-12-03. Official Cambridge search extracts only; direct page access not confirmed; Oxford corroboration not performed. Myanmar glosses and examples received author-side triage only. WordNet lineage remains unrecovered; named-entity/homonym screening is not exhaustive.

New fail-closed integrity files: `scripts/qa/audit_cefr1000_c1_common_word_exact_sense.py` and `tests/test_cefr1000_c1_common_word_exact_sense.py`. The parallel workflow job validates frozen manifest/task binding and rejects any review/approval promotion. Its result must be verified from a completed Actions run and logs before claiming CI success. All four remain on editorial hold.

## Additional B1 source-backed conflict research — improve (3 December 2026)

A one-record research packet was added for task `CEFR1000-B1-0536`. The frozen B1 shortlist definition (“To become better or make something better”) closely matches the broad verb sense in both Cambridge Dictionary and Cambridge Learner's Dictionary, each explicitly labelled **A2**. This is a substantive B1/A2 placement conflict. No level was changed; the item remains on editorial hold pending independent adjudication and an exact Oxford list lookup.

The packet also flags a valency/translation mismatch: the current Myanmar gloss `တိုးတက်ကောင်းမွန်စေသည်` expresses the transitive/causative frame but not intransitive “become better”. A two-frame Myanmar proposal and an original workplace example are recorded for fluent independent review. Oxford's CEFR explanation cautions that CEFR grades language skills rather than individual words; aligned publisher lists are guidance, not universal certification.

- JSON: `draft/CEFR-1000-EVIDENCE-2026-12-03-B1-IMPROVE-A2-LEVEL-CONFLICT-TRIAGE.json`
- Notes: `draft/CEFR-1000-EVIDENCE-2026-12-03-B1-IMPROVE-A2-LEVEL-CONFLICT-TRIAGE.md`
- Auditor: `scripts/qa/audit_cefr1000_b1_improve_a2_level_conflict.py`
- Tests: `tests/test_cefr1000_b1_improve_a2_level_conflict.py`

The auditor pins the frozen shortlist/task blob SHAs and the exact task/entry snapshots, verifies Cambridge A2 labels, and rejects any altered approval/hold state. Workflow path filters include all four new files. This is author-side evidence, not independent review. WordNet provenance and exhaustive named-entity screening remain unverified.

## CI recheck and stale research-auditor pins — 3 December 2026

The current branch head at this update is `ee4c97372083dc38172b2b05f95c321aa84bdbda`.

- [Staging structural QA run 47084491161](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47084491161) completed **successfully** on that exact commit. All 15 jobs concluded success, including five level-specific structural jobs (A1, A2, B1, B2, C1), five Node cross-level structural jobs, the whole-manifest/corruption checks, the unverified-release denial assertion, audio-evidence adversarial checks, and the C1 invasion/terrorism author-side source audit. This establishes staging structural integrity for that workflow only; it does not establish editorial approval or release readiness.
- [Separate broad adversarial-regression run 47084491011](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47084491011) failed on the same commit. Its A1/A2/B1/B2/C1 adversarial jobs each ran the full test discovery (1,581 tests) and reported 10 failures plus 1 error. The retrieved logs show a common root cause: multiple older author-side research packet auditors still pin an earlier review-task blob SHA, while the current review-task file has blob SHA `b69eb17ce4bef363c774024439c2e2f928e68500`. Affected test modules include A1 articles/copula/first-person, A2 comparative lexical conflicts and degree-adverbs/quantifier, and several C1 publisher-triage packets (Cambridge 0801–0810, morphology, civilian/coalition/controversial, consistently/naval/popularity, four unlabelled, naval/treasury, spy/sacred/legendary). The source task file itself remains frozen at the stated SHA; no task status or reviewer fields were changed in this run. These stale packet bindings need a coordinated, provenance-preserving refresh and retest; the broad adversarial suite is **not passing**.
- [Independent-evidence denial run 47084490734](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47084490734) also completed successfully. It verifies that authenticated independent evidence is still absent; it is not an approval result.

Current source files were re-read from the named staging branch: shortlist blob SHA `475e68ae17ab97bd937e73e5ce4794e0dcd76551`, review-task blob SHA `b69eb17ce4bef363c774024439c2e2f928e68500`. Both contain exactly 1,000 records/tasks with 200 per level. The review tasks remain pending, reviewer assignments and signatures are unset, and approvals remain zero. All shortlist entries retain editorial hold. The previous report inventory remains author-side only: 105 AI assessments on HOLD, 895 AI assessments pending, 0 AI PASS, 0 independent checks and 0 approvals.

No attempt was made to bypass the stale auditor failures by weakening SHA checks, deleting tests, or altering approval state. Main remains untouched; no merge, publication or deployment occurred.


## A1 school place-sense evidence resolution — 3 December 2026

A dated addendum resolves the exact-sense uncertainty recorded in the earlier A1 school/study packet for task `CEFR1000-A1-0027`. Fresh Cambridge publisher search extracts explicitly label the shortlist's countable institution/place sense A1: Cambridge Learner's Dictionary (PLACE), Cambridge Essential British English, and Cambridge English Dictionary (A1 [C or U]). Oxford 3000 also lists school noun A1 (previously recorded extracted line 2356; headword/POS corroboration only). Cambridge observations were captured on 2026-12-03; direct page inspection is not claimed.

The addendum distinguishes the institution/place sense from uncountable schooling/activities (A1), school-time during a day (A2), and specialist-subject schools (A2). Myanmar `ကျောင်း` is a natural concise equivalent for the selected institution sense. “Our school is near my home.” is grammatical and selects a particular institution. Fluent Myanmar and example signoff remain pending.

- JSON: `draft/CEFR-1000-EVIDENCE-2026-12-03-A1-SCHOOL-PLACE-SENSE-RESOLUTION.json`
- Notes: `draft/CEFR-1000-EVIDENCE-2026-12-03-A1-SCHOOL-PLACE-SENSE-RESOLUTION.md`
- Workflow path filters include both files (workflow update below).

This is author-side source evidence only. The frozen shortlist/task SHAs remain `475e68ae17ab97bd937e73e5ce4794e0dcd76551` and `b69eb17ce4bef363c774024439c2e2f928e68500`. No review status, reviewer identity, approval, level, or editorial hold was changed. Historical WordNet provenance and exhaustive named-entity screening remain unperformed.


## 3 December 2026 — current-run failure analysis and provenance repairs

The current branch snapshot at the start of this run was `e59c06fe2a49bed194aa18c060bd0cd26c7fbe23`. Actions run [47106015553](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47106015553) completed with **failure**. Actual job logs were inspected.

Observed failures:
- A2 comparative lexical-conflict research integrity: the audit/test pinned obsolete review-task blob `2a4a098a23910ebdf56d1507fe69e5d822848477`; the actual frozen review-task blob is `b69eb17ce4bef363c774024439c2e2f928e68500`.
- A2 degree-adverb/quantifier research integrity: a case-sensitive test incorrectly rejected the existing `Author-side` scope note. Test corrected to case-fold before checking.
- A1 articles/copula/first-person research integrity: the packet/audit frozen input map retained the obsolete review-task SHA; both were rebound to the current frozen task blob.
- Shared source register and C1 provenance integrity: nine documentary provenance errors across five 3-Dec evidence notes (missing machine-recognisable observation-date/non-independence wording, source URL, or SHA markers).

Repairs committed to this staging branch:
- `83c074b8342522f351c263796d36ad952f322279` — A2 degree test case-insensitive scope assertion.
- `c2c90a58d572650ac364cff4f2e70dee76f50a20` — A2 degree note provenance/source links.
- `6443dee19a8a62b5e21ed1c74f842c23c22e19b2` — B1 avoid note provenance.
- `fe1f8db963da06ad2b915d69bbb22319dab20955` — B1 improve note provenance.
- `43484614bfbcc472bd1ffaa220886866d93ec2da` — C1 common-word note provenance.
- `05aad88328283550866d8a641d0f793d2c8c63d6` — C1 unlabelled/C2-risk note source URLs and provenance.
- `6973efc655b61a0ebd2001fb79c54551d960b4a5` — A2 comparative packet rebound to frozen review-task SHA.
- `5e561ce67427f11b6fcfd383398647fa0d6d146f` — A2 comparative audit pins repaired.
- `ae5a1c05b9926d1f2e9aae245d1d4f7d7435edea` — A1 article packet rebound to frozen review-task SHA.
- `bd1bf4e3753bb3a1a37edbfc147be14435895ff3` — A1 article audit frozen task pin repaired.

These are provenance/test repairs only. No shortlist content, review-task status, reviewer identity, independent review dimension, editorial hold or approval was changed. The repaired commits' matching push-event workflow runs have not yet been returned by the available commit-run lookup; therefore **all repairs remain CI NOT VERIFIED** until actual run IDs, job conclusions and logs are obtained.

The 47106015553 logs showed the five-level structural jobs passing their count/uniqueness/task-link checks where completed. Several research-integrity jobs passed, while the A1/A2 failures above and shared source-register validation blocked the run. A successful structural job does not clear the broader research regression or release gate.

## Current release boundary

The canonical shortlist and review-task files remain frozen at:
- Shortlist blob SHA: `475e68ae17ab97bd937e73e5ce4794e0dcd76551`
- Review-task blob SHA: `b69eb17ce4bef363c774024439c2e2f928e68500`

Counts remain A1 200, A2 200, B1 200, B2 200, C1 200; all 1,000 provisional entries remain on editorial hold; independent checks completed 0; independent approvals 0. No AI or author-side research is counted as independent review.

Remaining blockers: historical WordNet lineage recovery and exhaustive named-entity screening; genuine independent English/Myanmar/example/CEFR signoff; complete final-shortlist George/Emma audio plus real listening receipts; final-manifest browser/mobile regression; physical iPhone Safari review; measured Pages build/artifact/bandwidth headroom; formal preservation hashes for the 54 lessons, separate IELTS 1,000-word bank and established production audio; and confirmed production deployment.

No merge, main-branch change, publication or production deployment occurred. This report remains staging-only and fail-closed.


## 3 December 2026 — A1 little adjective exact-sense tranche and C1 stale-pin repair

A dated A1 research packet was added for `little` (adjective, SMALL), task `CEFR1000-A1-0061`:

- `draft/CEFR-1000-EVIDENCE-2026-12-03-A1-LITTLE-ADJECTIVE-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-03-A1-LITTLE-ADJECTIVE-EXACT-SENSE.md`

Cambridge Learner's Dictionary and Cambridge Dictionary search-index extracts both label the selected adjective SMALL sense A1. Cambridge Grammar Today separately explains the adjective/quantifier distinction. The Cambridge page observations are dated 2026-12-03; direct page inspection is not claimed. Cambridge's separate quantifier/pronoun B1 uses and adverbial A2/B2/C1 uses (including publisher differences) are explicitly separated from the A1 adjective sense.

The current Myanmar gloss `သေးငယ်သော၊ နည်းသော` may over-broaden the size sense; `သေးငယ်သော` is more precise for the existing example “I have a little dog.” This is an author-side suggestion only. A possible alternative example and Myanmar translation are recorded but not applied to the frozen shortlist. Fluent Myanmar, originality and example suitability signoff remain pending.

The frozen shortlist/task blob pins remain `475e68ae17ab97bd937e73e5ce4794e0dcd76551` and `b69eb17ce4bef363c774024439c2e2f928e68500`. No shortlist/task content or review status changed. WordNet lineage is not recovered; named-entity screening is not exhaustive; no independent review or universal CEFR certification is claimed.

New fail-closed author-side safeguards:
- `scripts/qa/audit_cefr1000_a1_little_adjective.py`
- `tests/test_cefr1000_a1_little_adjective.py` (10 adversarial test methods)
- Parallel workflow job `a1-little-adjective-exact-sense-research-integrity` added to `.github/workflows/cefr-1000-release-readiness.yml`.

### C1 provenance failure repair

Run [47117933937](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47117933937) on branch head `cce1daef17d21e7dafd05adbd29395f1239325e8` completed with failure. Actual job records show 29 jobs successful and one failed: “Shared source register and C1 provenance integrity”. Its source-note date/URL validation and A1 yes/no tests passed; step 6, “Run all C1 author-side provenance audits”, failed; subsequent C1 test/audit steps were skipped.

Nine C1 audit scripts contained the obsolete review-task SHA `2a4a098a23910ebdf56d1507fe69e5d822848477`. Those stale pins were rebound to the frozen task blob SHA `b69eb17ce4bef363c774024439c2e2f928e68500` without changing research data or review decisions:
- `f281562d2b1442a26cd9e7d432f04afe57f7313e`
- `b478d0e14af037337b2e42deb66df6769d139922`
- `8448e89ccbad368ea7ccabc59a812d56d833a6c1`
- `6107cc669b480d7a489fbaa2f911710240de04da`
- `426d260b8dfe6647cf75d05ade4b751608f15f78`
- `9914d7b6b9d0c7d9a082fa9ff60abe0bfcf66ae3`
- `9bbf64120515fbcc1e79a21218ce2069b2bf7e07`
- `75d31362f3f5b6349a65fcafc2d9ff14d5a7d39f`
- `44146278d0a88cfc4891c55c9b1078c7d5d4c5e4`

The repair and new A1 job require a fresh push-event Actions run; its final job conclusions and logs are not yet available. No test pass is claimed for these new commits.

### Current inventory remains unchanged

| Level | Written | AI reviewed | AI HOLD | AI PASS | Independently checked | Independently approved |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 20 | 20 | 0 | 0 | 0 |
| A2 | 200 | 15 | 15 | 0 | 0 | 0 |
| B1 | 200 | 20 | 20 | 0 | 0 | 0 |
| B2 | 200 | 10 | 10 | 0 | 0 | 0 |
| C1 | 200 | 40 | 40 | 0 | 0 | 0 |
| **Total** | **1,000** | **105** | **105** | **0** | **0** | **0** |

895 remain pending AI review. All 1,000 remain on editorial hold. No merge, main-branch change, publication or deployment occurred. Release remains staging-only.


## 2026-12-03 staging automation verification (run 11)

Branch head at start of this verification: `b0441708750dc8503388e8923b191794988c2593`. Workflow run [47126332148](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47126332148) completed with conclusion **failure**. The 30 jobs returned on the first page were successful; the complete 42-job listing identified three failed jobs:

- Shared source register/C1 provenance job `144326662613`: C1 publisher-level conflict audit failed for task `CEFR1000-C1-0815` because its task source pointers did not match the dated packet context. Other preceding C1 audits and the 34 source-register tests passed.
- A1 little adjective job `144326662716`: 9 of 10 tests passed; one test errored because it expected conflict keys `sense` and `observation`, while the packet schema uses `form` and `level`. This was a test/schema mismatch, not evidence supporting an editorial change.
- Final release gate `144328169174`: correctly failed closed. It reported no independent review roster/signoffs, no real George/Emma listening signoff for 2,000 clips per voice, no browser/mobile run evidence, no physical iPhone Safari attestation, no measured GitHub Pages hosting evidence, no confirmed production deployment, and incomplete preservation receipts for the 54 lessons, IELTS bank and existing production audio. These are genuine blockers, not failures to suppress.

A narrow test-only repair was committed on the same staging branch: `55ee42d92603c4cfa34475a03635e60bae58e043`. It changes the A1 little test to assert against the actual `form`/`level` schema. No shortlist, review task, approval, editorial hold, production asset, or main-branch file was changed. A matching push workflow run was not yet returned by the GitHub API at report time; the repair is therefore **not yet CI-verified**. The C1 task-source mismatch remains unresolved.

Current editorial inventory remains: A1 200 written / 0 independently checked / 0 approved; A2 200 / 0 / 0; B1 200 / 0 / 0; B2 200 / 0 / 0; C1 200 / 0 / 0. The author-side AI register remains 105 HOLD, 0 PASS, 895 pending. All 1,000 remain on editorial hold. No independent approval is inferred from source research or passing author-side checks.

Release state remains `STAGING_HOLD_NOT_RELEASE_READY`. No merge, publication, main-branch modification, or production deployment was performed.


## 2026-12-04 — C1 neutral exact-sense publisher discrepancy

Added a dated author-side evidence packet for task `CEFR1000-C1-0815`:

- `draft/CEFR-1000-EVIDENCE-2026-12-04-C1-NEUTRAL-EXACT-SENSE-TRIAGE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-04-C1-NEUTRAL-EXACT-SENSE-TRIAGE.md`

Cambridge's retrieved dictionary content explicitly labels the **NO OPINION** adjective sense of `neutral` C1; this matches the frozen definition “Not supporting either side in a disagreement” and the example “The mediator remained neutral during the talks.” Oxford's searchable wordlist returns `neutral adjective` at A2, but the captured extract does not identify which adjective sense receives that label. This is documented as a publisher/headword-level discrepancy requiring Oxford sense-level verification, not as a proven exact-sense conflict. Oxford's CEFR explanation is also recorded to prevent treating list labels as universal word certification.

Myanmar `ဘက်မလိုက်သော` is a concise, plausible equivalent for the selected impartiality sense. Example grammar is sound (`remain + adjective complement`). Both remain proposals pending independent review. Other colour, chemistry, physics, electrical and vehicle-gear senses are explicitly excluded from this record.

Sources were observed 2026-12-04; retrieval refs and URLs are preserved in the packet. Cambridge direct manual page inspection is not claimed. Frozen shortlist/task blobs remain `475e68ae17ab97bd937e73e5ce4794e0dcd76551` and `b69eb17ce4bef363c774024439c2e2f928e68500`. No shortlist or review-task state changed; no approval was added. WordNet lineage and exhaustive named-entity/homonym screening remain incomplete.

The two packet paths were added to the staging workflow push filters. The new research integration is not CI-verified until a completed matching Actions run and logs are inspected.

## 2026-12-04 — latest run 47136241388 verification

Run [47136241388](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47136241388) on branch commit `69ea40b6d663f10e23fbd2428f4c74d1f9513313` completed with failure. The full 42-job API listing (not just the first page) shows 40 successful jobs and two failures:

- Shared source register/C1 provenance job `144359019040`: step 6, “Run all C1 author-side provenance audits”, failed. The A1 little adjective job passed (10/10); all five level-specific structural jobs and whole-manifest structural checks passed.
- Human evidence and production release gate `144359641930`: correctly failed closed because independent review and production/device/audio evidence are not complete.

The earlier run 47126332148 had a different A1 test/schema mismatch, repaired in `55ee42d92603c4cfa34475a03635e60bae58e043`; the current run confirms that A1 repair now passes. The remaining C1 shared-audit failure requires its exact step log before a safe targeted repair; it has not been guessed or bypassed. The final release gate remains a genuine blocker, not a test to suppress.


## Substantive C1 research added — 4 December 2026

A dated exact-sense packet was added for **alacrity** (task `CEFR1000-C1-1000`):

- `draft/CEFR-1000-EVIDENCE-2026-12-04-C1-ALACRITY-EXACT-SENSE-TRIAGE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-04-C1-ALACRITY-EXACT-SENSE-TRIAGE.md`

Cambridge Learner's Dictionary defines the selected sense as doing something in a “very quick and willing way”; Cambridge Dictionary gives “speed and eagerness” and marks the noun formal. Neither retrieved entry displays a CEFR label. Thus the selected sense is supported, but **C1 placement remains unsubstantiated by this evidence**; formality/rarity is not treated as CEFR proof. Retrieved Cambridge results were search-index extracts, not claimed direct page inspection. Oxford's CEFR explanation explicitly says CEFR grades language skills, not individual vocabulary items, while its aligned lists provide learner guidance.

Editorial triage: the current English definition's “cheerful” is not supported by the retrieved Cambridge definitions. Proposed wording is “A strong willingness to do something quickly and eagerly.” The Myanmar gloss's “ပျော်ရွှင်စွာ” may add an unsupported happy nuance; a more focused Myanmar proposal is “တစ်စုံတစ်ရာကို စိတ်ပါလက်ပါ၊ လျင်မြန်စွာ လုပ်ဆောင်လိုသည့် စိတ်အားထက်သန်မှု”. Fluent Myanmar review remains pending. The existing example is grammatical; a more concrete alternative is recorded in the packet as a proposal only.

No shortlist, review-task, reviewer, approval or editorial-hold fields were changed. Historical WordNet lineage, exhaustive named-entity screening, cross-level adjudication and all independent signoffs remain outstanding. This is author-side research only, not an independent check.


## Additional C1 exact-sense research — affable (4 December 2026)

A dated author-side packet was added for task `CEFR1000-C1-0999`:

- `draft/CEFR-1000-EVIDENCE-2026-12-04-C1-AFFABLE-EXACT-SENSE-TRIAGE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-04-C1-AFFABLE-EXACT-SENSE-TRIAGE.md`
- `draft/CEFR-1000-EVIDENCE-2026-12-04-C1-AFFABLE-AUDIT-CONTRACT.json`

Cambridge Learner's Dictionary and Cambridge Dictionary search extracts support the selected meaning (“pleasant and friendly” / “friendly and easy to talk to”) but show no CEFR label in the retrieved extracts. Oxford Advanced Learner's Dictionary search extract shows a **C2 Personal qualities topic marker**, creating a material conflict with the provisional C1 placement. This is a conflict lead, not proof of a universal C2 word-level assignment. Cambridge's label guide explains its A1–C2 symbols; Oxford's CEFR page explains that CEFR grades language skills and its wordlists are aligned as learner guidance.

Editorially, the current English definition is broadly sound; “friendly and easy to talk to” tracks Cambridge more closely. The Myanmar gloss appears plausible but still needs fluent independent review. The example's “remain + adjective complement” is grammatical; “with new staff” is grammatical, though a more direct alternative was proposed in the packet. Historical WordNet lineage remains unrecovered and exhaustive named-entity/homonym screening was not performed.

The task received five source URLs and observation date 2026-12-04. All review dimensions remain PENDING, reviewer identity/signature remain null, approval remains false, and the shortlist entry remains on editorial hold. This is not independent verification.


## 2026-12-04 — C1 copyright exact-sense and Oxford level discrepancy

Added a dated author-side evidence packet for task `CEFR1000-C1-0808`:

- `draft/CEFR-1000-EVIDENCE-2026-12-04-C1-COPYRIGHT-EXACT-SENSE-TRIAGE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-04-C1-COPYRIGHT-EXACT-SENSE-TRIAGE.md`

Cambridge Learner's Dictionary and Cambridge Dictionary search extracts support the selected legal noun sense, but the captured entries do not display a CEFR label. Oxford evidence is internally inconsistent: the Oxford Advanced Learner's Dictionary entry shows a Law and justice C1 topic marker but attributes the headword to Oxford 5000 B2; a separate Oxford 3000/5000 searchable-wordlist extract shows copyright noun C1. The topic marker is not a CEFR label. This discrepancy is recorded as unresolved; the provisional C1 assignment is not independently or conclusively substantiated by this packet.

Editorial findings: the frozen English definition is broadly sound; `မူပိုင်ခွင့်` is a concise Myanmar equivalent, subject to fluent legal-register review. The current example is grammatical; “The publisher owns the copyright in the illustrations.” is recorded as a formal collocation alternative only. No frozen shortlist wording was changed.

Sources observed 2026-12-04; URLs, access modes and exact label scope are preserved in the JSON. Historical WordNet lineage and exhaustive named-entity/homonym screening remain unperformed. No reviewer, signature, approval or editorial-hold field was changed. This is author-side research only.

Commits on the designated staging branch:
- Research JSON: `90f1a4c6b9992707992ad75c79e062b5a7bc95e2`
- Editorial notes: `b74a00c6acc41d0ee6b573fc7016eab4d46883d7`
- Workflow path-filter integration: `b823494160e3f9c72032ddfe61620d3e58319905`

A matching completed push-event Actions run for the new evidence integration has not yet been verified. No CI pass is claimed for these additions.


## 2026-12-04 — C1 implement B2 publisher-level conflict

Added a dated author-side packet for task `CEFR1000-C1-0856`:

- `draft/CEFR-1000-EVIDENCE-2026-12-04-C1-IMPLEMENT-B2-LEVEL-CONFLICT.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-04-C1-IMPLEMENT-B2-LEVEL-CONFLICT.md`

Cambridge Dictionary labels the selected transitive plan/system sense B2. Oxford's Oxford 5000 by CEFR level and searchable wordlist also list `implement v.` as B2. The frozen shortlist currently places this verb at C1. This is a clear publisher-supported cross-level discrepancy; the frozen record is not silently relevelled and remains on editorial hold. Oxford's lists are learner guidance, not universal certification of every contextual sense.

Editorial triage: the existing English definition is suitable; `လက်တွေ့အကောင်အထည်ဖော်သည်` is a natural formal Myanmar equivalent, pending fluent review. The original example uses grammatical `will + base verb + direct object` and a conventional `implement a procedure` collocation. A fresh example proposal is included in the packet. Historical WordNet lineage and exhaustive named-entity screening remain unperformed.

Added author-side safeguards:
- `scripts/qa/audit_cefr1000_c1_implement_b2_conflict.py`
- `tests/test_cefr1000_c1_implement_b2_conflict.py` (14 adversarial assertions)
- Parallel `c1-implement-b2-level-conflict-research-integrity` workflow job.

The audit pins the frozen shortlist and review-task blob SHAs, task ID, exact bilingual/example snapshot and pending/no-approval boundaries. No shortlist, review, reviewer, approval or editorial-hold field was changed. This is not independent review. The new Actions run and logs must be checked before claiming CI success.


### C1 implement packet integration and verification boundary — 4 December 2026

The `implement` B2 discrepancy packet was committed on the staging branch:
- JSON: `5e888a61dd80a215c7e5dbe38cda323fcf20132b`
- Markdown: `561397abd34c256730437294407d071bdc4d6bbd`
- Audit: `18511d42fc2ae6bc031040af19766be25486abb6`, corrected Git blob NUL-byte handling in `79903d3eb6603a9419a629b4244fc0ef4e0a8707`, final audit commit `0e27275e0af293e8aa74f934db76ed84e34ab3c2`
- Adversarial tests: `23815de1678b1e0e1c64f29b54b208ddda0e057a`
- Workflow job integration: `d5a36854ef5110fb0622b86c6bdfde03b96fad3a`

The new author-side audit checks frozen shortlist/task blob hashes, the exact C1 task and bilingual/example snapshot, all review dimensions pending, empty reviewer identity/signature and false approval. The test suite contains 14 assertions. The audit's Git blob separator was corrected after source inspection; this repair is not a test result.

No push-triggered workflow run was returned for final audit commit `0e27275e0af293e8aa74f934db76ed84e34ab3c2` at the time of this report update. CI for the new job is therefore NOT_VERIFIED; do not infer a pass. Existing run `47136241388` exposes only the first 30 job records through the available jobs read; all 30 returned records succeeded, but this does not establish the outcome of jobs beyond that page or the entire run.

Current frozen inventory remains A1 200, A2 200, B1 200, B2 200, C1 200 written; independent checks 0 at every level; approvals 0. All 1,000 remain on editorial hold. The new C1 discrepancy is additional evidence for adjudication only and does not change the frozen level allocation.


## Substantive C1 research added — racism B2 conflict (4 December 2026)

A dated exact-sense packet was added for `CEFR1000-C1-0803` (`racism`, uncountable noun):

- `draft/CEFR-1000-EVIDENCE-2026-12-04-C1-RACISM-B2-LEVEL-CONFLICT.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-04-C1-RACISM-B2-LEVEL-CONFLICT.md`

Cambridge Learner's Dictionary and Cambridge Dictionary label the selected noun senses **B2**. The official Oxford 5000 by CEFR level extract lists `racism n. B2`; the Oxford Advanced Learner's Dictionary entry also carries Social issues B2 / People in society B2 topic markers. This conflicts with the frozen C1 assignment. The shortlist was not silently relevelled.

The frozen English gloss covers unfair treatment but omits the belief/ideology component in the publisher definitions. The frozen Myanmar `လူမျိုးရေးခွဲခြားဆက်ဆံမှု` is natural for discriminatory treatment but may not express the belief component. The frozen example “The organisation runs programmes to challenge racism.” is grammatical; `challenge racism` is a natural collocation. A fuller English/Myanmar wording and an original alternative example are recorded as editorial proposals only, not approved replacements.

Source URLs and observation date 2026-12-04 are retained in the JSON. Cambridge/Oxford entry observations are publisher search extracts; direct page/PDF inspection is not claimed. Historical WordNet lineage and exhaustive named-entity/homonym screening remain unverified.

Author-side safeguards added:
- `scripts/qa/audit_cefr1000_c1_racism_b2_conflict.py`
- `tests/test_cefr1000_c1_racism_b2_conflict.py`
- Parallel `c1-racism-b2-level-conflict-research-integrity` workflow job.

The audit pins frozen shortlist/task blob hashes, task ID, bilingual/example snapshot, all pending review dimensions, empty reviewer identity/signature and false approval. It cannot write or promote approvals. The new workflow now makes the release-readiness gate depend on both the existing C1 implement audit and this racism audit.

## Verification of previous workflow failure

Push run [47195321112](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47195321112) on commit `3da41c46d9693d32b0c2e5ae45cfaeb71ef3a2d0` concluded **failure** and its Jobs API returned `total_count: 0`. No job-level logs exist for that run, so it cannot be described as a test failure or a pass. The workflow dependency list was updated to include the existing implement job and new racism job before the next run. New integration remains CI-unverified until the push-triggered run returns actual job conclusions and logs.

## Current frozen inventory — 4 December 2026

| Level | Written | AI HOLD | AI pending | Independently checked | Approved |
|---|---:|---:|---:|---:|---:|
| A1 | 200 | 20 | 180 | 0 | 0 |
| A2 | 200 | 15 | 185 | 0 | 0 |
| B1 | 200 | 20 | 180 | 0 | 0 |
| B2 | 200 | 10 | 190 | 0 | 0 |
| C1 | 200 | 40 | 160 | 0 | 0 |
| **Total** | **1,000** | **105** | **895** | **0** | **0** |

The 144 author-side source-lead tasks (A1 32, A2 15, B1 15, B2 23, C1 59) are research leads, not independent checks. All 1,000 remain on editorial hold; the 105 AI assessments remain HOLD, with AI PASS 0. The shortlist and review-task manifests remain frozen.

Release remains staging-only. Outstanding blockers include independent review/approval, completion of the remaining AI assessments, historical WordNet and named-entity screening, all 3,992 unique George/Emma MP3 files covering 4,000 voice-use slots plus real listening signoff, final browser/mobile regression, physical iPhone Safari evidence, measured GitHub Pages headroom, production preservation hashes, and confirmed production deployment.


## Follow-up integrity and CI status — 4 December 2026

The C1 racism audit was corrected to use the exact Git blob header NUL byte in its SHA-1 calculation. The audit now compares the actual frozen shortlist and review-task blob IDs, exact C1 task/snapshot, pending review dimensions, empty reviewer identity/signature and false approval. The corresponding tests cover publisher B2 labels, the English belief-component omission, Myanmar scope, example grammar, WordNet/entity limitations and no-approval state.

Final author-side audit source commit: `14f611ca93f9e480922cc21ce060a96ee5e78424`. Research packet commits: JSON `4e061a315da15b659a3699686dbcc6d8cde39ad5`; Markdown `2214e309028eb6860950727eb535984f8d76ebd4`. Test commit: `f704695ae96850a11e941d30eec9d498a46b3ef9`. Workflow integration commits: `7182035f1d930972f5ae27cc999e361392669e73` and path-filter follow-up `1a5a57935e0925a365bb411ccd84580101260aec`.

Push run [47210120873](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47210120873) on `1a5a57935e0925a365bb411ccd84580101260aec` concluded **failure**; the Jobs API returned `total_count: 0`. The earlier run [47195321112](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47195321112) also failed with zero jobs. Therefore no job logs or test conclusions are available for these runs. The new racism test/audit integration is **not CI-verified**; do not describe it as passing. A workflow-level validation/dispatch issue remains unresolved.

The release-readiness `needs` list now explicitly includes both C1 implement and C1 racism research-integrity jobs. Path filters include the racism packet, audit, tests and workflow file. The release gate remains fail-closed. No manifest, task review state, reviewer identity, approval or editorial-hold field was changed.

## C1 affable exact-sense and CEFR-risk research — 4 December 2026

Added a dated author-side packet for `CEFR1000-C1-0999` (`affable` adjective). Cambridge Learner's Dictionary and Cambridge Dictionary both support the broad sense “pleasant/friendly/easy to talk to”, but the retrieved extracts provide no explicit CEFR label. Oxford Advanced Learner's Dictionary carries a **Personal qualities C2 topic marker**; this is not a word-level C2 classification. The current C1 placement is therefore not substantiated by the collected evidence. The entry remains C1 on editorial hold pending source-backed level adjudication; no automatic releveling was performed.

Proposed English: “Friendly, pleasant, and easy to talk to.” Proposed Myanmar: “ဖော်ရွေပြီး အလွယ်တကူ စကားပြောဆိုနိုင်သော။” Original illustrative example: “The new manager was affable and made everyone feel welcome.” Its adjective complement after *was* and *make + object + bare infinitive* construction are grammatical. These are author-side proposals, not independent signoffs.

Sources observed 2026-12-04: Cambridge Learner's Dictionary affable; Cambridge Dictionary affable; Oxford Advanced Learner's Dictionary affable; Oxford CEFR methodology. Search-result extracts only; direct page inspection is not claimed. Historical WordNet lineage and exhaustive named-entity/homonym screening remain unperformed.

Research JSON commit: `980524aa1e174160842654ed94a06bc6484e4ecc`. Editorial notes commit: `c7771aa82afbb125177f34cc66ba259ace899b4f`. Audit script: `2442aaf83dc526fc633b98e1c3c3c49c2b679e60`. Adversarial tests: `b79d47d6939691a6cdafd7a57857ac6983e8130c`. Isolated CI workflow: `f3d3504b7683556c8e470a6085291db7ffd4735a`.

The isolated workflow's push-run lookup for commit `f3d3504b7683556c8e470a6085291db7ffd4735a` returned no run at the time of inspection. Thus the new audit and tests are **not CI-verified**. The previous main release-readiness push run `47210275316` (commit `89e51b0151af553cd975a463b0ef78a593c71d43`) failed with zero jobs; the Jobs API returned an empty array. This is a workflow-level execution blocker, not evidence that the underlying tests passed.

No shortlist or review-task content was changed. All 1,000 entries remain on editorial hold; independently checked 0, approved 0. No reviewer identities/signatures were added. No production, main-branch, audio, device-QA or deployment state was changed.

The isolated affable evidence workflow was observed as [run 47218181152](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47218181152), on workflow commit `f3d3504b7683556c8e470a6085291db7ffd4735a`. At the latest inspection it was **queued** with one job, `affable-evidence-integrity`, also queued; no conclusion or test logs were yet available. This confirms the isolated workflow is being scheduled, but not that its tests pass.

The previous main release-readiness workflow run [47210275316](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47210275316) remains a completed failure with zero jobs. Its workflow-level blocker is still unresolved. The separate affable workflow is a narrow research-integrity check only; it does not replace the full five-level release workflow or any human/audio/device/hosting/deployment gate.



## Latest CI investigation — 2026-12-04

The isolated affable evidence workflow run [47218181152](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47218181152) executed one job and failed in its unit-test step. Job log identified one defective test expectation: it searched for the phrase “not substantiated”, while the research packet accurately says “unsubstantiated”. The packet's substantive finding was not changed. The assertion was corrected to match the documented evidence wording; this is a test repair, not a review or approval.

- Failed run commit: `f3d3504b7683556c8e470a6085291db7ffd4735a`
- Failed job: `144653089495`
- Failure: `test_c1_is_provisional` only; 10 other tests passed.
- Repair commit: `5e13f50ebde3a5c37ce62da519ec8782d207d56b`
- Verification: rerun/push-triggered result pending; do not claim PASS until a completed run and its job conclusion are inspected.

The full release-readiness workflow remains separately blocked: run [47218280575](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47218280575) concluded failure with zero job records. No inference about test-level outcomes is possible from that run.

Current editorial inventory remains A1–C1: 200 written each; 0 independently checked and 0 approved at every level. All 1,000 remain on editorial hold. No shortlist, review-task, reviewer, or approval fields were changed.


### Follow-up verification after assertion repair

The assertion fix was committed as `5e13f50ebde3a5c37ce62da519ec8782d207d56b`. The subsequent staging-report commit is `ed6ca652dd956a863538a6025de7ed68b2cf096f`. The push-triggered full release-readiness run [47224918580](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47224918580) completed with failure and again exposed **zero job records** through the Jobs API. It therefore does not verify the repaired isolated test. The earlier isolated run [47218181152](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47218181152) had 10/11 tests pass and one assertion mismatch; that exact assertion is now corrected, but a successful rerun has not been observed. Keep CI status unverified and the release gate closed.


## Parallel QA findings — run 47224913541

[Run 47224913541](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47224913541) checked commit `5e13f50ebde3a5c37ce62da519ec8782d207d56b`. Its job records are materially more informative than the separate zero-job release-readiness run:

- Provisional structural QA A1, A2, B1 and B2: **success**.
- Provisional structural QA C1: **failure** in the report-only C1 dignity/harassment source audit; its log says the frozen review-task blob SHA is stale.
- Source-bound AI review-register integrity: **failure**; its log says `review_tasks_blob_sha` does not match the frozen input expected by the validator.
- Provisional corruption/release-refusal regressions: **success**.
- Desktop/mobile Chromium regression: **success**.
- The C1, B2, B1 and A1 adversarial-regression jobs, and mobile/desktop WebKit jobs, were still in progress when inspected; do not infer their final conclusions.

The two SHA failures point to stale provenance pins after the review-task manifest evolved to blob `8fb630b6f75fa96262c249baf0afb794ec472169`. The task manifest itself still contains 1,000 pending tasks and zero approvals. The safe repair is to reconcile each validator's intended frozen baseline and its downstream packet bindings explicitly—not to weaken checks or alter reviewer/approval state. This reconciliation remains outstanding.

The affable isolated test fix commit `5e13f50ebde3a5c37ce62da519ec8782d207d56b` has therefore not yet been proven green: the parallel staging run surfaced independent SHA-integrity blockers, and its all-suite adversarial jobs were not yet complete at inspection time.


## Affable provenance-audit repair — 4 December 2026

A follow-up inspection found a defect not covered by the earlier wording-only unit assertion: the affable evidence packet states that its C1 placement is **“unsubstantiated by the collected evidence”**, while the provenance audit required the literal phrase **“not substantiated”**. The research finding was correct; the audit's string predicate was inconsistent with it and would reject the packet.

- Corrected `scripts/qa/audit_cefr1000_c1_affable_cefr_risk.py` to require the packet's canonical `unsubstantiated` wording.
- Added an adversarial test that actually executes the provenance audit as a subprocess, so future changes cannot leave the test suite green while the audit fails.
- The isolated workflow already path-filters both the audit script and test file; no production workflow or release gate was weakened.
- Audit repair commit: `6571b8b9e66e3e809a64642be61da74e1b3b32d1`.
- Test coverage commit: `a2003d2f47bb3bcb8d2b8b451d22c2dc0e382393`.
- [Affable evidence workflow](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/workflows/cefr-1000-affable-evidence.yml).

A push-event workflow run was queried for the test commit and had not yet appeared at observation time; therefore this repair is **not yet CI-verified**. No test pass is claimed from source inspection alone. The shortlist and review-task frozen blob SHAs remain `475e68ae17ab97bd937e73e5ce4794e0dcd76551` and `8fb630b6f75fa96262c249baf0afb794ec472169`. All review dimensions remain pending; no reviewer or approval fields were changed.


## Additional C1 exact-sense research — signature (2026-12-04)

Research packet added for `CEFR1000-C1-0804` (signature, handwritten-name noun):
- `draft/CEFR-1000-EVIDENCE-2026-12-04-C1-SIGNATURE-B1-C1-PUBLISHER-CONFLICT.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-04-C1-SIGNATURE-B1-C1-PUBLISHER-CONFLICT.md`

Cambridge Learner's Dictionary and Cambridge Dictionary search extracts explicitly label the selected noun sense B1. The Oxford 5000 by CEFR level PDF includes `signature n.` in its C1 list. Oxford's headword/POS list does not settle the exact sense-level difference. This is recorded as a material B1/C1 publisher conflict; the frozen C1 placement remains on editorial hold and has not been automatically changed. Observation date: 2026-12-04. Direct page inspection is not claimed for the search extracts.

Bilingual/editorial notes: the current English definition is accurate but could state the communicative purpose of the handwritten name. The Myanmar `လက်မှတ်ရေးထိုးချက်` is understandable but formal; `လက်မှတ်` is a concise candidate for the selected sense and must be distinguished from the act `လက်မှတ်ရေးထိုးခြင်း`. The current imperative example is grammatical; an original alternative and grammar analysis are recorded in the packet. Fluent Myanmar and independent example review remain pending. No historical WordNet mapping or exhaustive named-entity screening is claimed.

The two research files are included in the release-readiness workflow path filters (workflow update commit `1fcd2301f55a790f8dae3175824543d8e2fef71e`). No independent review or approval field was changed.

### Latest observed CI limitation for prior affable evidence

The affable evidence push commit `4bc5aa26f8f8d6e9c9df877086bc00d0baf2523f` has workflow run [47218280575](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47218280575), conclusion **failure**. The Jobs API returned an empty job list (zero jobs), so no test-level failure can be diagnosed from job logs. The new signature research workflow integration has not yet produced a verified run; its CI status is pending/not verified. Do not interpret zero jobs or historical successful structural runs as a pass for this change.


## Refreshed signature evidence and latest full-run failure — 4 December 2026

A supplementary exact-sense evidence note was added for `CEFR1000-C1-0804`:
- `draft/CEFR-1000-EVIDENCE-2026-12-04-C1-SIGNATURE-REFRESHED-B1-C1-SENSE-CONFLICT.md`
- Commit: `bb0a3bbb229904c3b1421dd8be88d6d40a87c485`.

Fresh retrieved extracts observed 2026-12-04 confirm Cambridge Learner's Dictionary and Cambridge Dictionary both explicitly label the handwritten-name noun sense B1. Oxford Advanced Learner's Dictionary confirms the same sense but the retrieved extract contains no explicit CEFR label. Oxford's by-CEFR list places `signature n.` in C1, but that list is headword/POS-level and does not disambiguate this handwritten-name sense. The evidence therefore supports a real B1/C1 publisher discrepancy, not an exact-sense Oxford C1 verdict. Keep the frozen C1 shortlist entry on editorial hold; no automatic relevel or approval was made. Sources and observation date are in the supplemental note.

The latest release-readiness push run [47243141106](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47243141106), commit `adab2db48bec39304355e2acf8cfacd40602d86f`, completed with **failure and zero job records**. This is a workflow-level/dispatch failure with no test logs available; it must not be treated as a code-test pass or a diagnosed test failure.

The separate staging structural run [47242967573](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47242967573) did create jobs. A1, A2, B1, B2 and C1 structural jobs, adversarial fail-closed tests and release preflight were successful. However, the `Fail-closed provisional review provenance` job failed at `Validate dated author-side source notes and C1 exact-sense packet`. Its log reported seven provenance errors: missing 40-character source/provenance SHAs in two affable notes and the implement note; missing explicit non-independent-signoff wording in one affable note; a missing retained source URL in the copyright note; and invalid/mismatched observation date and source-lead/date for task `CEFR1000-C1-0999`. This is a genuine blocking audit result. No provenance validator was weakened and no reviewer/approval state was changed.

Current inventory remains 200 written per level; AI assessments 105 (A1 20, A2 15, B1 20, B2 10, C1 40), all HOLD; 895 AI assessments pending; independently checked 0; independently approved 0. Browser simulation results from this structural run do not establish physical iPhone Safari QA. Audio/listening, hosting, asset-preservation and deployment gates remain open.


## Substantive A2 exact-sense research added — 4 December 2026

A dated evidence packet was added for **change** (verb), task `CEFR1000-A2-0217`:

- `draft/CEFR-1000-EVIDENCE-2026-12-04-A2-CHANGE-VERB-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-04-A2-CHANGE-VERB-EXACT-SENSE.md`

Cambridge Dictionary and Cambridge Learner's Dictionary retrieved publisher extracts both explicitly label the selected “make or become different” verb sense **A2**. Cambridge separately labels an exchange/replacement sense **A1**; this is a polysemy distinction and must not be used to relevel the selected A2 sense. Oxford Advanced Learner's Dictionary distinguishes the relevant verb senses and supplies topic labels, but the retrieved extract does not give an explicit CEFR grade for this exact sense. Source URLs and 4 December 2026 observation dates are retained in the packet.

Editorial notes: the English definition is a good concise match. Myanmar `ပြောင်းလဲသည်` is a natural general gloss, but context-specific wording may be more idiomatic in the example; fluent Myanmar review remains outstanding. “We need to change the meeting time.” is grammatical (`need + to-infinitive`; `change + direct object`) and selects the make-different sense. Historical WordNet lineage and exhaustive named-entity screening remain unverified. These are author-side research leads, not independent review. The frozen shortlist, editorial hold, pending review fields and false approval flags were not changed.


## Additional A2 exact-sense challenge — world (4 December 2026)

A new author-side research packet covers task `CEFR1000-A2-0201` (**world**, noun):

- `draft/CEFR-1000-EVIDENCE-2026-12-04-A2-WORLD-A1-SENSE-CONFLICT.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-04-A2-WORLD-A1-SENSE-CONFLICT.md`
- `scripts/qa/audit_cefr1000_a2_world_a1_sense_conflict.py`
- `tests/test_cefr1000_a2_world_a1_sense_conflict.py`

The frozen A2 entry defines “The Earth and all the people and places on it”, uses Myanmar `ကမ္ဘာကြီး`, and gives “People around the world speak different languages.” These all select the Earth sense. Cambridge Learner's Dictionary labels that exact sense A1, while its distinct “your life and experiences” sense is A2 and its activity/subject-domain sense is B1. Cambridge Dictionary independently labels the Earth sense A1 and the group/activity sense B1. Oxford's searchable wordlist places `world noun` at A1 (headword/POS list evidence only). Sources observed 2026-12-04:

- https://dictionary.cambridge.org/dictionary/learner-english/world
- https://dictionary.cambridge.org/dictionary/english/world
- https://www.oxfordlearnersdictionaries.com/wordlists/oxford3000-5000
- https://www.oxfordlearnersdictionaries.com/about/wordlists/cefr.html

This is a strong A2 exact-sense challenge, not permission to mutate the frozen shortlist. The task now carries four source URLs and the observation date; all review dimensions remain PENDING, reviewer identity/signature remain empty, approval remains false, and editorial hold remains true. The audit is read-only and verifies the source-bound packet and pending state. The four new tests are authored but have not yet been verified in Actions.

The author-side source-lead inventory is now 145 tasks (A1 32, A2 16, B1 15, B2 23, C1 59), 296 URL references and 207 unique URLs, recomputed from the current task JSON. These are not independent checks. Historical WordNet lineage and exhaustive named-entity screening remain incomplete.


### CI execution note for A2 world packet

The release-readiness push run [47265051376](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47265051376), associated with workflow integration commit `b1a08935e2b2af610d6f30d3b4897ab97b71c3e0`, completed with failure and returned zero job records through the available Jobs API. No test/job conclusion or log can therefore be claimed for this run. The packet's review-task SHA was refreshed after source intake; the read-only audit now checks that exact task-manifest SHA, exact four source URLs, shortlist text snapshot, editorial hold and all pending/no-reviewer/no-approval fields. The regression test now executes the audit rather than only inspecting its source. These code changes still require a real successful Actions execution.


### Final inventory and focused-workflow verification note (4 December 2026)

A repository-content recount after the `world` task update confirms exactly 1,000 shortlist entries and 1,000 review tasks: A1=200, A2=200, B1=200, B2=200, C1=200. Every shortlist `release_approved` flag remains false and each task-level approval remains false; independently approved counts remain A1–C1 = 0. The current review-task JSON contains 145 source-lead tasks, 296 URL references and 207 unique URLs (A1 32, A2 16, B1 15, B2 23, C1 59). These are author-side research leads only.

The updated main release-readiness workflow push run [47265136730](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47265136730), on commit `0fbd95ab13a193bf321bc17f99f6ed7aacb23654`, completed with failure and returned zero job records from the available Jobs API. No test conclusion or log is claimed. To isolate the new audit from the large release workflow, a minimal read-only focused workflow was added:

- `.github/workflows/cefr-1000-a2-world-evidence.yml`
- Workflow commit: `ba113628ef65152c77fbb1f8a901dd400f1dd566`

At the latest check, no push workflow run or commit status was returned for that focused workflow commit. Its execution remains NOT_VERIFIED. The focused audit/test changes are committed, but they are not claimed as passing CI. The release gate remains blocked.


## 4 December 2026 — A2 world CI root-cause repair

- Branch head before repair: `1151829c8d44565340d7467a97471f1b4ac41359`.
- Isolated workflow run [47265179026](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47265179026) failed in its three-test suite. The actual job log showed the test module computed repository root with `Path(__file__).parents[2]`, one directory too high. Consequently it could not find the audit script or research packet, although both files were present in the checked-out commit tree.
- Corrected test root to `parents[1]` in commit `760651d46e2fb6c29b8078be6d7c47115721cf47` (test file only; no shortlist, review-task, hold, or approval changes).
- Follow-up release-readiness run [47273493933](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47273493933) completed with failure and zero jobs. It does not verify the repair. The isolated A2 workflow has not yet produced a verifiable successful run for the repaired commit.
- Structural status and all release blockers remain unchanged. All 1,000 shortlist entries remain on editorial hold; independent checks 0/1,000; independent approvals 0/1,000. Do not treat the repair commit as a passing test.


## A2 `change` exact-sense research — 4 December 2026

Task `CEFR1000-A2-0217` was checked against current Cambridge Learner's Dictionary and Cambridge Dictionary extracts, Oxford's CEFR wordlist extract and Oxford's CEFR methodology page. The selected provisional sense (“to make or become different”) is explicitly A2 in both Cambridge sources. Oxford's searchable list places `change v.` at A1 but the extract is headword/POS-level, not sense-specific. Cambridge separately labels the exchange/replace verb sense A1, and other senses at A2/B1. Preserve the distinction; do not conflate the A1 exchange sense with the selected A2 different/make-different sense. The current example “We need to change the meeting time.” is grammatical and selects the transitive A2 sense. Myanmar `ပြောင်းလဲသည်` is a concise gloss; fluent Myanmar register review remains pending.

Evidence packet: `draft/CEFR-1000-EVIDENCE-2026-12-04-A2-CHANGE-EXACT-SENSE.json` and companion Markdown. Sources observed 2026-12-04: [Cambridge Learner's](https://dictionary.cambridge.org/dictionary/learner-english/change), [Cambridge Dictionary](https://dictionary.cambridge.org/dictionary/english/change), [Oxford 3000/5000](https://www.oxfordlearnersdictionaries.com/wordlists/oxford3000-5000), [Oxford CEFR methodology](https://www.oxfordlearnersdictionaries.com/about/wordlists/cefr.html). Cambridge/Oxford dictionary observations are search extracts; no manual page inspection is claimed. No shortlist, review-task or approval fields were changed.

- Research JSON commit: `177bc853b01c9f83c928f5af4b8e067c2bcdd573`
- Research notes commit: `cd04140e1a7a563578234e0d98c0c9ee03ff3282`
- Read-only audit commit: `effc4d73a609fcf80e9e8a542de76c4606defcdf` (includes corrected exact pin to the pre-existing review-task URLs)
- Regression tests commit: `7c5b3ef50622a1985377bf936653a78122e73f45`
- Focused workflow commit: `c75bd46d7e0c8c57f1f9865e209af99908c38932`
- Focused audit/test run [47277205024](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47277205024): **success**; job `a2-change-evidence-integrity` completed successfully.
- Earlier focused run [47277170694](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47277170694) failed because the audit initially assumed the task already contained four source URLs. Its log identified the incorrect assertion; the audit was corrected to assert the two actual pre-existing task URLs without mutating the review register. The corrected run passed.
- Main release-readiness run [47277203199](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47277203199) still failed with zero jobs created. This is not a pass and requires separate workflow-level diagnosis.

The focused success verifies only this packet's source/task pins, read-only audit, regression tests and hold state. It is not a release gate or independent review.


## Release-readiness workflow execution repair — 4 December 2026

The recent release-readiness runs `47277203199` and `47277309178` failed with zero jobs. Inspection of `.github/workflows/cefr-1000-release-readiness.yml` found four path-filter entries (C1 neutral/alacrity evidence paths) accidentally indented beneath the top-level `concurrency` mapping instead of inside `on.push.paths`. This malformed workflow structure prevented GitHub Actions from creating jobs. The four entries were moved into the path filter and the workflow YAML structure restored in commit `fff1668d371ef585843caa4b62eec60caa83625c`.

The corrected workflow [run 47277367230](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47277367230) created **30 jobs**, proving the prior zero-job workflow parsing blocker was repaired. Its initial attempt had 18 failed jobs. The A2 temporal/quantifier audit log identified a stale review-task blob SHA (`b69eb17ce4bef363c774024439c2e2f928e68500`) while the actual current review-task blob is `65eba56ded2367065c69c0aaf7e7a07a5eff2d72`. The packet frozen input and audit constant were reconciled to the actual blob in commits `706f4a916b83c603629f656689bcfe2f77e054b9` and `e1a55eef85fda201da7dbae67c13df49a7ba20d7`. The failed run predates this correction and remains a failure; no retroactive PASS is claimed.

Follow-up full workflow [run 47277447089](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47277447089) is pending at report time. Four separate structural workflows for commit `706f4a916b83c603629f656689bcfe2f77e054b9` are queued: [47277433820](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47277433820), [47277433826](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47277433826), [47277433841](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47277433841), and [47277433851](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47277433851). Their conclusions have not yet been observed. The A2 `change` focused workflow [47277205024](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47277205024) passed all three tests and its source-bound read-only audit on commit `effc4d73a609fcf80e9e8a542de76c4606defcdf`.

This workflow repair and focused CI pass are staging safeguards only. They do not certify the full manifest, approve vocabulary or establish any audio, device, hosting or production gate.


## Follow-up provenance-pin repairs — 4 December 2026

The first full post-YAML-repair matrix [run 47277367230](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47277367230) executed 30 jobs. All five CEFR structural jobs passed in that run; fail-closed adversarial and release-preflight checks also passed. Several author-side research jobs failed because older audit scripts still pinned the superseded review-task blob `b69eb17ce4bef363c774024439c2e2f928e68500` rather than the current unchanged review-task blob `65eba56ded2367065c69c0aaf7e7a07a5eff2d72`. Six stale pins were reconciled without changing reviewer assignments, review states or approval fields:

- A1 family audit: `8d6a8befb4bbe6a845ca98a963e881b7eb73edd3`
- C1 fourth-tranche audit: `5d9dc1db4ff94c7488ffc632f0b8b0c247cacc56`
- C1 misconstrue audit: `c3f3fa4dc4293ccfe2983ea3a96597fd375c26b1`
- A1 pronoun/determiner audit: `ad3cf56516314d8ffaddb399e238a8d1b433fe79`
- C1 obfuscate audit: `27d3788c55e3a02eee8ea15adba8b6af264f7c87`
- C1 racism/spy/treasury audit: `0a8925bc3b2febc2c89a8faed77694a8b2501ab4`

The same full run's independent source-register validator still found 10 documentation/provenance issues in C1 affable/copyright/implement/signature packets (missing 40-character source SHA, missing source URL, missing explicit non-independent-signoff statement, and task/date mismatch for `CEFR1000-C1-0999`). Those are not waived. C1 fourth-tranche, misconstrue, obfuscate, racism and several A1 family/pronoun research checks also failed on stale pins in that pre-repair run. Follow-up workflows were queued for the repaired commits `706f4a916b83c603629f656689bcfe2f77e054b9`, `e1a55eef85fda201da7dbae67c13df49a7ba20d7`, and the six audit commits above; their final conclusions are not yet verified at this report update. No stale-run failure is retroactively marked successful.

## Current inventory and release boundary

The frozen shortlist still contains exactly 200 written entries per level (A1 200, A2 200, B1 200, B2 200, C1 200). All 1,000 remain on editorial hold; independent checks completed 0/1,000; independently approved 0/1,000. AI assessment remains 105 HOLD, 0 PASS and 895 pending according to the current register snapshot. The A2 `change` focused evidence workflow passed (run 47277205024); this is author-side packet integrity only. Full workflow and structural follow-up runs are still pending/queued, and the prior run 47277367230 remains failed due to the listed provenance blockers.


## CI provenance repair and source-register refresh — 4 December 2026

**Current staging branch head at this report update:** `c88c9dfe749662a6c856ca9e58d0964569935ef2`  
**Frozen shortlist Git blob SHA:** `475e68ae17ab97bd937e73e5ce4794e0dcd76551`  
**Current review-task Git blob SHA:** `65eba56ded2367065c69c0aaf7e7a07a5eff2d72`  
**Current source-evidence register Git blob SHA:** `c1d7ee91734edae569ad0b4faa3ac1dd891f2098`.

The latest full author-side run before these repairs, [47277746987](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47277746987), had all five level structural checks successful, but multiple research-integrity jobs failed because the review-task manifest had advanced to blob SHA `65eba56ded2367065c69c0aaf7e7a07a5eff2d72` while audit scripts still pinned `b69eb17ce4bef363c774024439c2e2f928e68500`. The failures were provenance-pin drift, not permission to weaken source or approval checks. Four initial audit pins had been reconciled before the tool connection dropped; a further twelve current-task pins and two C1 task pins were then reconciled in separate commits. Historical packet-era SHA fields were retained where they represent the original research snapshot.

The same run's provisional evidence validator reported ten documentary issues: missing provenance SHA anchors in several Markdown notes, missing explicit observation date in the A2 `world` note, missing explicit non-independent-signoff wording in the affable triage note, absent retained URLs in the copyright note, and stale source-register observation date/source lead for `CEFR1000-C1-0999`. These were repaired by adding dated SHA anchors, explicit author-side/non-independent wording, retained publisher URLs, and refreshing the affable source-register record to 2026-12-04. The affable record continues to state `NOT_REVIEWED`, approval false, and no direct page inspection; the Oxford C2 topic-list label remains a challenge requiring human adjudication.

**Repair commits (all on this staging branch):**
- Task-pin reconciliation: `ff6503dcd97749f09fd756e5d39b470b05070c1c`, `f334a7b8d04d2c1f35ed5a4393169134ad6f5f91`, `98f3345663a064276c4b761e3c984fe8cc73f69b`, `2cc194521f48c63074ac7d2f08f83903255e5a47`, `897e976fc49d5b5b3e9048832c4b53e9c86b313d`, `97cae18704e24d9e5d22ce5355d04724553238df`, `572e5008aab1f3b0126da8e8dd04ea5b422b920b`, `8275896951c442b28527a3c2dfea5b04235a5762`, `c304a86b044ddf8bb6a9215744c8dbf929b5dbe8`, `57aee8a84c35b47699177f151dd41da991a1f199`, `745065b5c24670e4d23d027f2b09ff794546236c`, `e7c763ff9c1a1c5cd8e8a3516cc9362ac59978b4`, `94a78b67ac2fb517db2f1137194ea06ec25a5553`, `86384eb705dbd65216a9fb914457644ee171930d`, `468f4c2d30549016a881b9eccb9c61d3bc4cb2ed`.
- Evidence-note metadata repairs: `a74b49ded4f20d7af01db0a559ca620aef1e4326`, `05b3583497fcaa09235dc08df698c47f4a0e1e94`, `82b6d43da5e0abdd7ec63dfbbd51e2c8c3fcd6aa`, `5c2329583860b05049fbc04d0e3e7c191ad50890`, `7af8070db3474ed37b46a115a2a900e7d979e679`, `52b28b70bf0becf0e7da18783639e9806490f15f`, `5bf795172424f709ea036da0cab9ce561b514dbc`.
- Affable source-register refresh: `c88c9dfe749662a6c856ca9e58d0964569935ef2`.

Follow-up Actions runs for commit `c88c9dfe749662a6c856ca9e58d0964569935ef2` were queued at inspection time: [47287702770](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47287702770), [47287702906](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47287702906), [47287702759](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47287702759), [47287702683](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47287702683), [47287702783](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47287702783), [47287702755](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47287702755). Their conclusions were not yet available at this report snapshot; do not treat them as passing.

The 1,000-entry shortlist remains exactly 200 per level, all 1,000 editorial holds true, and 0 approvals. AI assessments remain author-side only. No human signoff, audio listening, physical iPhone QA, hosting measurement or production deployment is inferred from these repairs.


## Fresh publisher re-check and audit-boundary repair — 4 December 2026

**Branch head before this report update:** 0d63152c857d8c99e461928d46430ed86feec9ca  
**Shortlist blob:** 475e68ae17ab97bd937e73e5ce4794e0dcd76551 · **Review-task blob:** 65eba56ded2367065c69c0aaf7e7a07a5eff2d72 · **Source-register blob:** c1d7ee91734edae569ad0b4faa3ac1dd891f2098.

### New source observations

A fresh Cambridge Learner's Dictionary extract for [world](https://dictionary.cambridge.org/dictionary/learner-english/world) explicitly separates the A1 Earth sense, A2 “your life and experiences” sense, and B1 activity/subject-domain sense. This directly challenges the frozen A2 world entry because its current definition and example select the A1 Earth sense. Oxford's [CEFR explanation](https://www.oxfordlearnersdictionaries.com/about/wordlists/cefr) clarifies that CEFR grades language skills, while Oxford 3000/5000 lists are aligned as learner guidance.

A fresh Oxford [Personal qualities topic list](https://www.oxfordlearnersdictionaries.co.uk/topic/personal-qualities) explicitly lists affable adjective — C2. This is a strong publisher challenge to the provisional C1 placement. It is more specific than a generic topic heading, but still requires adjudication against the core Oxford list and exact-sense evidence; no automatic relevel or approval was made. Research notes were refreshed in commits 0f27f0359bc837accc8befe197348546a88b6da4 and 846f2d1cd114eabcd761ab7f7765cca16479050b.

### Further audit repairs

- Updated 16 author-side audit scripts to the current review-task blob SHA; retained historical packet-era hashes where they identify original research snapshots.
- Updated the C1 implement and racism audit task pins.
- Refined B1 foundational and A1 articles/copy audits so packet-era AI/source-register hashes are treated as immutable historical provenance anchors, rather than incorrectly compared with mutable current registers. Current task/entry hold, reviewer, and approval checks remain in place.
- Rebound the A2 degree-adverb packet's current task-manifest pointer from the previous hash to 65eba56ded2367065c69c0aaf7e7a07a5eff2d72, explicitly recording the prior hash and refresh date in the packet. No review state changed.
- Refreshed the C1 affable source-register row to 2026-12-04; it remains NOT_REVIEWED, approval false, and direct page inspection unclaimed.

Latest repair commits include 447e0f190438a937d9c65bfdc0a91d832cb616b3, 2a1088a982e907e63268a6d3a724f89b1db6fa5c, and 0d63152c857d8c99e461928d46430ed86feec9ca.

### CI status at this snapshot

GitHub Actions is heavily queued. Runs 47287702770, 47287702906, 47287971190, 47287971345, 47288135281, 47288135253, 47288168232, 47288168235, 47288168325, 47288168335, and 47288168243 were queued or pending when inspected; none is recorded as passing here. Earlier full run 47277746987 failed due the stale SHA pins and evidence-note validator findings described above. The new commits require actual completed run/job conclusions and logs before those repairs can be called verified.

**Inventory remains:** A1 200/0 independently checked/0 approved; A2 200/0/0; B1 200/0/0; B2 200/0/0; C1 200/0/0. Total 1,000 written, 0 independently checked, 0 approved. All 1,000 editorial holds remain true. AI review remains author-side only. Audio generation/listening, physical iPhone Safari, final browser/mobile regression, Pages hosting measurements, protected-asset preservation receipts, and production deployment remain blockers.


## A1 `a` indefinite-article exact-sense research — 4 December 2026

A source-backed author-side evidence packet was added for `CEFR1000-A1-0001`. Cambridge Learner's Dictionary explicitly marks the BEFORE NOUN determiner sense A1, while separately marking some action, paired-noun and quantity constructions A2. Oxford confirms the indefinite-article sense but the retrieved entry carries no CEFR label. The Myanmar candidate is explanatory rather than a direct lexical equivalent; the entry must not teach `a` as invariably meaning `တစ်ခု/တစ်ယောက်`. The existing example is grammatical; an original alternative and grammar analysis are recorded. This is not independent review. Historical WordNet and full named-entity screening remain open. Evidence files: `draft/CEFR-1000-EVIDENCE-2026-12-04-A1-A-INDEFINITE-ARTICLE.json` and `.md`. Source observations: 2026-12-04.


## Additional substantive A1 article research — 4 December 2026

A dated exact-sense evidence packet was added for **A1 `an`** (task `CEFR1000-A1-0002`):

- `draft/CEFR-1000-EVIDENCE-2026-12-04-A1-AN-ARTICLE-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-04-A1-AN-ARTICLE-EXACT-SENSE.md`

The Cambridge Learner's Dictionary extract explicitly labels the selected determiner/article sense A1 and defines it as the form used instead of `a` before a word beginning with a vowel sound. Cambridge Grammar and British Council LearnEnglish corroborate that the choice depends on sound rather than spelling. The British Council page is labelled Beginner; that label is not converted into a CEFR label for the headword. All observations are dated 2026-12-04 and source URLs are retained in the packet.

Editorial finding: the current Myanmar gloss risks teaching `an` as a direct equivalent of the Burmese numeral “one”. A more useful explanatory candidate says it is the article used before a noun when the following word begins with a vowel sound. Fluent Myanmar review remains pending. The current example “She has an apple.” is grammatical; “He waited for an hour.” is proposed as an original alternative that exposes the silent-h exception. “She studies at a university.” is a useful contrast because the written vowel begins with a /j/ consonant sound.

No shortlist or review-task fields were changed. Historical WordNet mapping was not performed; named-entity screening is not claimed. No reviewer identity, signature or approval was added. The task remains pending and on editorial hold.

Research commits:
- JSON: `16b9f8820e0e46da2e708df2ca0e5eb53f5cb7d8`
- Notes: `93e8455acfcf836e2c75b36797541428d0c5257d`

### Current full-workflow execution evidence

The latest available full QA run before this report update is [47298251244](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47298251244), on staging commit `aa80b4bf2ca654343d0e76bafd6db84057dd5107`. GitHub reports the run conclusion **failure**. Its jobs endpoint returned 44 jobs. The following author-side research-integrity jobs completed successfully: B2 core, B2 second tranche, A1 food/animal, A1 common verbs, C1 common-word, C1 second-pass and A1 school/study. Eight jobs failed: shared source-register/C1 provenance, A1 locomotion/daily verbs, A2 foundational level/sense, A1 articles/copula/first person, A2 comparative lexical conflicts, A2 noun/function words, A1 education/reading/social nouns, and A2 lexical-conflict tranche. These failures are not treated as release approval; each affected job's failing step is recorded by GitHub, and further log-level diagnosis remains required. The run predates the new `an` packet and does not test it.

The staging report update itself is not a test pass. New packet-specific CI integration has not yet been added or verified.



## Additional A1 exact-sense research — “you” (4 December 2026)

A dated author-side packet was added for review task `CEFR1000-A1-0005`:

- `draft/CEFR-1000-EVIDENCE-2026-12-04-A1-YOU-ADDRESSED-PRONOUN.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-04-A1-YOU-ADDRESSED-PRONOUN.md`

Cambridge Learner's Dictionary search-index evidence distinguishes the A1 addressed-person/persons sense from a separate A2 “people generally” sense. Oxford's entry corroborates the addressed and generic uses but no CEFR label was observed there. Oxford's CEFR methodology cautions that CEFR grades language skills, not individual vocabulary items; its lists are learner guidance. The evidence URLs and observation date were attached to the review task. The current A1 example “You are my friend.” is grammatical; “Could you help me, please?” is recorded as an original alternative for reviewer consideration. The Myanmar note flags register, politeness, number and pronoun omission rather than claiming a single fixed equivalent.

Commits: packet `1a5e57f6c052b8b742fca14162d4c73a50be5a8b`; notes `d22a6801cc09acb4e30352d610fa47ef05063cb7`; review-task evidence pointer `00892d278a34fb4d80a80a18bfb92b811e6483ab`.

This is author-side source triage only. The task remains `PENDING_INDEPENDENT_REVIEW`; English, Myanmar, example, exact-sense/CEFR and pronunciation reviews remain pending; reviewer identity/signature are null; approval is false; editorial hold is unchanged. No WordNet lineage or exhaustive named-entity screening is claimed.

## Current evidence boundary

The shortlist snapshot remains 1,000 written entries, 200 per level, and 0 independently approved. No new CI run has been counted as passing merely because files were committed. Final George/Emma generation and real listening, final-manifest browser/mobile regression, physical iPhone Safari evidence, measured Pages hosting headroom, production-preservation receipts and confirmed production deployment remain release blockers. Staging only; no merge, publication, main-branch change or deployment.


## CI reconciliation — 4 December 2026

The previously referenced push runs have now completed; their actual latest-attempt jobs were inspected:

- [Run 47314747684](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47314747684): all 16 returned jobs succeeded, including five level-specific structural QA jobs and existing author-side research-integrity audits. This is a successful staging snapshot, not independent review or final-manifest release QA.
- [Run 47314747603](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47314747603): all five structural jobs (A1–C1), preflight and adversarial fail-closed checks succeeded. The provisional review-provenance job failed. Its log shows the C1 tenth/fourth Oxford-topic audit rejected a stale `review_tasks_blob_sha` pin. This is an integrity failure, not a reason to weaken or bypass the pin.
- [Run 47314747598](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47314747598): the explicit “authenticated evidence is missing” denial assertion succeeded; this confirms the gate denies absent evidence, not that evidence exists.
- [Run 47314747686](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47314747686): documentary launch-gate job failed. Its log shows the individual evidence-note validation tests passed, but a subsequent C1 source-register audit failed on the same stale review-task blob SHA. Launch remains denied.

The A1 “you” packet was committed after these runs, so it is not covered by them. A push-run lookup for report commit `bb4ecda29b1eac625781100dbd5af0b761321a63` returned no associated runs; no CI pass is claimed for the new packet or the report commit. The next repair must refresh only the affected C1 audit's frozen review-task blob pin to the exact canonical task-file blob, then rerun the affected audit and full matrix; approval flags must remain untouched.


## Additional substantive A1 research — `the` exact-sense distinction (2026-12-04)

Added a dated author-side evidence packet for `CEFR1000-A1-0007`:
- `draft/CEFR-1000-EVIDENCE-2026-12-04-A1-THE-ARTICLE-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-04-A1-THE-ARTICLE-EXACT-SENSE.md`

Cambridge Learner's Dictionary explicitly labels the already-known/particular and only-one determiner senses A1. It separately labels comparative-correlative use B2 and body-part possessive use B1; Cambridge Dictionary also places superlative/ordinal use at A2. Oxford supports the semantic distinction but the observed extract has no CEFR label. British Council's “Beginner” page label is not treated as a formal CEFR headword label. All observations are dated 2026-12-04 and access mode is recorded as search-index extract.

The current definition is broadly accurate but underspecified. A Myanmar explanatory candidate and original two-sentence example were recorded; both remain unreviewed. Current example “The book is on the table.” is grammatical but lacks context to show why both nouns are definite. Candidate: “Mya found a key. The key was under the chair.” The second sentence demonstrates anaphoric reference.

The review task now carries source URLs and observation date only. Review dimensions remain PENDING; reviewer identity/signature remain empty; approval remains false; editorial hold remains true. Historical WordNet mapping and named-entity screening are not claimed.

This packet is author-side evidence, not independent verification or approval.


## Additional substantive A1 research — 'we' exact-sense distinction (2026-12-04)

Added author-side evidence for `CEFR1000-A1-0006`:
- `draft/CEFR-1000-EVIDENCE-2026-12-04-A1-WE-PRONOUN-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-04-A1-WE-PRONOUN-EXACT-SENSE.md`

Cambridge Learner's Dictionary and Cambridge Dictionary explicitly label the ordinary first-person plural subject sense (speaker plus at least one other person) A1, while the generic people-in-general sense is separately B1. The entries also distinguish informal `we` used for `you` and formal royal `we`; neither is the selected A1 sense. Oxford 3000 lists `we` as an A1 pronoun, used only as headword/POS corroboration. Cambridge Grammar clarifies that `we` always includes the speaker but does not necessarily include the listener. All observations are dated 2026-12-04 and recorded as search-index extracts.

The current English definition is broadly accurate but may imply a fixed speaker-plus-group relation without clarifying listener inclusion. A Myanmar explanatory candidate was recorded; register and gendered pronoun choices need fluent review. The current example is grammatical. An original two-sentence candidate explicitly establishes the group before using `we` anaphorically. The shortlist was not altered.

The review task now has four source URLs and observation date 2026-12-04. Its English, Myanmar, example, exact-sense/CEFR and pronunciation reviews remain pending; reviewer identity/signature remain null; approval remains false; editorial hold remains true. Historical WordNet is not mapped and named-entity screening is not completed.

Commits on this branch:
- Research JSON: `6fffead09e06b3709ffca20c975b45dd8709f86e`
- Editorial notes: `2334c0a892dcb2542bc800c73cfae3dec0447fc7`
- Review-task source pointer: `9ee1f57e92c1fe40430017f6483f4627253adaa9`

This packet is author-side evidence only, not independent verification or approval. No CI pass is claimed for this new packet until a run tied to its commits completes and its job conclusions/logs are inspected.


## Additional A1 exact-sense research — family (4 December 2026)

Added author-side source triage for **A1 `family`**, review task `CEFR1000-A1-0024`:
- `draft/CEFR-1000-EVIDENCE-2026-12-04-A1-FAMILY-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-04-A1-FAMILY-EXACT-SENSE.md`

Cambridge Learner's Dictionary and Cambridge Dictionary explicitly label the related-people/social-group noun sense A1. Cambridge separately marks the children-only sense B1 and presents a biological classification sense; these meanings must not be collapsed into the A1 definition. Oxford corroborates everyday family meanings and an A1 Family and relationships topic marker, but the retrieved entry does not label each sense with a CEFR level. Oxford's CEFR methodology says CEFR grades language ability, not individual vocabulary items; its lists are aligned as learner guidance. All source URLs and 2026-12-04 observation dates are retained.

The current English gloss (“Parents, children and other relatives”) may be too narrow because it suggests that all families must contain parents and children. A broader candidate and Myanmar explanatory candidate are recorded for human review. The current example is grammatical; an original simple-present alternative is included with a collective-noun agreement note. Fluent Myanmar review remains required.

Task source pointers were added to `CEFR1000-A1-0024` only. Its English, Myanmar, example, exact-sense/CEFR and pronunciation reviews remain PENDING; reviewer assignment/identity/signature remain empty; approval remains false; editorial hold remains true. Historical WordNet mapping and named-entity screening are not claimed.

Commits: research JSON `65c95341f007f7f53c29082ee28e94625421d948`; notes `f1662eefcc702d147216d0431034cba6f7e5d338`; task provenance update `7c3cf8df248f9fae74ce21c1319918be7689a188`.

### Current staging inventory and release boundary

The provisional shortlist still has 1,000 written entries, 200 per level. Independently checked and approved counts remain zero at every level. This research is not a review decision. No source shortlist, level assignment, editorial hold, review flag or approval flag was changed.

Latest observed Actions runs on the staging branch include [47345595288](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47345595288) (fail-closed QA, failure), [47345561051](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47345561051) (five-level structural QA, failure), [47345557009](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47345557009) (go-live evidence QC, failure), and [47345556900](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47345556900) (adversarial regression, success). A successful adversarial denial test confirms blocking behaviour, not release readiness. These runs predate the family evidence packet and do not validate it.

George/Emma audio generation and real listening signoff, final browser/mobile regression, physical iPhone Safari evidence, measured GitHub Pages hosting headroom, production-asset preservation receipts and confirmed production deployment remain blockers. Staging only; no merge, publication, main-branch change or deployment.


## Additional substantive A1 research — `this` determiner (4 December 2026)

A dated exact-sense packet was added at `draft/CEFR-1000-EVIDENCE-2026-12-04-A1-THIS-EXACT-SENSE.json` for task `CEFR1000-A1-0008`.

- Cambridge Learner's Dictionary search-index extract explicitly labels the already-discussed, near/pointing and present/coming-time **determiner** uses A1. It separately labels the corresponding **pronoun** uses A2. Do not transfer the A1 determiner label to pronoun use.
- Cambridge Grammar explains demonstratives as determiners/pronouns, number agreement and spatial/time reference. Oxford corroborates the meanings but the retrieved extract has no CEFR label. British Council describes demonstratives as specific determiners on a beginner page; “beginner” is not treated as an explicit A1 label.
- Current definition (“Used to point to a person or thing near the speaker.”) captures proximity but should explicitly say “before a noun” for this determiner task. Myanmar candidate distinguishes conversational “ဒီ” from more formal/literary “ဤ”; fluent Myanmar review remains required.
- Current example “This bag is mine.” is grammatical, but context should establish proximity. Original candidate: “This chair is near the window.” It clearly models determiner + singular count noun.
- Historical WordNet mapping and named-entity screening remain incomplete. No synset or exhaustive-screening claim is made.

The review task received source URLs and observation date only. All review dimensions remain PENDING; reviewer identity/signature remain empty, approval remains false and editorial hold remains true. This is author-side research, not independent review.

Research packet commit: `d3fcf6a764c40327691c112fb3b9d84a0a2505f7`. Review-task pointer commit: `7da51609fca61a47dbcf212b7aad598e161a68a7`.



## 5 December 2026 run update — A1 `an` exact-sense evidence

A dated author-side evidence packet was added for `CEFR1000-A1-0002` (`an`):

- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-AN-ARTICLE-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-AN-ARTICLE-EXACT-SENSE.md`

Cambridge Learner's Dictionary search extract labels the selected determiner sense A1 and states that `an` is used instead of `a` before a following vowel sound. Cambridge Grammar content corroborates that the choice is based on sound rather than spelling: `an hour` but `a university`. British Council and Purdue OWL provide grammar corroboration only; their beginner/teaching labels are not treated as independent CEFR certification. Observation date: 2026-12-05. Search-index extracts and page retrieval are distinguished in the packet.

Editorial risks recorded: avoid teaching `an` as a spelling-letter rule; distinguish the determiner from the separate suffix `-an`; the current Burmese gloss `တစ်ခု၊ တစ်ယောက်` may misleadingly equate an article with a Burmese classifier. A fluent Myanmar reviewer is still required. Original example candidates are `Nilar ate an orange.`, `He waited for an hour.`, and contrast `She studies at a university.`. No WordNet lineage or exhaustive named-entity review is claimed.

The review task received only the source URLs and observation date. Every review dimension remains PENDING; reviewer identity remains null; approval remains false; editorial hold remains true.

### Actual workflow evidence for previous branch head

[Run 47366724421](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47366724421), head `e9e4e68ccab69c441b1f48f21df21838280846bc`: 44 jobs total, 14 success, 30 failure. The five level-specific structural jobs (A1, A2, B1, B2, C1) and whole-manifest structural job all concluded success. The author-side research-integrity failures include stale/frozen source-pointer or provenance mismatches and failing adversarial tests across A1, A2, B1, B2 and C1. The human evidence/production release gate failed closed, as expected without genuine signoffs. This is not an overall passing run. The newly added `an` packet was committed after this run and is not covered by it.

Research commits: JSON `e8a3669edaee6b2d5e6a9967f0b531f461c49314`; notes `77c89e93993ec314847fd1d275ad68fbcd25e808`; task source pointers `1320af6ba6108a4fcc4441451e2546297ee3f7e7`.

Current inventory remains 200 written at each of A1–C1 (1,000 total), with 0 independently checked and 0 independently approved at every level. All 1,000 remain on editorial hold. No audio listening, physical iPhone Safari QA, final-manifest browser/mobile signoff, measured Pages capacity, production-preservation receipt or deployment is evidenced. Staging only; do not publish.


## 5 December 2026 — A1 “that” determiner evidence update

See `draft/CEFR-1000-STAGING-ADDENDUM-2026-12-05-A1-THAT.md` and the associated JSON/Markdown evidence packet for task `CEFR1000-A1-0009`. Cambridge Learner’s Dictionary directly labels the selected demonstrative determiner senses A1 and separately labels conjunction A2, relative-clause use B1, and adverbial degree use B2. British Council Beginner-level grammar is corroboration only, not a formal A1 label. The packet records an original example, Myanmar register caveats, source URLs and observation date 2026-12-05.

Commits: research JSON `d32a371e216e57dbca5ef5e34b8b5262b3ceab31`; research notes `d96da8413e47a7448571ddf0512c127a62de1bc9`; task provenance `d4ace47c85c965bdfae467f212b833319d50e965`; addendum `5063bd8b24b081cb042b4b8846be3d19f26932b7`.

The shortlist and task manifest each contain 1,000 records, exactly 200 per level. Independently checked/approved counts remain 0/0 at A1, A2, B1, B2 and C1. All review fields remain pending, reviewer identity/signature null, approval false and editorial hold unchanged. This is author-side research only. Historical WordNet and exhaustive named-entity screening remain unverified. A push workflow lookup for addendum commit `5063bd8b24b081cb042b4b8846be3d19f26932b7` returned no associated run; no CI pass is claimed for this packet.

Audio generation and real George/Emma listening, final browser/mobile regression, physical iPhone Safari review, GitHub Pages hosting measurements, production preservation evidence and confirmed production deployment remain blockers. Staging only; no merge, publication, main-branch change or deployment.


## Actual Actions failure-log reconciliation — run 47366724421

Inspected latest-attempt jobs and failure logs for [run 47366724421](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47366724421). GitHub returned 30 jobs: 11 success and 19 failure. Structural jobs observed:

- C1 structural checks: **success**
- A2 structural checks: **success**
- A1 structural checks: **success**
- B1 structural checks: **success**
- B2 structural checks: **success**

Representative research-integrity log failures are stale provenance/input pins rather than evidence of reviewer signoff: C1 publisher-level audit reports missing `packet_path` in an expected evidence-update record plus current/post-research review-task blob SHA mismatch; A1 articles/copula/first-person audit reports current review-task inventory SHA and frozen input SHA map mismatch; A2 temporal/quantifier audit reports review-task blob SHA mismatch; A2 degree-adverb/quantifier audit reports task SHA mismatch; B1 next-tranche audit reports review-task frozen blob SHA mismatch. Other failed author-side audits span A1, A2, B1, B2 and C1. The five-level structural matrix is not inferred to pass from these failures; use the exact per-job conclusions above. This run predates the 5 December “that” packet and does not validate it.

No frozen provenance pins were weakened or rewritten in this run. The new packet's push lookup returned no associated run, so its CI status remains unverified. Release remains fail-closed.


## Substantive research added — 5 December 2026: A1 `it`

Added a dated exact-sense packet for **`CEFR1000-A1-0012`**:

- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-IT-PRONOUN-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-IT-PRONOUN-EXACT-SENSE.md`

Cambridge Learner's Dictionary labels the selected anaphoric thing/situation/idea pronoun sense A1 and separately labels time/date/weather/distance `it` A2. Cambridge Grammar distinguishes referential from dummy/anticipatory `it`. Oxford supports the animal/thing antecedent sense; its Oxford 3000 listing is headword/POS corroboration only, not proof that every sense is A1. British Council beginner grammar is corroborative but is not itself a CEFR label. Cambridge observations in this run are search-index extracts; direct page access was not independently confirmed.

The current example `It is a small cat.` is grammatical but does not supply an antecedent. A candidate replacement pair is: `I found a small key. It was under the chair.` The Myanmar explanation is a candidate only: `အရင်က ဖော်ပြထားသော သို့မဟုတ် အခြေအနေအရ သိသာနေသော အရာဝတ္ထု၊ တိရစ္ဆာန်၊ အခြေအနေ သို့မဟုတ် အယူအဆကို ပြန်လည်ညွှန်းရာတွင် သုံးသော နာမ်စား။` Register and pronoun omission require fluent Myanmar review.

The task now records six publisher/teaching-source URLs and observation date 2026-12-05. **All review dimensions remain PENDING; reviewer identity/signature remain null; approval remains false; editorial hold remains true.** No WordNet lineage recovery or exhaustive named-entity screening is claimed.

The latest shortlist snapshot remains 1,000 written entries (200 each A1–C1), with 0 independently checked and 0 approved. This research does not alter the shortlist or promote any entry.


## Additional substantive A1 research — `have` ownership sense (2026-12-05)

Added dated author-side evidence for review task `CEFR1000-A1-0034`:

- Cambridge Learner's Dictionary explicitly labels the ownership sense “to own something” A1; its same entry separates illness and eat/drink A1 senses from A2 activity/experience/obligation/perfect-auxiliary constructions and B1 holding/causative constructions.
- Cambridge Grammar distinguishes possession `have` and the more informal `have got`; British Council and Cambridge English beginner materials corroborate possession patterns but are not standalone exact-sense CEFR certifications.
- The current definition “To own or possess something” fits the selected ownership sense. Current example “I have a book.” is grammatical and sense-aligned. Myanmar candidate gloss: `ပိုင်ဆိုင်ထားသည်၊ မိမိတွင် ရှိသည်။`; fluent Myanmar review remains necessary.
- This is a high-priority polysemy/cross-level risk: the A1 ownership label must not be generalised to all `have` constructions.

Research files:
- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-HAVE-OWNERSHIP-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-HAVE-OWNERSHIP-EXACT-SENSE.md`

The review task now carries five dated source URLs. All independent review dimensions remain PENDING; reviewer identity/signature remain null; approval remains false; editorial hold is unchanged. Cambridge Learner's Dictionary evidence was obtained from a search-index extract, not a claimed direct page inspection. No WordNet mapping or named-entity screening is claimed.


## 5 December 2026 — A1 `a` exact-sense research

Added an author-side evidence packet for `CEFR1000-A1-0001`:

- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-A-ARTICLE-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-A-ARTICLE-EXACT-SENSE.md`

Cambridge Learner's Dictionary search-index result explicitly labels the selected before-noun indefinite determiner sense A1. Cambridge English Dictionary also labels not-particular and type/classification determiner senses A1 and separates action-noun, paired-noun and amount constructions at A2. Cambridge grammar confirms that a/an is used with singular countable nouns; British Council's “beginner” designation is grammar corroboration only, not a formal CEFR label. Observation date: 2026-12-05.

Editorial risks recorded: distinguish article `a` from the letter-name noun, musical note, grade, per-unit preposition and prefix; do not generalise the A1 label to all constructions; explain that Burmese does not use a fixed one-word equivalent for the English article; and teach a/an by following sound rather than spelling. Current example `I have a book.` is grammatical. Original first-mention candidate: `Mya bought a notebook yesterday.` A fluent Myanmar reviewer is still required.

The review task received source URLs and observation date only. English, Myanmar, example, CEFR, pronunciation, named-entity, historical WordNet, cross-level and unsubstantiated-CEFR reviews remain pending; reviewer identity/signature remain null; approval remains false. No shortlist entry or editorial hold was changed. This is author-side research, not independent review.

Commits: evidence JSON `e6bbaee069dc461aacff05b9d66109a3f4314013`; notes `172f77d864cff77c118cc584016c1ae50c474fe6`; review-task provenance update `be1af1749ccc50303e4e32c5b7e7b9819a342d33`.

No CI pass is claimed for these new commits until a run tied to them completes and its actual jobs and logs are inspected. Historical WordNet lineage, exhaustive named-entity screening, real audio listening, physical iPhone Safari QA, final browser/mobile regression, hosting measurements, production preservation and deployment remain unverified. Staging only; no merge, publication, main-branch change or deployment.


### Actions snapshot after the A1 `a` evidence commit (5 December 2026)

The report commit `0ad46de2a1e17c3cfc43170370aebd9ef21c374e` has an associated `CEFR-1000 fail-closed QA` run [47416535036](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47416535036), currently pending with no job records returned yet. Related workflows for task-update commit `be1af1749ccc50303e4e32c5b7e7b9819a342d33` are also not complete: five-level structural QA [47416528995](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47416528995) has 16 jobs queued (including separate A1–C1 structural checks, desktop Chromium/WebKit and mobile Chromium/WebKit); five-level evidence/structural QA [47416528956](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47416528956) has 16 jobs queued; go-live documentary gate [47416528976](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47416528976) is queued; and adversarial fail-closed regression [47416529075](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47416529075) has its C1 job in progress and four level jobs queued. No overall PASS is claimed. The newer A1 `a` evidence files and report commit are not covered by the earlier task-update-triggered runs; the report commit's own run is pending.


## 5 December 2026 — A1 `be` exact-sense research

Added author-side evidence for review task `CEFR1000-A1-0003`:

- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-BE-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-BE-EXACT-SENSE.md`

Cambridge Learner's Dictionary search-result evidence labels the main-verb description sense A1, and separately labels existential `there is/there are` and position uses A1. It places auxiliary `be` + present participle for continuing actions at A2. Direct opening of the learner-dictionary page was unavailable; this limitation is explicit. Cambridge English Dictionary search evidence labels the description sense A1 [L]. Oxford 3000 places `be` as verb and auxiliary verb in its A1 list, but this is headword/POS corroboration only. Cambridge Grammar and British Council explain main/linking versus auxiliary uses; “beginner” is not treated as formal A1 certification.

The shortlist definition “To exist or to have a particular quality or identity” combines two A1 main-verb functions; it should not be read as covering all constructions. Current example `I want to be a teacher.` is grammatical but introduces an infinitive construction. Original candidate `Mya is a teacher.` isolates a simple present identity/occupation use. Myanmar candidate explains the grammatical function and warns that Burmese often omits an overt copula; `ဖြစ်သည်` and `ရှိသည်` are not universal one-to-one equivalents. Fluent Myanmar review remains required.

The review task received five source URLs and observation date 2026-12-05 only. English, Myanmar, example, exact-sense/CEFR and pronunciation reviews remain PENDING; reviewer assignment/identity/signature remain empty; approval remains false; editorial hold remains true. No shortlist entry was changed. No historical WordNet lineage audit, exhaustive named-entity screen or complete cross-level review is claimed.

### Actual Actions reconciliation for previous branch head

Branch head before this packet: `c1dbe4b6b4d7b90dfbcecf5ace0fdff9eb6e3d89`. Push-triggered [run 47416592382](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47416592382), run #502, concluded **failure**. GitHub returned 29 jobs: 11 success and 18 failure. All five level-specific structural jobs (A1, A2, B1, B2, C1) concluded success. Multiple author-side research-integrity jobs failed on frozen review-task blob SHA mismatches; the shared source-register job also reported evidence-note SHA/provenance/date mismatches; the A1 articles/copula/first-person audit reported current task-inventory SHA and frozen input SHA map mismatch. These are real CI failures, not grounds to weaken frozen provenance pins or infer independent approval. The current `be` packet was committed after this run and is not covered by it.

The new research JSON commit is `4eff46dd1398618f1dedcd120bdc5f6353089531`; notes commit is `2d55ad769ec4ea04c9203f8e93917c3f5305a7e4`; review-task source-pointer commit is `3ae93a26d697a37bc57962702f76d1ee1facfca6`. CI for these new commits remains unverified until associated runs complete and their jobs/logs are inspected.


### Follow-up Actions evidence for the `be` packet (5 December 2026)

Push-triggered runs associated with the research commits were checked:

- Research JSON commit `4eff46dd1398618f1dedcd120bdc5f6353089531`: [run 47426547336](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47426547336) five-level structural QA queued; [run 47426547310](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47426547310) staging structural QA queued; [run 47426547266](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47426547266) staging structural checks completed **failure**.
- Research notes commit `2d55ad769ec4ea04c9203f8e93917c3f5305a7e4`: [run 47426557413](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47426557413) independent-evidence gate completed **success** for the job “Assert authenticated evidence is missing”. This is a successful fail-closed denial check, not an approval or independent review. [Run 47426557470](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47426557470) documentary go-live gate completed **failure**.
- Review-task update commit `3ae93a26d697a37bc57962702f76d1ee1facfca6`: [run 47426597184](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47426597184) five-level structural/evidence matrix was queued at inspection; the separate source-scope guard [run 47426597013](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47426597013) was in progress.
- Current report commit `895246f08f7621ac342eaf24f7306f490956a4d5`: [run 47426624999](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47426624999) pending at inspection, with no job records returned.

Inspected the documentary gate log for run 47426557470: it reports 14 evidence-note provenance failures, including missing 40-character source/provenance SHA fields and source-register observation-date/task-source mismatches. The frozen pins were not weakened and no approvals were inferred. The structural matrix for run 47426557414 was queued at inspection; no pass is claimed from queued jobs.

Current inventory remains 200 written shortlist entries per level (1,000 total), 0 independently checked and 0 approved per level. All 1,000 remain on editorial hold. The `be` research is author-side only. The report and all new research remain on the staging branch; no main, production assets, lessons or IELTS bank were changed.


### Log-level result for A1 `be` research JSON run

[Run 47426547266](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47426547266) completed with overall **failure**. Its A1, A2, B1, B2 and C1 structural jobs all passed; the adversarial fail-closed tests and release-preflight default-deny checks also passed. The sole failed job, “Fail-closed provisional review provenance”, reported 13 evidence-note provenance failures: earlier A1 notes lacked a required explicit “not independent signoff” statement and/or a 40-character source/provenance SHA, and the A1 family task source-register date/source-lead did not match. No approval was inferred. The `be` evidence JSON commit was covered by this run, but the notes, task update and later report commits were not. The current report commit has no associated push run returned at lookup time.


## Additional A1 research — first-person singular subject pronoun I (2026-12-05)

Added author-side exact-sense source triage for review task `CEFR1000-A1-0004`:

- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-I-FIRST-PERSON-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-I-FIRST-PERSON-EXACT-SENSE.md`

Cambridge Learner's Dictionary and Cambridge Essential search-index extracts explicitly label the speaker/writer first-person singular subject-pronoun sense A1. British Council beginner grammar corroborates subject-pronoun function. Oxford corroborates the sense and I/me distinction, but no Oxford CEFR label is claimed. These observations were search-result extracts; direct publisher-page inspection is not recorded.

Editorial risks recorded: capitalise the pronoun I in all positions; keep it distinct from object me, possessive my/mine and the letter-name noun; do not assume Burmese `ကျွန်တော်` or `ကျွန်မ` is a universal one-to-one equivalent, and note that Burmese may omit an explicit pronoun when context is clear. Existing example `I am a student.` is grammatical; `I work in Singapore.` is an alternative author-side example candidate only.

The review task now carries six source URLs and observation date 2026-12-05. All independent review dimensions remain PENDING, reviewer identity/signature absent, approval false and editorial hold unchanged. No WordNet mapping or exhaustive named-entity screening is claimed.

Research file commits: `d5921ea240caa3912b24828ff7c4c5b38cb3c83d` (JSON) and `6e670bb36cf391f8ff46a9a3a97b33646ed8b905` (Markdown). Review-task commit: `80ac35d50ecec50c0883f8365f67094a1aac073a`.

### Actual CI failure snapshot reviewed

Run [47426735766](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47426735766), push run #506 on base commit `ec7e06b09220a85a6f00d1e84039f9ba574061d7`, concluded **failure**. A1–C1 structural jobs reported success where completed; multiple author-side research-integrity jobs failed, including A1 food/animal, A1 article/copula/first-person, A1 home/room, A1 locomotion and multiple A2/B1 provenance audits. One B1 structural job was still in progress in the job snapshot. This is not a green workflow. Job-log retrieval returned GitHub 404, so failure causes were not inferred or repaired from unavailable logs.

**Inventory unchanged:** A1–C1 written 200 each; independently checked 0 each; independently approved 0 each; editorial hold 1,000/1,000. This source packet does not change the shortlist or any approval flag.


## 5 December 2026 — A1 home, food and family exact-sense triage

Added an author-side nine-record research packet for existing A1 tasks **goodbye, water, food, home, mother, father, school, student, thank**:

- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-HOME-FOOD-FAMILY-EXACT-SENSE-TRIAGE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-HOME-FOOD-FAMILY-EXACT-SENSE-TRIAGE.md`

Official Cambridge Learner's Dictionary search results label the selected senses of goodbye, water (liquid), food, home (living/belonging place), mother (female parent), father (male parent), school (educational place) and student (learner) A1. The same results distinguish A2 senses for water (sea/river area) and school (time spent at school). Cambridge Dictionary results corroborate selected food, parent and water noun senses. **thank** is a material conflict: Cambridge Learner's Dictionary labels the transitive gratitude verb A2, while the provisional shortlist places it at A1. No automatic level change was made; the task remains on hold for independent adjudication.

Bilingual/editorial observations include water countability and plural waters, food C/U variation, home versus house, school place versus school-time meaning, mother/father parent nouns versus capitalised title/other POS uses, and UK student versus pupil usage. Original example candidates were recorded for reviewer consideration; no shortlist content was changed.

The nine corresponding review tasks received publisher URLs and observation date 2026-12-05. All English, Myanmar, example, exact-sense/CEFR, pronunciation, named-entity, WordNet, cross-level and unsubstantiated-CEFR reviews remain pending; reviewer identities/signatures remain empty; approvals remain false. This is author-side research, not independent verification. No WordNet mapping or exhaustive named-entity screening is claimed.

Commits: evidence JSON `e300018b0d50316b0c1569b08cc77a75333f588d`; notes `9e913cdfd57bda33386396d98f4f2d625b0c6ce5`; review-task evidence update `0ce466892104b64b519a51766eef3c2fdb427148`.

The frozen shortlist and task manifests were verified before the update: exactly 1,000 entries/tasks, 200 per level, unique headwords 1,000, all 1,000 editorial holds, zero review flags set and zero approvals. This research does not change those counts. CI for the new commits must be inspected separately; no pass is inferred from a push or from older runs.


### Actions snapshot for 5 December A1 home/food/family packet

For evidence JSON commit `e300018b0d50316b0c1569b08cc77a75333f588d`, run [47444684676](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47444684676) (five-level structural QA) and three other staging structural workflows [47444684694](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47444684694), [47444684780](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47444684780), [47444684721](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47444684721) were queued at inspection.

For notes commit `9e913cdfd57bda33386396d98f4f2d625b0c6ce5`, five-level structural run [47444690125](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47444690125), staging structural runs [47444690073](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47444690073) and [47444690041](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47444690041), structural checks [47444690022](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47444690022), and evidence gate [47444690036](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47444690036) were queued. Documentary gate [47444690076](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47444690076) was in progress; its single job had no conclusion yet.

For review-task update commit `0ce466892104b64b519a51766eef3c2fdb427148`, 15 associated workflows were found. All were queued at inspection except source-scope guard [47444695308](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47444695308), which was in progress, and documentary gate [47444695320](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47444695320), queued. The fail-closed QA [47444695459](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47444695459) had all 29 jobs queued, including separate A1–C1 structural checks and prior tranche evidence-integrity jobs. Structural selection QA [47444695377](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47444695377) had six jobs queued. No overall PASS is claimed; queued jobs are not test results.

The staging report update itself has no associated push run returned at lookup: report commit `a6ca9ec5989bea0de9e63ea553b358ec7fce29d9`. This status snapshot is limited to actual API run/job states at inspection.


## 5 December 2026 — A1 `hello` exact-sense evidence

Added an author-side research packet for existing task **CEFR1000-A1-0018**:

- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-HELLO-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-HELLO-EXACT-SENSE.md`

Cambridge Learner's Dictionary search-index evidence explicitly labels two exclamation uses A1: greeting someone and opening a telephone conversation. Cambridge's general dictionary and Oxford's entry also show attention-getting, noun, surprise and informal pragmatic uses. The A1 label is not extended to all those senses. Cambridge/Oxford pages were not directly inspected in this run; evidence access is recorded as search-index results.

Myanmar editorial risk: shortlist `မင်္ဂလာပါ` is a natural greeting in many contexts but not a universal equivalent. Telephone use may be `ဟယ်လို`; register and relationship affect natural Burmese choices. Existing `Hello, how are you?` is grammatical. Candidate `Hello, May. How are you?` correctly punctuates direct address; it remains a reviewer candidate, not a shortlist edit.

The task now has five source URLs and observation date 2026-12-05. All independent English, Myanmar, example, exact-sense/CEFR, pronunciation, named-entity, WordNet, cross-level and unsubstantiated-CEFR reviews remain pending; reviewer identity/signature absent; approval false; editorial hold unchanged. No WordNet mapping or exhaustive named-entity screening is claimed.

Commits: evidence JSON `3270d6193f537dfa38ff96a9271f44aa722f9c1e`; notes `86859c1952cb943981fda7f67509aaec8fdb6fe4`; review-task update `783774de448c7cefd8013ba6103faa262be73aa3`.

### Actions status for this evidence

For JSON commit `3270d6193f537dfa38ff96a9271f44aa722f9c1e`, runs [47454026362](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47454026362), [47454026329](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47454026329), [47454026346](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47454026346) and [47454026404](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47454026404) were **queued** at inspection. For notes commit `86859c1952cb943981fda7f67509aaec8fdb6fe4`, runs [47454028661](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47454028661), [47454028763](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47454028763), [47454028664](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47454028664), [47454028710](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47454028710), [47454028674](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47454028674) and [47454028720](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47454028720) were **queued**. Review-task commit `783774de448c7cefd8013ba6103faa262be73aa3` returned no associated push runs at lookup. Queued is not PASS; no green CI claim is made for this packet.

The inventory remains unchanged: written 200 per level; independently checked 0 per level; independently approved 0 per level; editorial hold 1,000/1,000. The separate author-side AI register figures above remain distinct and do not count as independent verification.


### Additional actual CI job/log inspection — prior staging run

Run [47444695459](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47444695459) completed with multiple failures. The five structural jobs A1, A2, B1, B2 and C1 all concluded **success**; the run as a whole was not green. Several tranche/source-integrity jobs failed. I inspected the full log for A1 family/relationship job **145431043727**: 23 of 25 tests passed; two failed because the frozen task snapshot for `family`, `mother` and `father` no longer matched the current task source URL/date/provenance fields. The validator explicitly rejected the changed pre-existing snapshots. This indicates a provenance-fixture/reconciliation problem, not a reason to weaken the frozen-source checks. No test or pin was bypassed in this run; remediation requires reconciling the expected snapshots against the authoritative historical packet and preserving the audit trail.

This failure is separate from the new `hello` packet. Its associated workflows remain queued as listed above. No claim of overall CI success is made.


### Additional A1 source research — 5 December 2026

Added a seven-record author-side exact-sense packet for **he, she, my, your, yes, no, please**. Cambridge Learner's Dictionary directly labels the selected A1 senses for he/she/my/yes/no/please; Oxford word-list evidence supports A1 for your and yes. The packet records source URLs, observation date, sense boundaries, Burmese register/pragmatic cautions and example review notes. Important distinctions: `yes` contradiction of a negative statement is A2; `no` agreement with a negative statement and `Oh no!` surprise are A2; `no` determiner is a separate A1 POS; `please` verb is B1; `my` is a determiner before a noun, while `mine` is the pronoun; `your` is not `yours`. All seven tasks remain pending, with reviewer identity/signature null and approval false. Historical WordNet and named-entity screening remain incomplete. The shortlist remains unchanged and all editorial holds remain in force.

Research files:
- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-PRONOUN-POSSESSIVE-RESPONSE-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-PRONOUN-POSSESSIVE-RESPONSE-EXACT-SENSE.md`


## CI findings for the 5 December A1 seven-record research integration

- [Run 47457729774](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47457729774) — **failure**. Five CEFR structural jobs (A1, A2, B1, B2, C1) passed; fail-closed adversarial tests passed; release preflight passed. The provisional evidence-note provenance job failed on 19 pre-existing note/source-register issues: missing observation date or 40-character source/provenance SHA in older A1 notes, missing explicit non-independent-signoff language in two older notes, and source-register/task date mismatches for A1 tasks 0021 and 0024. No approval was inferred. The newly added seven-record packet was not identified as a failing target in this log; its Markdown note now explicitly pins the 40-character shortlist blob SHA and states it is not independent signoff.
- [Run 47457733535](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47457733535) — documentary launch gate **failure**; detailed job conclusion is consistent with missing release evidence. 
- [Run 47457733781](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47457733781) — authenticated-evidence-missing assertion was still in progress at inspection; no conclusion claimed.
- Review-task commit `bb900ffb03a7524ac3fcd7e14a8f6fb5593112a1` has 15 workflow runs queued/in progress across independent-evidence, level structural, source-scope, fail-closed and AI-register checks at inspection. These are not PASS results.
- Report commit push lookup returned no run at inspection. Do not treat the absence of a run as a successful check.

The earlier evidence-note provenance failures remain open. They must be repaired against frozen source/task provenance rather than weakening validators or rewriting historical observations. The new packet does not claim CI success until its own associated jobs complete.


## Additional A1 exact-sense research — adult-person nouns (5 December 2026)

Added dated author-side evidence leads for **man** (task `CEFR1000-A1-0056`) and **woman** (task `CEFR1000-A1-0086`). Cambridge Learner's Dictionary search-index results label the selected count-noun senses A1: “an adult male human” and “an adult female person”. Oxford 3000 lists both as A1 nouns, but this is headword/POS corroboration only. Cambridge separately marks a collective/humanity use of `man` B2 and also records informal partner and generic uses of `woman`; these must not be conflated with the selected A1 senses.

Research files:
- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-ADULT-PERSON-NOUNS-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-ADULT-PERSON-NOUNS-EXACT-SENSE.md`

Candidate wording/examples for independent review: `An adult male person.` / `အရွယ်ရောက်ပြီးသော အမျိုးသားတစ်ဦး။` / `A man is waiting outside.`; and `An adult female person.` / `အရွယ်ရောက်ပြီးသော အမျိုးသမီးတစ်ဦး။` / `A woman is waiting outside.`. These are author-side candidates, not accepted translations or approved examples. Cambridge page content was obtained from search-index extracts, not direct page inspection in this run. Historical WordNet provenance remains unmapped; exhaustive named-entity screening remains incomplete.

The two task records now carry their source URLs and observation date. All review dimensions remain `PENDING`; reviewer identity/signature remain null; approval remains false. The provisional shortlist and level allocations were not changed. All 1,000 remain on editorial hold.


## Additional A1 article research — 5 December 2026

Added an author-side exact-sense packet for **a** (task `CEFR1000-A1-0001`): `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-ARTICLE-A-EXACT-SENSE.json` and companion Markdown. Cambridge Learner's Dictionary search-index evidence labels the selected singular non-specific determiner sense A1 and separately labels an action-noun construction A2. Cambridge Grammar corroborates discourse specificity and sound-based a/an selection. Direct dictionary-page verification is not claimed. Editorial triage recommends clarifying singular countability, avoiding mechanical Burmese insertion of `တစ်`, and keeping action-noun, alphabet-letter, musical-note, grade and each/per uses distinct. Candidate example: `I saw a bird in the garden.` All comments are author-side proposals, not independent review. Task `CEFR1000-A1-0001` now records dated source leads; every review dimension remains PENDING, reviewer identity/signature null, approval false and editorial hold unchanged. No shortlist entry was altered.


## Additional substantive A1 research — `a` article (5 December 2026)

A dated exact-sense addendum was added for task `CEFR1000-A1-0001`:

- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-A-ARTICLE-EXACT-SENSE-ADDENDUM.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-A-ARTICLE-EXACT-SENSE-ADDENDUM.md`

Cambridge Learner's Dictionary explicitly labels the selected first-mention/non-specific singular-count-noun determiner sense A1. It distinguishes separate A1 one/each/type senses and A2 action-noun/two-noun uses. British Council grammar references corroborate indefinite reference, countability and sound-based a/an choice; BBC Learning English provides additional grammar context but is not treated as CEFR certification.

Editorial risks recorded: Myanmar has no single obligatory equivalent article, so mechanically translating every `a` as `တစ်ခု/တစ်ယောက်` can be unnatural; a/an selection depends on sound rather than spelling; and the example candidate `I saw a dog near the gate.` uses a contextually identifiable `the gate`. Suggested Myanmar wording and example remain candidates for human review, not approved copy.

The review task gained four source URLs and the addendum pointer. Its English, Myanmar, example, exact-sense CEFR and pronunciation reviews remain PENDING; reviewer identity/signature remain null; approval remains false; editorial hold remains true. No historical WordNet lineage or exhaustive named-entity screening is claimed.

The addendum pins the shortlist blob `475e68ae17ab97bd937e73e5ce4794e0dcd76551` and review-task blob `654eda4aa868f33133533d0b2ab03629137c63d8` observed before this update. This is author-side research only, not independent verification.


## CI execution for 5 December A1 `a` addendum

The research JSON commit `b5d3dd6ac063adb049ff4159d3bd9de97bf8d18f` triggered runs `47476877838`, `47476877743`, `47476877669` and `47476877675`; all were **queued** when checked. The research-notes commit `f8a10bee56e567be79d02bf7a59a1e698bdb8594` triggered `47476879365`, `47476879275`, `47476879273`, `47476879346`, `47476879271` (queued) and `47476879293` (in progress). The latter had one in-progress `documentary-launch-gate` job (`145538330297`); no conclusion/log completion was available.

The review-task commit `70ff357804f18e45ff6deba0ec4ea14feeef5ddb` triggered 15 workflows: `47476897936`, `47476897991`, `47476898204`, `47476898150`, `47476897940`, `47476898001`, `47476897995`, `47476897956`, `47476898028`, `47476898007`, `47476898019`, `47476897898`, `47476898089`, `47476898106`, and `47476897962`. Fourteen were queued; `47476897936` was in progress with one in-progress AI review-register integrity job (`145538389069`). No final job conclusions were available. The staging-report commit `cd5305076f55980c320de834639419cc70731a54` had no associated push runs returned by the connector at check time. **No new CI PASS is claimed for this addendum.**


## Fresh CI verification — 5 December 2026, 13:15 SGT

The current branch head at inspection was `ecd2915b19c418f36233e10d5c0f9739bc731adb`. Its push workflow [47476925931](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47476925931) completed with **failure**. The five level-structure jobs all passed (A1, A2, B1, B2, C1); this does not make the overall workflow successful.

Job-log inspection found repeated frozen-provenance boundary failures after the review-task JSON blob changed. Examples:
- A2 cross-publisher job 145539406144: 47 adversarial tests passed, then audit failed with `actual task blob SHA mismatch`.
- B1 foundational level/sense job 145539406168: 16/17 tests passed; baseline failed with `packet-era/current review-task SHA boundary mismatch`.
- B1 cross-publisher job 145539406482: 2 tests failed because its pinned review-task blob SHA no longer matches.
- C1 racism/B2 conflict job 145539406503: tests passed, audit failed with `frozen review-task blob SHA mismatch`.
- Other source-packet audits in this run also failed for the same stale task-blob pin pattern. These are provenance-integrity failures, not grounds to weaken frozen-source checks.

**Repair decision:** no frozen SHA pins were rewritten or relaxed in this run. Each packet needs an explicit, reviewed migration strategy that distinguishes its original task snapshot from the current task manifest, preserving both hashes and proving the exact task identity; until then the fail-closed failures remain valid blockers. This report update itself does not imply a passing run.

Inventory remains unchanged: A1–C1 each 200 written, 0 independently checked, 0 independently approved; total 1,000 written, 0 checked, 0 approved. All shortlist entries remain on editorial hold. No review/approval flags were promoted. George/Emma complete audio and real listening signoff, physical iPhone Safari evidence, final browser/mobile regression, hosting measurements, preservation receipt and production deployment remain unverified. Staging only; no merge or publication.


## Substantive research added — 5 December 2026: A1 `stand` exact-sense conflict

Research packet:
- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-STAND-EXACT-SENSE-CONFLICT.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-STAND-EXACT-SENSE-CONFLICT.md`

Task `CEFR1000-A1-0197` remains unchanged and pending. The shortlist's A1 verb sense (“to be upright on your feet”; example `I stand near the door.`) conflicts with Cambridge Learner's Dictionary, which labels the exact ON FEET sense A2. Oxford 3000 lists `stand v.` at A1, but that is headword/POS-level evidence and does not independently settle the exact sense. The Cambridge learner page was not directly opened; its indexed extract is explicitly labelled as such. Oxford CEFR methodology, Cambridge general-dictionary sense boundaries and BBC Learning English meaning notes are recorded as supporting context, not substituted CEFR proof.

Editorial candidates: English “To be upright on your feet”; Myanmar `မတ်တတ်ရပ်နေသည်။`; original example `I stand near the door.` The example is grammatical in the present simple, but its habitual/general context should be clear. The Myanmar gloss is more precise than bare `ရပ်သည်`, which can also mean stop/cease. Human fluent-Myanmar and independent exact-sense adjudication remain pending. No WordNet mapping or exhaustive named-entity clearance is claimed. The provisional shortlist and task flags were not changed.

Sources observed 2026-12-05: Cambridge Learner's Dictionary https://dictionary.cambridge.org/dictionary/learner-english/stand ; Oxford 3000 https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/The_Oxford_3000_by_CEFR_level.pdf ; Cambridge general dictionary https://dictionary.cambridge.org/dictionary/english/stand ; BBC Learning English https://downloads.bbc.co.uk/learningenglish/eiam/unit-2/210412_5_ways_to_use_stand_as_a_verb.pdf ; Oxford CEFR methodology https://www.oxfordlearnersdictionaries.com/about/wordlists/cefr.html .

## Actual CI audit — run 47476925931

[Run 47476925931](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47476925931) completed with overall failure. All five level-specific structural jobs (A1, A2, B1, B2, C1) passed. Several research-integrity jobs failed against frozen provenance snapshots; examples confirmed from decoded job logs:

- B2 publisher-level/exact-sense integrity: 43 tests; 3 failures/errors. The validator expects `packet_path` while the current author-side evidence-update records do not expose that key, and the frozen review-task SHA pin is stale.
- A2 noun/function-word integrity: 54 tests; 1 failure because expected review-task blob SHA `b69eb17ce4bef363c774024439c2e2f928e68500` differs from current blob SHA `7960ed7d16628deda149f3863bc7223a346bb2c3`.
- A1 articles/copula/first-person integrity: 17 tests; baseline fails because frozen review-task inventory SHA and frozen input SHA map no longer match current task inventory.
- A1 family/relationship integrity: 25 tests; source snapshot tests fail because existing family/mother/father task source URLs/dates/provenance differ from frozen snapshots.

These are provenance/validator integration failures, not evidence that the vocabulary entries are approved. Frozen pins have not been weakened. The latest research packet intentionally leaves the existing task snapshot untouched to avoid silently rewriting prior source history. Structural success does not clear source-integrity failures or release gates.

## Inventory and blockers reaffirmed

| Level | Written | Independently checked | Approved |
|---|---:|---:|---:|
| A1 | 200 | 0 | 0 |
| A2 | 200 | 0 | 0 |
| B1 | 200 | 0 | 0 |
| B2 | 200 | 0 | 0 |
| C1 | 200 | 0 | 0 |
| **Total** | **1,000** | **0** | **0** |

All 1,000 remain on editorial hold. George/Emma final audio and real listening signoff, physical iPhone Safari evidence, final browser/mobile regression, GitHub Pages capacity measurements, production asset preservation receipt and confirmed deployment remain release blockers. No production branch or asset was modified.


## Follow-up CI verification for the 5 December research commits

The A1 `stand` research files were added in commits `597a4cda03a40632e2d7270fc15d52ac95421885` (JSON) and `bc5cdbe133eb9b48fa7eadbd403ce51855e5126f` (notes). Their push workflows were looked up by exact commit SHA:

- [47487657011](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47487657011) — staging structural checks completed with overall **failure**. All five level-specific structural jobs passed; adversarial fail-closed checks and release-preflight default-deny checks passed. The separate provenance validator failed with 20 pre-existing evidence-note/source-register issues.
- [47487659370](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47487659370) — authenticated-evidence-missing assertion **success**; this is a controlled denial, not a release pass.
- [47487659383](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47487659383) — documentary launch gate **failure** at author-side evidence-note provenance validation.
- [47487657248](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47487657248), [47487657050](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47487657013) — structural workflows queued at the time checked.
- Report update commit `b41139ec4c38ccbe1d065180f737de25509a7b4f` triggered [47487695984](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47487695984), fail-closed QA, queued at the time checked; no conclusion inferred.

Decoded provenance logs identify the same 20 blockers: missing observation date/source SHA/non-independent-signoff wording in older notes, and source URL/date mismatches for A1 tasks `CEFR1000-A1-0021` and `CEFR1000-A1-0024`. These must be reconciled against the actual historical source snapshots; frozen assertions have not been bypassed. The new `stand` packet includes an observation date, exact source URLs, both frozen input SHAs and an explicit non-independent status.

The independent-evidence gate remains blocked by absent genuine signoffs. Structural success is not editorial verification.


## Substantive research added — 5 December 2026: A1 `book` reading noun exact sense

Research packet:
- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-BOOK-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-BOOK-EXACT-SENSE.md`

Task `CEFR1000-A1-0030` received dated author-side source leads only. Cambridge Learner's Dictionary explicitly labels the TEXT noun sense A1 and defines it as pages fastened together in a cover for people to read. Cambridge English Dictionary independently displays the TEXT noun sense as A1 [C] and separates other meanings: the C2 IN COVER collection sense, plural accounting books and booking-related verb senses. Oxford 3000 lists `book n.` at A1, but this is headword/POS corroboration rather than exact-sense adjudication.

Editorial candidates: “A set of pages fastened together inside a cover, for people to read”; Myanmar `စာအုပ်`; original example “I read a book before bed.” The example uses present simple with a singular count noun and indefinite article and selects the reading sense. Cambridge's separate FOR WRITING sense must not be silently merged into this entry. Myanmar gloss and whether the writing sense belongs in the eventual learner entry require fluent human review. No WordNet lineage or exhaustive named-entity clearance is claimed.

Sources observed 2026-12-05:
- Cambridge Learner's Dictionary: https://dictionary.cambridge.org/dictionary/learner-english/book
- Cambridge English Dictionary: https://dictionary.cambridge.org/dictionary/english/book
- Oxford 3000: https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/The_Oxford_3000_by_CEFR_level.pdf
- Cambridge English Unlimited A1 Starter sample (curriculum context only): https://oxico.sk/lg/aj/assets/ukazky/english_unlimited_0.pdf

The source observations came from indexed publisher results in this run; no independent human verification is claimed. Task review dimensions remain PENDING, reviewer identity/signature null, approval false, and editorial hold unchanged. The task source register now records the four URLs and observation date.

## Actual Actions audit — run 47487746965

[Run 47487746965](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47487746965) completed **failure** on head SHA `3c79e3162a6bd7ce66854ecc004e27ffa66d07ad`. Job conclusions were read from the run's jobs endpoint:
- All five CEFR structural jobs: PASS.
- Whole-manifest structural checks: PASS.
- Human evidence and production release gates: FAIL (expected fail-closed because genuine signoffs and production evidence are absent).
- Several historical source-integrity jobs failed, including A1 articles/copula, family, home/room, body-part, locomotion/daily verbs, school/study, food/animal and common verbs; plus A2, B1 and B2 historical provenance suites.
- C1 second-pass, C1 common-word, B2 core and B2 second-tranche research integrity jobs passed.

This run predates the new `book` packet and task update; it does not verify them. Historical provenance failures remain unresolved; frozen source pins have not been weakened. The whole-manifest structural pass does not constitute editorial approval or release readiness.

## Inventory and release blockers

| Level | Written | Independently checked | Approved |
|---|---:|---:|---:|
| A1 | 200 | 0 | 0 |
| A2 | 200 | 0 | 0 |
| B1 | 200 | 0 | 0 |
| B2 | 200 | 0 | 0 |
| C1 | 200 | 0 | 0 |
| **Total** | **1,000** | **0** | **0** |

All 1,000 remain on editorial hold. George/Emma complete audio generation and actual listening signoff, browser/mobile regression, physical iPhone Safari evidence, GitHub Pages hosting measurements, production asset preservation receipt and confirmed production deployment remain unverified. No production branch/assets were changed; no merge or publication.


## Additional A1 exact-sense research — teacher (5 December 2026)

Added author-side evidence packet for existing task `CEFR1000-A1-0028`:
- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-TEACHER-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-TEACHER-EXACT-SENSE.md`

Cambridge Learner's Dictionary labels the occupational count-noun sense A1 (“someone whose job is to teach in a school, college, etc.”); Cambridge general and Essential British entries corroborate the A1 label. Oxford's occupational definition and A1 Education/Jobs topic tags provide semantic/topic corroboration only, not a standalone exact-sense CEFR label. The current shortlist definition (“A person who helps students learn.”) is broader than the occupational sense. An editorial candidate is “A person whose job is to teach, especially in a school.” Myanmar candidate `ဆရာ၊ ဆရာမ` needs fluent human review for register, naturalness, gender inclusivity and school/college scope. Existing example “The teacher is friendly.” is grammatical but assumes an identifiable teacher; original candidate “Our teacher speaks slowly.” has correct present-simple agreement and a clear possessive determiner. No shortlist content or CEFR allocation was changed.

Observation date: 2026-12-05. Source URLs are recorded in the packet and task `CEFR1000-A1-0028`. Search-index publisher extracts were used; direct independent human page verification is not claimed. No WordNet mapping or exhaustive named-entity clearance is claimed. All review dimensions remain PENDING, reviewer identity/signature null, approval false and editorial hold true.

## Current status after this research

| Level | Written | Independently checked | Approved |
|---|---:|---:|---:|
| A1 | 200 | 0 | 0 |
| A2 | 200 | 0 | 0 |
| B1 | 200 | 0 | 0 |
| B2 | 200 | 0 | 0 |
| C1 | 200 | 0 | 0 |
| **Total** | **1,000** | **0** | **0** |

This research is an author-side evidence lead, not independent review. All 1,000 entries remain on editorial hold. Audio/listening, final browser/mobile regression, physical iPhone Safari, hosting measurements, production preservation and deployment remain release blockers.


## Actions audit after A1 teacher research — 5 December 2026

Actual push-triggered workflow checks for the current staging branch:

- [Run 47498435668](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47498435668): all five level structural jobs (A1–C1) **PASS**. The AI review source-binding integrity job **FAIL**; the AI staging assertion and final release gate were skipped. This is not a release pass.
- [Run 47498435666](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47498435666): A2 world-evidence integrity **PASS**.
- [Run 47498435624](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47498435624): authenticated independent evidence missing assertion **PASS** (correctly confirms no authenticated approval evidence).
- [Run 47498435604](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47498435604): AI review-register integrity **FAIL** at the frozen-input/source-binding validator; dependent adversarial and tranche checks were skipped.
- [Run 47498435851](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47498435851): approved-1000-scope-only guard **FAIL**. Do not bypass or weaken this frozen scope assertion.
- [Run 47498403039](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47498403039): documentary launch gate **FAIL**. Actual log records 21 provenance failures: 16 missing note metadata/signoff-boundary items plus four source-register mismatches for A1 tasks 0021 and 0024, and the associated note date/SHA defects. It still correctly reports release blocked.
- [Run 47498435656](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47498435656), [47498435645](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47498435645), [47498435933](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47498435933) and [47498435926](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47498435926): parallel structural, fail-closed and adversarial jobs were queued at inspection time; no result inferred.
- [Run 47498436145](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47498436145): documentary launch gate queued; no result inferred.

The 21 provenance failures are pre-existing packet/source-register defects in the checked-out commit; this teacher packet itself now carries its observation date, frozen shortlist SHA, task snapshot SHA and explicit non-independent-signoff statement. The task update and report commits trigger fresh checks; those checks must be read separately before any PASS is claimed.


## Additional A1 research added — `school` (5 December 2026)

A source-observed exact-sense packet was added for task `CEFR1000-A1-0027`:

- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-SCHOOL-PLACE-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-SCHOOL-PLACE-EXACT-SENSE.md`

Cambridge Learner's Dictionary explicitly labels the PLACE noun sense A1 and distinguishes the TIME/period sense as A2. Cambridge English and Essential British corroborate the place sense as A1. Oxford's entry separates the place sense from the uncountable school-period sense and marks Buildings A1; Oxford's CEFR methodology explains that CEFR grades language skills and that Oxford aligns its vocabulary lists as learner guidance, rather than assigning a CEFR grade to every individual word. The Oxford topic marker is therefore contextual corroboration, not exact-sense proof.

Editorial candidates (not approvals): English `A place where children go to be educated.`; Myanmar `ကျောင်း`; original example `Our school is near my home.`. The current definition `A place where children learn.` is understandable but broader than the selected education-place sense. The Myanmar gloss is concise and natural but still requires fluent Myanmar review. The example is grammatical and selects the place sense. The A2 school-time sense must remain separate. Named-school screening and historical WordNet lineage remain unverified.

Observation date: 2026-12-05. Publisher results were observed through search-index extracts, not direct page inspection. Source URLs and this limitation are recorded in the packet and task `CEFR1000-A1-0027`. Review dimensions remain PENDING, reviewer identity/signature null, approval false and editorial hold true.

Research/task commits: `04c57cbc8c8feb282d30e7aad4155b55b30b3d3d` (review-task source leads), `a9556be24216c2db43f0ee8e7fd1d627704a9b60` (JSON packet), `b867ae74f93101b1c138b9fbdbe38e21ffb7fb0c` (research notes).

### Actions triggered by these changes

For review-task commit `04c57cbc8c8feb282d30e7aad4155b55b30b3d3d`, push runs `47505250801`, `47505250784`, `47505250746`, `47505250729`, `47505250792`, `47505250803`, `47505250736`, `47505250738`, `47505250885`, `47505250875`, `47505250725`, `47505250732`, `47505250744`, `47505250722`, and `47505250848` were found. At observation, most were queued, `47505250725` was in progress, A2 evidence integrity runs `47505250744` and `47505250848` had succeeded, while source-scope guard `47505250732` and go-live evidence QC `47505250722` had failed. The new packet JSON commit triggered queued structural runs `47505282367` and `47505282370`; no run was returned for the Markdown-only commit. These are not final results for the latest branch head; no new all-green workflow is claimed.


## Fail-closed audit fixture repair — 5 December 2026

Run `47505250732` exposed a real self-test defect in `tools/audit_cefr_1000_shortlist.py`: its “unverified source observation date” mutation changed one valid ISO date to another valid ISO date, while the validator correctly checks date format rather than claiming that a different valid date is unverified. The mutation therefore unexpectedly passed. The test fixture was corrected to use `not-a-date`, which tests the validator's actual contract without weakening validation. Commit: `68b800404fe3055e681c1c64946b3dc23dfb52e1`. This is a fixture correction only; a new Actions run for that commit was not returned at the time of this report, so the repair is **not yet CI-verified**.

Run `47505250725` (release-gate adversarial regression) completed its five level-specific fail-closed jobs successfully: A1, A2, B1, B2 and C1. This verifies those structural/negative-test lanes only, not documentary provenance or release readiness.

The source-scope guard failure `47505250732` was also inspected: its self-test failed at the “unverified source observation date” mutation above. The documentary go-live run `47505250722` failed its provenance validator with 20 issues: missing dates, missing 40-character source/provenance SHAs, missing explicit non-independent-signoff statements, and source-register/date mismatches for A1 tasks `0021` and `0024`. The provisional inventory integrity step passed and explicitly reported that independent review, audio listening, iPhone and deployment were not verified. Those historical provenance issues remain unresolved; the new `school` packet does not repair unrelated historical notes.


## Additional substantive A1 research — `family` related-people noun (5 December 2026)

New packet:
- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-FAMILY-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-FAMILY-EXACT-SENSE.md`

Task `CEFR1000-A1-0024` now records dated author-side source leads. Cambridge Learner's Dictionary search-index evidence labels the related-people noun sense A1 and distinguishes the children-only sense at B1. Cambridge's general entry separates the A1 social-group sense from biological taxonomy and groups of similar things. Oxford corroborates the parents-and-children sense and gives an A1 Family and relationships topic tag; this is not treated as standalone exact-sense CEFR certification. Cambridge English's Young Learners handbook lists family in Pre-A1 Starters as curriculum context only.

Editorial review identifies that the existing definition “Parents, children and other relatives.” leaves relatedness implicit and may over-focus on a nuclear-family structure. Candidate definition: “A group of people who are related to each other, especially parents and children.” Myanmar candidate remains “မိသားစု”; the English qualifier “especially” should not be lost by narrowing the meaning. Candidate original example: “I love my family.” This avoids collective-noun agreement variation in “My family lives/live here”. British English may use singular or plural agreement according to whether the group or its members are foregrounded; American English generally favours singular agreement.

Cambridge and Oxford dictionary observations were search-index results; direct publisher-page verification was not confirmed. No historical WordNet lineage or exhaustive named-entity clearance is claimed. The task's reviewer identity/signature remain null, every review dimension remains PENDING, approval remains false, and editorial hold remains in place. The provisional shortlist was not modified. The source-lead task count is now A1 33 / total 146; these remain research leads, not independent checks.


## 5 December 2026 — A1 `that` exact-sense source addendum

Task `CEFR1000-A1-0009` now has dated author-side source observations for the demonstrative determiner only. Cambridge Learner's Dictionary explicitly labels the already-discussed/seen and not-near determiner senses A1; it separately labels the that-clause conjunction A2 and relative-clause use B1. Cambridge English Dictionary separates demonstrative determiner A1, relative pronoun B1 and degree adverb B2. The packet retains these POS/sense boundaries and does not apply the A1 label to all uses of `that`.

- Packet: `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-THAT-DETERMINER-EXACT-SENSE.json` and matching Markdown.
- Review task update commit: `5af31ad54b3dee84b5608c2bbe82ff86d18e5e97`.
- Review fields remain PENDING; reviewer identity/signature null; approval false; editorial hold true.
- Sources are author-side publisher observations; not independent review. Myanmar register, pronunciation, WordNet lineage and exhaustive named-entity checks remain open.

### Corrected author-side source-lead inventory

Recounting the current 1,000-task JSON gives source-URL-bearing tasks A1 63, A2 16, B1 15, B2 23, C1 59 (**176 total**), with unique URLs by level A1 146, A2 22, B1 16, B2 45, C1 95 (**324 level-counted unique URLs; URLs shared across levels may be counted more than once**). These are author-side leads only, not independent checks. The earlier table's A1 33 / total 146 is stale and should not be used as the current inventory.

### Actual Actions status for review-task commit

Commit `5af31ad54b3dee84b5608c2bbe82ff86d18e5e97` triggered six workflows, all **queued** when checked: 
- [AI review-register integrity — 47520104300](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47520104300)
- [AI-reviewed release readiness — 47520104234](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47520104234)
- [Five-level structural QA — 47520104256](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47520104256)
- [Review-selection structural QA — 47520104251](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47520104251)
- [Independent evidence gate — 47520104285](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47520104285)
- [Staging structural checks — 47520104278](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47520104278)

No result is claimed until actual job conclusions and logs are inspected. Inventory remains 200 written per level, 0 independently checked and 0 approved. Release remains staging hold.


## Actions log inspection — 5 December 2026 (run 475201)

The queued runs for review-task commit `5af31ad54b3dee84b5608c2bbe82ff86d18e5e97` were inspected after execution began:

- [AI review-register integrity 47520104300](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47520104300): **FAILURE**. Log: frozen `review_tasks_blob_sha` and `source_register_blob_sha` mismatch. The validator's expected hashes are stale relative to the changed source files; do not weaken or bypass the frozen-input guard.
- [AI-reviewed release readiness 47520104234](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47520104234): AI source-binding/no-approval job **FAILURE** for the same frozen review-task/source-register SHA mismatch. A1, B1, B2 and C1 structural jobs **SUCCESS**; A2 was still in progress when inspected. Final release gate has not passed.
- [Five-level structural QA 47520104256](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47520104256): A1 pronoun/determiner research-integrity job **FAILURE** because the current review-task blob SHA differs from the audit's pinned `CURRENT_TASKS_SHA`. C1 fourth-tranche audit also **FAILURE** because its pinned shortlist/review-task blob SHA no longer matches. Several parallel structural and audit jobs were still queued.
- [Review-selection structural QA 47520104251](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47520104251): A2 job in progress; other level jobs queued at inspection. No overall result claimed.
- [Independent evidence gate 47520104285](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47520104285): **SUCCESS** for its negative assertion that authenticated independent evidence is missing. This confirms fail-closed behaviour, not approval.
- [Staging structural checks 47520104278](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47520104278): provisional provenance job **FAILURE**; adversarial and default-deny tests **SUCCESS**; A2 structural **SUCCESS**; other structural jobs were in progress/queued. Its C1 historical audit log reports 22 provenance failures, including missing dates, missing 40-character source/provenance SHAs, missing explicit non-independent-signoff wording, and source-register/task mismatches for A1-0021 and A1-0024.

The failures are integrity/provenance maintenance work, not evidence that entries are approved. Historical pin updates must be made deliberately with corresponding tests and exact source snapshots; no pin or gate was relaxed in this run. The new `that` note now has an explicit date, frozen shortlist SHA, task-register SHA, author-side-only declaration and non-approval statement, but the broader historical audit still needs repair.

**Current release inventory remains:** A1 200 written / 0 independently checked / 0 approved; A2 200 / 0 / 0; B1 200 / 0 / 0; B2 200 / 0 / 0; C1 200 / 0 / 0. All 1,000 remain on editorial hold.


## Additional substantive A1 research — `on` surface/contact preposition (5 December 2026)

A dated author-side packet was added for `CEFR1000-A1-0033`: `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-ON-SURFACE-EXACT-SENSE.json` and its Markdown companion. Cambridge Learner's Dictionary's indexed publisher entry labels the SURFACE preposition sense A1 and separately labels PLACE, RECORDING/PERFORMANCE and MONEY/TIME senses A2; SUBJECT, NEXT TO and USING senses B1; and TOUCHING and FOOD/FUEL/DRUG senses B2. Cambridge English Dictionary's indexed entry corroborates A1 ABOVE/CONNECTED senses. The British Council A1-A2 grammar page was retrieved and read; it explains `on` for a surface and contrasts `in` (inside a larger space) and `at` (point/activity location). Cambridge English Young Learners 2025 list includes `on` among A1 Movers prepositions, but this is curriculum corroboration only.

Editorial candidates: English “Touching the surface of something, or supported by it”; Myanmar explanatory candidate “မျက်နှာပြင်ပေါ်တွင် ထိလျက် သို့မဟုတ် တင်ထားလျက်ရှိသည်”; original example “The keys are on the table.” The Myanmar phrase may be too formal/long for a beginner gloss; fluent review remains required. Cambridge learner evidence is a search-index extract, not confirmed direct page inspection. The packet explicitly separates other CEFR-labelled senses and makes no WordNet or exhaustive named-entity claim. No shortlist or review/approval fields were changed.

## Current source-lead inventory correction (5 December 2026)

A fresh parse of the current review-task register finds 200 tasks per level and source-URL-bearing task counts A1 63, A2 16, B1 15, B2 23, C1 59 (**176 total**). The earlier table in this report showing A1 33 / total 146 is stale historical data; use this corrected count. These are author-side research leads, not independent checks. The current task register pins shortlist blob `475e68ae17ab97bd937e73e5ce4794e0dcd76551`, matching the current shortlist blob. Current review-task blob before this packet: `4f0acd4f79ae10e8eaaf1feb0f64040545240193`.

The current shortlist independently parses to exactly 200 entries and 200 unique (case-folded headword + POS) pairs in each of A1, A2, B1, B2 and C1. This is a structural snapshot only; it does not establish approved-manifest status or independent lexical review.

**Current inventory remains:** A1 200 written / 0 independently checked / 0 approved; A2 200 / 0 / 0; B1 200 / 0 / 0; B2 200 / 0 / 0; C1 200 / 0 / 0. All 1,000 remain on editorial hold. No production deployment is authorised until all required independent, audio, browser/mobile, physical iPhone, hosting and preservation gates are genuinely evidenced.


## Actual Actions inspection — run 47522825012 (5 December 2026)

For report commit `4474015d2c732fb6aaa81698ecf758e79e982f00`, the fail-closed QA workflow `47522825012` was inspected at job and log level. At inspection it remained in progress with many jobs queued. Completed results included:
- B1 foundational exact-sense research integrity: SUCCESS.
- C1 publisher-level/exact-sense conflict integrity: FAILURE — tests report stale current review-task blob SHA and post-research task SHA assertions.
- B1 early-tranche source/AI-HOLD integrity: FAILURE — packet-era/current shortlist-task SHA boundary assertion.
- A2 foundational noun/polysemy integrity: FAILURE — pinned task blob SHA mismatch (24 tests passed before the audit step failed).
- C1, B1 and A2 failures are frozen-input/provenance pin mismatches; do not relax the assertions or infer any lexical approval.
- A1 common-verb audit and A1/A2/B1/B2/C1 structural jobs were still queued at inspection; B2 third-tranche audit was in progress. No overall workflow success is claimed.

Earlier run `47522799856` for the new A1 `on` packet commit `986d548618c17c7ff344bbcd2fddc63704fd3682` had all five A1–C1 structural jobs SUCCESS and adversarial/default-deny jobs SUCCESS, but its evidence-note provenance job FAILED. Its log initially identified the new `on` note as missing a 40-character source/provenance SHA; that note was subsequently amended with the frozen shortlist SHA and explicit non-independent scope in commit `7484c39238beeccac29639eaf30a49de8d27205c`. No rerun confirming that note-level repair has yet been observed. The same failed validator identified historical missing SHA/date/non-independent-scope metadata and source-register date mismatches for A1-0021 and A1-0024; these remain open.

Run `47522802855` documentary-launch-gate FAILED with 21 provenance failures, including the above historical issues and the original A1 `on` note's missing SHA. Run `47522802906` SUCCESS only for the negative assertion that authenticated independent evidence is absent; this is fail-closed behaviour, not approval. Run `47522825012` was still in progress when this report snapshot was prepared.


## Substantive A1 research added — 5 December 2026: `an`

Review task `CEFR1000-A1-0002` received a dated author-side evidence addendum. The frozen shortlist itself was not changed.

- Cambridge Learner's Dictionary search-index evidence labels the selected determiner sense A1 and defines `an` as the form used instead of `a` before a vowel sound. Cambridge US learner/general entries corroborate. These are publisher search-index observations, **not direct-page inspections**.
- British Council LearnEnglish beginner grammar was directly inspected. It explains indefinite articles with singular count nouns, first mention/unspecified reference, and the sound-based distinction (including `an hour` versus `a university`). Its A1–A2 article lesson directly uses `I need an umbrella`. These lesson labels support beginner grammar context, not independent CEFR certification of the headword.
- BBC Learning English PDF extract corroborates vowel-sound selection and first-mention use.

Editorial risk identified: the current definition says “when the next word starts with a vowel sound”, which may be misread as a spelling rule. Candidate wording is “Used instead of a before a word that begins with a vowel sound.” Candidate original example: “She has an umbrella.” Myanmar should explain the grammatical function; English articles have no direct one-word Myanmar equivalent. Proposed Myanmar wording remains an unapproved draft and requires fluent review.

Evidence files:
- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-AN-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-05-A1-AN-EXACT-SENSE.md`

Research commits:
- JSON: `2878716a1edf63ca137f6cfaea702ee747b3ae51`
- Notes: `43ace8bee0b33bb2437af0133744c9052b3d81fe`
- Review-task source-lead update: `ef0ef8c6a1c4127127bd833b59494f5fad7217bc`

The review task remains `PENDING_INDEPENDENT_REVIEW`; all independent dimensions remain PENDING, reviewer identity/signature null, approval false. No WordNet lineage or exhaustive named-entity clearance is claimed.

No GitHub Actions run was returned for the review-task update commit when queried. Therefore no new CI pass is claimed for this packet. Existing historical CI results elsewhere in this report must not be treated as verification of these latest commits.


## Current branch verification — 5 December 2026 (latest inspected push)

Latest inspected commit: `a6bab796441ccd18c42a5ea0a47929cce96b8a21` — [workflow run 47530289476](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47530289476) — conclusion: **FAILURE**.

The current review-task register was parsed directly at this branch head: 1000 tasks, {"A1":63,"A2":16,"B1":15,"B2":23,"C1":59} source-URL-bearing task counts (176 total). These remain author-side leads only. The 1,000-entry shortlist remains 200 written per level and every entry remains on editorial hold; independent checks and approvals remain zero.

Job-level inspection of run 47530289476 found all five level structural jobs successful (A1, A2, B1, B2, C1). However, multiple author-side research-integrity jobs failed because pinned review-task snapshots / blob SHA values or task snapshot expectations no longer match the current review-task register. Examples confirmed in decoded logs: B1 next-tranche frozen review-task SHA mismatch; A1 article/copula/first-person current inventory and frozen-input SHA mismatch; A1 family/mother/father pre-existing source URL/date/provenance snapshot changed; C1 publisher-level conflict audit expects a different task snapshot and a missing `packet_path` field. These are not lexical approvals and must be repaired by deliberately refreshing packet snapshots and their tests, not by relaxing assertions.

No overall release-readiness pass is claimed. This run does not establish independent review, complete George/Emma audio/listening, browser/mobile final regression, physical iPhone Safari review, Pages hosting headroom, preserved-production-asset receipt, or production deployment. Staging only.

## Substantive A1 research added — 6 December 2026

A dated exact-sense packet for **not** (task `CEFR1000-A1-0035`) was added:

- `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-NOT-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-NOT-EXACT-SENSE.md`

Cambridge Learner's Dictionary search-index evidence explicitly labels two selected adverb senses A1: forming negative phrases after verbs such as *be/can/have/will/must*, and giving the following word/group a negative meaning. Cambridge's general entry separates A2 short negative replies, A2 `if not/or not`, and B1 polite `Not at all`; these are cross-level sense boundaries, not part of the selected A1 sense. British Council beginner grammar supports placement after the first auxiliary and do/does/did support for ordinary present/past simple lexical verbs. Candidate example: **“I do not eat meat.”** The existing Myanmar gloss `မ၊ မဟုတ်` is flagged as an oversimplification: Burmese negation is construction-dependent, not a single free-standing lexical equivalent.

Cambridge evidence was obtained from publisher search-index extracts; direct page inspection is not confirmed. British Council grammar content was inspected from returned page extracts. This is author-side evidence only; no WordNet lineage or exhaustive named-entity clearance is claimed. All review fields remain PENDING, reviewer identity/signature null, approval false, editorial hold true.

Current author-side source-lead task counts recalculated from the review-task JSON after this update: A1 64, A2 16, B1 15, B2 23, C1 59; total 177. These counts do not indicate independent verification.


## 6 December 2026 update — A1 `water` exact-sense research and CI recheck

A new author-side research packet was added for `CEFR1000-A1-0021` (`water` noun):

- `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-WATER-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-WATER-EXACT-SENSE.md`

Cambridge Learner's Dictionary explicitly labels the uncountable LIQUID sense A1 and distinguishes an area/body-of-water sense at A2. The current English gloss (“A clear liquid that people drink.”) is narrower than the A1 publisher definition; the packet records a broader candidate without changing the shortlist. The existing Myanmar gloss `ရေ` remains unchanged and awaits fluent-Myanmar review. The existing example “I drink water every day.” is grammatically sound for the uncountable liquid noun. Oxford 3000 inclusion is treated only as headword/POS corroboration. Cambridge/Oxford dictionary observations are search-index extracts, not direct-page inspection. WordNet lineage and exhaustive legacy/name screening remain unverified.

The research files were committed on this branch:
- JSON: `15d759128b921b818f591434b56f2a06e6d657ab`
- Notes: `90fbd2d1c0f482789c3a8c25f0940a15cf01e6f6`

The frozen shortlist and independent-review task manifest were not edited. The A1 water task remains `PENDING_INDEPENDENT_REVIEW`, reviewer identity/signature null, approval false, and editorial hold true.

### Latest actual Actions run inspected

[Run 47540488669](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47540488669), for commit `3fc0ac4000b7a3e287d8fe4e136c97ce752e569a`, concluded **failure**. All five CEFR level-specific structural jobs (A1, A2, B1, B2, C1) succeeded. Multiple historical author-side research-integrity jobs failed because frozen task/shortlist SHA pins and assertions no longer match the current review-task manifest. Examples confirmed in decoded logs:

- B1 early-tranche test: packet-era/current shortlist-task SHA boundary mismatch.
- A1 school/study test: test still expects the A1 school task source URL list to be empty, but the manifest now contains five dated source URLs.
- A1 articles/copula/first-person test: current review-task inventory SHA and frozen-input SHA map mismatch.

These are stale fixture/pin assertions, not evidence that the underlying words passed review. No guards were weakened and no reviewer/approval flags were changed. The new A1 water packet is later than this run, so it has not yet been validated by Actions.

### Current counts and blockers

| Level | Written | Independently checked | Independently approved |
|---|---:|---:|---:|
| A1 | 200 | 0 | 0 |
| A2 | 200 | 0 | 0 |
| B1 | 200 | 0 | 0 |
| B2 | 200 | 0 | 0 |
| C1 | 200 | 0 | 0 |
| **Total** | **1,000** | **0** | **0** |

Author-side source-lead tasks remain A1 64, A2 16, B1 15, B2 23, C1 59 (177 total) only if counting the prior A1 `not` task update recorded in the task manifest; the A1 `water` task already had source URLs, and this run adds a new observation packet without changing that manifest. The earlier AI review register snapshot in this report is dated 2 December and must not be mistaken for current independent review or current release approval.

Audio generation/listening, final browser/mobile regression, physical iPhone Safari evidence, Pages hosting measurements, production-preservation receipt, and confirmed deployment remain blockers. Staging only; no merge, publication, or production deployment.


## 6 December 2026 — A1 `on` surface-sense evidence

Added author-side evidence for task `CEFR1000-A1-0033`:
- `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-ON-SURFACE-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-ON-SURFACE-EXACT-SENSE.md`

Cambridge Learner's Dictionary search-index content explicitly labels the SURFACE preposition sense A1 and separates PLACE/recording (A2), SUBJECT/NEXT TO/USING (B1), TOUCHING/result (B2), and DATE/DAY (A1) uses. Cambridge English Dictionary also shows A1 ABOVE/CONNECTED senses. Oxford's entry distinguishes surface contact/support from transport, date, means and subject senses; its A1 date-topic tag is not treated as surface-sense evidence. British Council A1-A2 grammar contrasts on (surface), in (inside a larger space) and at (point/activity).

Unapproved candidates: English “Touching or supported by the surface of something.”; Myanmar “တစ်စုံတစ်ရာရဲ့ မျက်နှာပြင်ပေါ်မှာ ထိလျက် သို့မဟုတ် တင်ထားလျက်ရှိသော။”; example “The cup is on the table.” Myanmar brevity/naturalness still requires fluent review. Cambridge observations are search-index extracts, not confirmed direct-page inspections. No WordNet lineage or exhaustive named-entity screening is claimed. The review task now carries the source URLs and observation date 2026-12-06; every review dimension remains PENDING, reviewer identity/signature null, approval false, editorial hold true.

This is an author-side source lead, not independent review or CEFR approval. The frozen shortlist was not changed.


## 6 December 2026 — current task-register recount and CI state

After adding dated source leads to A1 task `CEFR1000-A1-0033`, the canonical review-task JSON was parsed again (blob `6314b3245eedc610b591af0aa4b10f5bb75075b6`). It contains 1,000 tasks, 200 at each level. Source-URL-bearing author-side tasks now total **178**: A1 65, A2 16, B1 15, B2 23, C1 59. They contain **437 URL references** and **328 unique URLs**. These are author-side leads, not independent review.

The current shortlist remains exactly 1,000 provisional entries (A1–C1 200 each); all entries remain on editorial hold. Independent checks and approvals remain zero in every level. The shortlist blob was not changed.

Latest push run for report commit `e142f62f222ae78369c143b1230690964e8d5b63` is [run 47553550941](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47553550941). At inspection the run was **pending** and its jobs endpoint returned zero jobs; no PASS/FAIL conclusion or logs are available yet. Do not infer test success from workflow creation.

The new `on` packet adds author-side exact-sense research only. Full WordNet and named-entity screening, independent bilingual/CEFR signoff, complete George/Emma audio and real listening, final browser/mobile regression, physical iPhone Safari evidence, Pages hosting measurements, production preservation evidence and deployment remain blockers.


## Additional A1 exact-sense research — `good` (6 December 2026)

A dated packet was added for task `CEFR1000-A1-0044`: `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-GOOD-EXACT-SENSE.json` and matching Markdown. Cambridge Learner's Dictionary labels the PLEASANT and HIGH QUALITY adjective uses A1, while SUITABLE/SATISFACTORY is A2, MORALLY RIGHT is B1 and the emphatic LARGE use is C1 in the general-dictionary extract. This is a clear headword-polysemy/cross-level risk: levels must attach to senses/usages, not blindly to the spelling.

The current English definition “Of a high quality or pleasant.” is serviceable but compresses two related A1 uses. Candidate: “Pleasant or enjoyable, or of a high quality.” Myanmar `ကောင်းသော` is concise and natural, but its precise nuance needs fluent review. The existing example “That is a good idea.” is grammatical but may select suitability/usefulness (A2); candidate original example “This is a good book.” more clearly selects the A1 quality/pleasant family. Cambridge sources were observed through search-index extracts, not confirmed direct-page inspection. Oxford corroborates the sense distinctions and explains that CEFR grades language abilities rather than individual vocabulary items; its aligned lists are learner guidance, not item-level certification. No WordNet lineage or exhaustive named-entity audit is claimed.

The task received four source URLs and observation date 2026-12-06 only. All independent review dimensions remain PENDING, reviewer identity/signature remain null, approval remains false and editorial hold remains true. The provisional shortlist was not changed.


## CI follow-up and A1 `good` research verification — 6 December 2026

The A1 `good` packet and task evidence update are present on this staging branch. Research files: `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-GOOD-EXACT-SENSE.json` and matching `.md`; task `CEFR1000-A1-0044`. Research JSON commit: `67cde82e71047a0100ad29341504441509c4f22d`; notes commit: `8fd99987e7da5b39dbc278f8154edade5edb430a`; task update commit: `360b4bada8a9b8c9ce025740bc256e607409375f`. The report itself was updated in a later commit; confirm its branch blob before relying on a report SHA.

The task now has four source URLs observed 2026-12-06. Current source-lead tasks: A1 66, A2 16, B1 15, B2 23, C1 59; total 179. Across the full task register there are 441 URL references and 332 unique URLs. These remain author-side leads, not independent review. The shortlist remains unchanged at exactly 200 written entries per level.

Latest previously inspected workflow run `47553592327` (not the new A1 good commit) has completed structural jobs A1–C1 **5/5 SUCCESS**. Research-integrity jobs are mixed: A2 exact-sense and C1 second-pass and C1 common-word checks succeeded; multiple older packet validators failed. Actual logs show frozen review-task SHA pin mismatches (e.g. A2 noun/function-word expected `b69eb17ce4bef363c774024439c2e2f928e68500`, observed `6314b3245eedc610b591af0aa4b10f5bb75075b6`; A1 food/animal validator also rejects the current task inventory SHA). B2 publisher-conflict tests additionally fail on an obsolete fixture shape (`packet_path` KeyError) and stale task SHA pin. These are genuine unresolved research-integrity failures; do not weaken validators or describe the overall run as passing. Run `47553550941` returned zero jobs and is not evidence of a successful check. No push run was returned for the later A1 good report commit at inspection time.



## Additional substantive A1 research — `but` coordinating conjunction (6 December 2026)

A dated evidence packet was added for task `CEFR1000-A1-0036`:

- `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-BUT-CONJUNCTION-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-BUT-CONJUNCTION-EXACT-SENSE.md`

Cambridge Learner's Dictionary indexed publisher evidence explicitly labels the OPPOSITE INFORMATION conjunction sense A1, while the separate preposition meaning “except” is labelled B1. This is a concrete same-headword/POS conflict guard: do not transfer the conjunction's A1 level to the preposition. Cambridge Grammar pages directly retrieved in this run explain that coordinating `but` links contrasting items of the same grammatical type and can join words, phrases and clauses; these pages provide grammar evidence, not CEFR labels.

Author-side English definition candidate: “Used to join two words, phrases or clauses that express contrasting ideas.” Myanmar candidate: `ဒါပေမဲ့၊ သို့သော်`; conversational/formal register choice needs fluent Myanmar review. Original example candidate: “I like tea, but my sister likes coffee.” The existing shortlist example “I am tired, but I am happy.” is already grammatical and demonstrates contrast; no correction is asserted.

Cambridge dictionary observations were search-index extracts; direct dictionary-page retrieval was not confirmed. The packet records source URLs, observation date, frozen shortlist/task provenance and explicitly leaves WordNet, exhaustive named-entity and independent reviews unperformed. Task review dimensions remain PENDING, reviewer identity/signature null, approval false and editorial hold unchanged.

## Recomputed shortlist and review-task inventory — 6 December 2026

The canonical JSON files were parsed directly on the authorized staging branch. The shortlist has 1,000 entries: A1 200, A2 200, B1 200, B2 200, C1 200. The unique `level + headword + part_of_speech` key count is 1,000. Review tasks also total 1,000 with 200 per level. Explicit approvals and `REVIEWED` task statuses both remain zero in the canonical review-task file. The inventory check does not certify linguistic quality or independence.


## 6 December 2026 — A1 `small` exact-sense evidence and fresh CI audit

A dated author-side evidence packet was added for task `CEFR1000-A1-0072`:

- `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-SMALL-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-SMALL-EXACT-SENSE.md`

Cambridge Learner's Dictionary search-index evidence labels the LITTLE size/amount adjective sense A1, separately labels YOUNG A1 and NOT IMPORTANT A2. Oxford's dictionary entry supports meaning/collocations; an Oxford 3000 indexed extract lists the adjective as A1 but is headword/POS corroboration only. Cambridge direct-page retrieval was not confirmed. Candidate Myanmar gloss is `သေးသော၊ အရွယ်အစား သို့မဟုတ် ပမာဏ နည်းသော။`; original example candidate: `We live in a small house.` The task now has dated source leads. Reviewer fields remain null/PENDING, approval false and editorial hold true. Named-entity and historical WordNet screening are not performed.

### Fresh run audit — run 47562120985

[Run 47562120985](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47562120985), commit `6a08b2944d98a2ff117b915f2d1f3331766f5f4e`, completed **FAILURE**. Actual job conclusions: all five level structural jobs passed; whole-manifest structural checks passed; the human evidence/production release gate failed closed. Among author-side research integrity jobs, A2 exact-sense, B2 second-tranche, B2 core, C1 common-word, A1 small and B1 foundational jobs passed, while numerous historical tranche jobs failed on frozen-source/provenance assertions or adversarial tests. This run does not validate the newly added `small` packet; its evidence files/task update are later commits. No failed historical validator was weakened or represented as passed.

### Recount after adding the A1 source lead

Current task-register source leads: {"A1":68,"A2":16,"B1":15,"B2":23,"C1":59}; total tasks with at least one URL: 181; URL references: 450; unique URLs: 341. These remain author-side leads, not independent checks. The 1,000-entry shortlist remains unchanged at 200 written per level, 0 independently checked and 0 approved. All entries remain on editorial hold.


## 6 December 2026 — verified inventory and CI log audit

The canonical shortlist and review-task JSON were fetched and parsed directly from the authorized staging branch. Each level has exactly 200 shortlist entries, 200 unique level+headword+POS keys and 200 review tasks. Across all levels: 1,000 written, 0 independently checked, 0 approved. All entries remain on editorial hold and all entry-level review flags remain false.

Run [47570710036](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47570710036) completed 30 jobs: 11 success and 19 failure. All five A1–C1 structural jobs passed. Nineteen historical author-side research-integrity jobs failed on frozen review-task/source snapshot SHA mismatches or stale provenance expectations. Actual log examples include A1 `have` source-date/URL-list mismatch, A1 articles/copula frozen input SHA mismatch, A1 food/animal task inventory SHA mismatch, A2 expected task digest `b69eb17ce4bef363c774024439c2e2f928e68500` versus observed `1337baa722de9bf374e4f9a5c63cabd7492601`, and B1 packet-era/current task SHA boundary mismatch. These failures are not to be bypassed by weakening provenance checks; repair requires versioned historical snapshots or migration-aware fixtures.

Detailed job-log evidence and per-level recount: [CEFR-1000-CI-INVENTORY-AUDIT-2026-12-06.md](CEFR-1000-CI-INVENTORY-AUDIT-2026-12-06.md), added in commit `08c3418b560453d189cc45218c0d8129b3228e34`.

The 0/1,000 independent human checks, 0 approvals, incomplete George/Emma audio/listening, missing physical iPhone Safari evidence, incomplete final browser/mobile regression, unmeasured hosting limits and unconfirmed production deployment continue to block release. Staging only; no merge or publication.


## 6 December 2026 — latest fail-closed Actions audit

Latest completed branch-head workflow inspected: [run 47582573149](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47582573149), commit `07608fccd9dfcd4b057ed3e04519f6cb0577baf8`, conclusion **FAILURE**. It completed 44 jobs: 13 success and 31 failure. All five CEFR-level structural jobs and the whole-manifest structural job passed. The human evidence/production gate failed closed; 30 author-side research-integrity jobs also failed. See [the decoded job-conclusion audit](CEFR-1000-CI-AUDIT-2026-12-06-RUN-47582573149.md), committed as `b6c45be1735384970587d244d4b73f72f9bcb03b`.

Canonical review-task JSON was re-read and parsed: 1,000 tasks, 200 per level. Author-side tasks with at least one source URL: A1 68, A2 16, B1 15, B2 23, C1 59 (181 total; 450 URL references). These are not independent reviews. The shortlist remains 1,000 written entries, 200 per level, and zero independently approved. All entries remain on editorial hold.

The new audit commit's workflow result was not yet present in the inspected Actions run list; no CI result is claimed for that audit commit. The historical failures require snapshot-aware fixture repair, not hash-only pin updates or weakened tests. Human independent review, complete George/Emma audio plus actual listening, final browser/mobile regression, physical iPhone Safari evidence, Pages hosting measurements, preservation evidence and confirmed production deployment remain blockers. Staging only.


## Additional substantive A1 research — `or` possibilities conjunction (6 December 2026)

A dated exact-sense packet was added for task `CEFR1000-A1-0037`: `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-OR-EXACT-SENSE.json` and matching Markdown notes. Cambridge Learner's Dictionary explicitly labels the BETWEEN POSSIBILITIES conjunction sense A1 in the observed indexed publisher result. The same entry distinguishes a NOT EITHER use after a negative verb (A2) and a CHANGE/correction use (B2); these are not interchangeable with the selected A1 affirmative alternatives sense. Cambridge English Grammar Today explains that coordinating conjunctions join items of the same grammatical type; British Council LearnEnglish Teens states that `or` gives alternatives. These grammar sources corroborate function, not CEFR level.

The existing English definition `Used to show a choice.`, Myanmar `သို့မဟုတ်`, and example `Do you want tea or water?` are concise and aligned with the selected sense. The example is grammatical and coordinates two noun phrases in a direct question. Conversational `ဒါမှမဟုတ်` may be suitable in some contexts, but no Myanmar change is made without fluent review. Cambridge exact-sense observation is search-indexed; direct page retrieval is not confirmed. No Oxford CEFR claim, WordNet mapping or exhaustive named-entity screening is made.

Task `CEFR1000-A1-0037` now records three dated author-side source URLs (observed 2026-12-06). Reviewer identity/signature remain null; review dimensions remain PENDING; approval remains false; editorial hold remains true. This is not independent review.


## 6 December 2026 — A1 `all` exact-sense evidence and fresh CI result

Added author-side evidence for `CEFR1000-A1-0038`:
- `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-ALL-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-ALL-EXACT-SENSE.md`

Cambridge Learner's Dictionary publisher-indexed content explicitly separates the A1 determiner/pronoun EVERY ONE sense (“every person or thing in a group”) from WHOLE AMOUNT (A2) and WHOLE TIME (A1). The provisional English gloss “The whole number or amount of something.” conflates the A1 group-member sense with the A2 amount sense. Existing example “All students are here.” is grammatical and selects the A1 EVERY ONE sense. Candidate English definition: “Every person or thing in a group.” Myanmar `အားလုံး၊ အကုန်လုံး` remains pending fluent review. Cambridge Grammar/British Council sources corroborate determiner usage, not CEFR. LanguageCert's qualification grammar syllabus lists `all` among A2 determiner content; this is recorded as curriculum-scope caution, not exact-sense lexical CEFR classification. Cambridge direct page retrieval was not confirmed. No WordNet lineage or exhaustive named-entity screening is claimed. Frozen shortlist unchanged; task review fields remain PENDING, reviewer identity/signature null, approval false, editorial hold true.

Research JSON commit: `ba2932bbd505df2248dfe313f1531b947d970973`; notes commit: `b0362427fa526dcb6e388ef3d65b5bf8aaa4c6b0`; task-register update commit: `11975924c4f64d1d61158b7d3f18c6664c672d49`.

### Actual Actions run inspection

[Run 47593594653](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47593594653), for commit `ea845d89ed23c41dcd59ec4b5efadb21d392c7e7`, completed **FAILURE**. All five level-specific structural jobs succeeded. The A1 home/room unit's 26 Python tests passed, but its subsequent audit script failed because the current task-register blob SHA no longer matches its frozen expected SHA. The A1 food/animal audit failed on the same current inventory SHA mismatch. B1 next-tranche tests failed on a frozen review-task blob SHA mismatch. Other observed research-integrity failures include A1 education/social, family/relationship, locomotion/daily verbs, school/study; A2 temporal/quantifier; B1 early tranche and Cambridge/Oxford cross-publisher; B2 third tranche; C1 publisher-conflict checks. These are stale snapshot/provenance boundaries; do not fix by weakening checks. The new `all` packet and task update post-date this run and are not yet CI-validated.

### Recount after the new source lead

The current canonical task register has 1000 tasks. Source-URL-bearing author-side tasks: A1 70, A2 16, B1 15, B2 23, C1 59 (183 total); 459 URL references and 348 unique URLs. These are research leads, not independent checks. Shortlist remains 1,000 provisional entries, 200 per level; independent checks 0/1,000 and approvals 0/1,000.

The report update does not imply CI success. New commits still require their own completed push-run inspection. Release remains staging-only.


## Substantive research added — 6 December 2026: A1 `an`

Task `CEFR1000-A1-0002` received a dated author-side evidence addendum and a separate exact-sense packet: `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-AN-ARTICLE-SOUND-EXACT-SENSE.json`. British Council A1/A2 articles material and its beginner indefinite-article reference were directly inspected. They explain that a/an is used with singular count nouns in non-specific/first-mention contexts and that `an` is selected by the following vowel SOUND, not spelling; examples include `an hour` and `an umbrella`. Cambridge grammar publisher extracts corroborate vowel-sound selection and silent-h exceptions, but direct Cambridge page inspection is not claimed.

Editorial issue: the current definition says `when the next word starts with a vowel sound`, which risks an oversimplified rule and omits singular-count-noun distribution. Candidate wording: `Used before a singular count noun when the next word begins with a vowel sound.` The current example `She has an apple.` is grammatical. An alternative original example, `We waited for an hour.`, demonstrates why spelling is not decisive. A Myanmar explanatory gloss is recorded in the packet, explicitly as a candidate rather than a one-word equivalent; fluent Myanmar review remains necessary. British Council A1/A2 page level is course-material metadata, not an item-specific CEFR certification. All independent dimensions remain PENDING, reviewer identity/signature null, approval false and editorial hold true.


## 6 December 2026 — staging audit of run 47608741961

Audited against the canonical shortlist and review-task files on `cefr-5000-bilingual-qa-staging`. This is an author-side CI/inventory audit only; it does not alter any editorial or independent-review state.

- Workflow: [CEFR-1000 fail-closed QA run 47608741961](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47608741961)
- Inspected run conclusion: **FAILURE**
- Jobs returned: 30; **12 SUCCESS, 18 FAILURE**.
- Five parallel level structural jobs: A1, A2, B1, B2 and C1 all **SUCCESS**.
- Fail-closed release/human-evidence gate remains a blocker; no production authorization is inferred from structural tests.

### Canonical manifest re-read

The branch files were fetched directly and parsed on 6 December 2026.

| Level | Written shortlist | Review tasks | Pending independent tasks | Independent checks | Approved |
|---|---:|---:|---:|---:|---:|
| A1 | 200 | 200 | 200 | 0 | 0 |
| A2 | 200 | 200 | 200 | 0 | 0 |
| B1 | 200 | 200 | 200 | 0 | 0 |
| B2 | 200 | 200 | 200 | 0 | 0 |
| C1 | 200 | 200 | 200 | 0 | 0 |
| **Total** | **1,000** | **1,000** | **1,000** | **0** | **0** |

Structural inventory checks: 1,000 shortlist entries; 1,000 review tasks; no duplicate task IDs; no duplicate level/headword/POS keys; no malformed required task keys; 1,000 shortlist editorial holds; zero shortlist release flags. The review-task register contains 462 URL references across 349 unique URLs. These are author-side research leads, not independently verified evidence.

Fetched blob identities at audit time:
- Shortlist: `475e68ae17ab97bd937e73e5ce4794e0dcd76551`
- Review tasks: `0f2cb178e444300717cbefdf89288c0829a941a0`
- Staging report before this audit append: `5cb4fbcb13aa50901ffd9451e74a5e240fd6e839`

### Failure diagnosis from actual job logs

The following logs were downloaded and inspected:

- A2 foundational level/sense conflict, job `145953891697`: tests report `independent-review task blob SHA mismatch`.
- C1 racism/B2 publisher conflict, job `145953891700`: audit reports `frozen review-task blob SHA mismatch`.
- A1 food/animal, job `145953891707`: audit reports current review-task inventory SHA mismatch; the packet's frozen task snapshot and current mutable register are being conflated by the validator.
- A1 body parts, job `145953891781`: tests pass, but the audit fails at `tasks Git blob SHA mismatch`.
- A2 comparative lexical conflicts, job `145953891791`: tests report expected frozen task SHA `b69eb17ce4bef363c774024439c2e2f928e68500`, observed current task SHA `0f2cb178e444300717cbefdf89288c0829a941a0`.

Other failing jobs include A1 locomotion/daily verbs, A1 family, A1 education/social nouns, A1 articles/copula/first-person, A1 common verbs, A2 comparative/contextual/degree/noun-function-word audits, B1 foundational/next-tranche audits, B2 third-tranche audit and C1 publisher-conflict audit. Their job conclusions are failures; not every log was downloaded in this sample.

### Safe repair boundary

The repeated pattern is stale immutable SHA pins against an intentionally updated review-task register. A safe repair must distinguish:
1. the historical packet-era task snapshot SHA, which remains immutable provenance;
2. the current review-task file SHA, which changes as dated author-side source leads are appended; and
3. the current semantic invariants (same 1,000 task identities, level/headword/POS links, all review dimensions pending, reviewer identity/signature null, approval false).

Do not simply replace historical packet SHAs with the current SHA, remove snapshot checks, or weaken adversarial tests. Validators should explicitly validate the frozen snapshot where available and separately validate the current register against the task IDs and pending-state invariants. The current A1 food/animal validator already illustrates separate `TASKS_SHA` and `CURRENT_TASKS_SHA` constants, but its current SHA pin is stale relative to the fetched register; this must be updated only after a reviewed compatibility change and corresponding tests.

No review/approval flags were changed. No production files or main branch were touched. This audit does not claim independent source verification, listening, physical iPhone QA, hosting capacity, or deployment.


## 6 December 2026 — fresh branch-head CI audit (run 47613922604)

The authorized staging branch was re-read before this audit. Branch head at inspection: `adba999c83e43d3c73d113cd2847463db21715bd`. The latest completed fail-closed workflow inspected was [run 47613922604](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47613922604), for that commit; conclusion **FAILURE**. The run returned 44 jobs: 13 SUCCESS and 31 FAILURE. All five level-specific structural jobs and the whole-manifest structural job succeeded. The human evidence/production release gate failed closed, as required.

Job-level results were inspected from the Actions jobs endpoint. Research-integrity jobs passing: A2 exact-sense; C1 common-word; B2 core; B1 foundational; A1 SMALL; B1 foundational level/sense; C1 second-pass; B2 second-tranche. The remaining research-integrity jobs failed at their named validation/test step, including A2 contextual nouns/quantifiers, comparative conflicts, foundational noun/polysemy, POS conflicts and temporal/quantifier; C1 publisher conflicts; B1 Cambridge/Oxford, foundational conflicts and early/next tranches; B2 publisher conflicts and third tranche; and A1 articles/copula, locomotion/daily verbs, common verbs, home/room, school/study, food/animal, family, education/social, body parts. This is a precise job-conclusion inventory; it does not infer that every failure has the same root cause. The failing logs must be inspected individually before repair. Do not bulk-repin historical SHAs or weaken frozen provenance/adversarial checks.

### Canonical manifest recount from current branch files

Both canonical JSON files were fetched directly from this branch and parsed. Results: {"shortlist":1000,"uniqueKeys":1000,"holds":1000,"releaseApproved":0,"taskCount":1000,"counts":{"A1":{"tasks":200,"sourceLeadTasks":70,"approved":0,"reviewed":0},"A2":{"tasks":200,"sourceLeadTasks":16,"approved":0,"reviewed":0},"B1":{"tasks":200,"sourceLeadTasks":15,"approved":0,"reviewed":0},"B2":{"tasks":200,"sourceLeadTasks":23,"approved":0,"reviewed":0},"C1":{"tasks":200,"sourceLeadTasks":59,"approved":0,"reviewed":0}},"sourceUrlRefs":462,"uniqueUrls":349}. Counts by level:

| Level | Written shortlist | Review tasks | Tasks with source leads | Independently checked | Approved |
|---|---:|---:|---:|---:|---:|
| A1 | 200 | 200 | 70 | 0 | 0 |
| A2 | 200 | 200 | 16 | 0 | 0 |
| B1 | 200 | 200 | 15 | 0 | 0 |
| B2 | 200 | 200 | 23 | 0 | 0 |
| C1 | 200 | 200 | 59 | 0 | 0 |
| **Total** | **1000** | **1000** | **183** | **0** | **0** |

All 1000 shortlist entries remain on editorial hold; 0 release-approved flags are present. Review-task reviewer identities/signatures remain unassigned and approvals remain false. Source URLs are author-side research leads only, not independent evidence signoff. No review flags were promoted.

### Safe next repair sequence

1. Group each failing audit's frozen packet SHA, current task-register SHA and semantic invariants separately; retain historical packet identity.
2. For each validator, identify whether it intentionally pins an immutable snapshot or accidentally compares against the mutable current register. Add a versioned fixture/compatibility layer only with tests proving both historical provenance and current task identity/state.
3. Run the relevant adversarial tests and audit script for each repaired tranche, then re-run the parallel five-level structural suite and inspect completed run/job conclusions.
4. Keep the human-evidence/production gate failing until genuine independent signoff, actual full audio listening, physical iPhone Safari evidence, final browser/mobile regression, Pages measurements, preservation receipt and confirmed deployment exist.

No merge, publication, production deployment or main-branch change was made. This report append itself has not yet been validated by a subsequent completed Actions run.


## 6 December 2026 — A1 `at` preposition exact-sense research

Added dated author-side research for task `CEFR1000-A1-0106` in `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-AT-PREPOSITION-EXACT-SENSE.json` and its Markdown companion. Cambridge Learner's Dictionary publisher-indexed content distinguishes A1 TIME, PLACE and DIRECTION senses, A2 CAUSE, B1 ABILITY and B2 AMOUNT senses. The provisional definition “Used to show an exact place or time.” combines two A1 senses, but the existing example “We meet at six.” selects TIME only. Candidate definition: “Used before a particular time when something happens.” British Council A1–A2 and Cambridge Grammar Today materials corroborate the grammar distinction; they are not independent CEFR certification. The Myanmar gloss `မှာ၊ တွင်` remains broad and requires fluent review. Cambridge direct page access is not claimed. No WordNet lineage or exhaustive named-entity screening is claimed.

The review-task record now contains dated author-side URLs and this research note. All review dimensions remain PENDING; reviewer assignment/identity/signature remain null; approval remains false. The provisional shortlist was not changed. This is not independent review.

Current canonical recount after this append: 1000 written entries; 1000 review tasks; source-lead tasks A1 71, A2 16, B1 15, B2 23, C1 59; 465 URL references across 351 unique URLs. Per-level written / independent checks / approvals: A1 200/0/0; A2 200/0/0; B1 200/0/0; B2 200/0/0; C1 200/0/0. These URL-bearing tasks are author-side leads only.

The research and task-register commits are `e1764612f3ca78cc6d3080d3f820e44dc2c56bc0`, `ebea32c28fa707f24ef85f9a11145d5a2ed6af4c` and `17e58de4286781721afbaacd5a6e1af97a88e929`. CI for these commits must be checked independently; no test pass is inferred here.


## 6 December 2026 — actual job/log inspection of run 47617140563

Inspected [run 47617140563](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47617140563) and downloaded selected job logs. The A1 structural job (job 145979740628) completed SUCCESS and logged `A1=200`. Other level structural jobs in this run were SUCCESS (A2, B1, B2, C1); this establishes structural counts only, not editorial correctness or approval.

Selected author-side research-integrity failures:
- A1 food/animal job 145979740477: all 26 adversarial unit tests passed, then the audit failed because the current review-task inventory SHA was expected to be a different historical value. This is a fixture/snapshot-boundary failure, not a content test failure.
- B1 next-tranche job 145979740529: 24 tests ran; the valid-packet test failed solely with `review-task frozen blob SHA mismatch`; the remaining shown tampering/WordNet/conflict tests passed.
- Shared source register/C1 provenance job 145979740604: audit reported 26 evidence-note provenance failures, including missing 40-character source/provenance SHAs in several Markdown notes, missing explicit author-side/non-independent scope in some notes, and source-register observation-date/task-lead mismatches for tasks A1-0021 and A1-0024. This is broader than a single SHA issue and needs evidence-by-evidence remediation; no bulk rewrite or weakening was made.

The five structural jobs passed; multiple research-integrity jobs failed. The overall run is therefore not a release pass. The new `at` research packet/task/report commits post-date this inspected run. A push-run lookup for report commit `0225eca198c8276ef185ce0bd768d1cd7a3349fd` returned no workflow run, so CI for the latest research/report commits is NOT_VERIFIED. The fail-closed release gate remains required.


## 6 December 2026 — current canonical recount and A1 `after` evidence

The current branch files were fetched again after the A1 `after` task update. This recount supersedes earlier source-lead totals in this report:

| Level | Written | Review tasks | Author-side source-lead tasks | Independently checked | Independently approved | Editorial holds |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 200 | 71 | 0 | 0 | 200 |
| A2 | 200 | 200 | 16 | 0 | 0 | 200 |
| B1 | 200 | 200 | 15 | 0 | 0 | 200 |
| B2 | 200 | 200 | 23 | 0 | 0 | 200 |
| C1 | 200 | 200 | 59 | 0 | 0 | 200 |
| **Total** | **1,000** | **1,000** | **184** | **0** | **0** | **1,000** |

The current review-task register contains 465 source-URL references across 351 unique URLs. The shortlist has 1,000 entries and 1,000 unique level/headword/POS keys (zero duplicate keys). All 1,000 shortlist entries remain on editorial hold; all release approval flags remain false. URL-bearing tasks are author-side research leads, not independent checks.

New A1 evidence:
- Task: `CEFR1000-A1-0110` — `after`, preposition.
- Packet: `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-AFTER-PREPOSITION-EXACT-SENSE.json`
- Notes: `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-AFTER-PREPOSITION-EXACT-SENSE.md`
- Cambridge Learner's Dictionary search-index extract labels TIME/EVENT A1, LIST/order A2, FOLLOW B1, and CAUSE/DESPiTE B2. Direct page opening is not claimed.
- The provisional entry remains unchanged. Suggested clearer Myanmar explanation and an original example are candidates only; no review or approval flags changed.

**Policy clarification:** Any older report language describing an AI-reviewed profile as removing independent vocabulary review as a launch prerequisite is superseded by the user's current explicit release requirement. This project must obtain genuine independent English, Myanmar, example and source-backed CEFR review before launch. AI/author-side assessment cannot substitute for it.

Latest research commits: packet `fe9701661456e36445b22e55c9885dcdc76bfcf8`; notes `3a255411f210a77c43795b9482ee854ea972d233`; task register `546165cfb401e512c3179719de5fa9ffdb2bd26d`. CI for these commits must be checked separately; no pass is inferred.


## 6 December 2026 — latest inspected Actions run 47622528985

[Run 47622528985](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47622528985) ran against staging commit `53790a36b86d1cc56b53413898acfd1c425db2bf`. Actual job API conclusions: **30 jobs; 11 success; 19 failure**. All five parallel structural jobs (A1, A2, B1, B2, C1) succeeded. This is not an overall CI pass.

Selected decoded logs confirm:
- A1 structural job 145997146594 logged `A1=200` and PASS.
- A1 food/animal job 145997146583: 26/26 adversarial tests passed; its subsequent audit failed because the current task-register blob SHA was `6256e97fba80bf9ef22016383e49d69441adc3ad`, not the historical frozen SHA expected by that audit.
- A2 foundational job 145997146722: 19/20 tests passed; the valid-packet test failed on the same historical task-blob SHA assumption.
- B2 publisher-conflict job 145997146728: adversarial suite had a `KeyError: 'packet_path'` in a fixture that assumes every historical update uses that field, and its valid-packet test also failed on the current task blob SHA.
- Shared source-register/C1 provenance job 145997146717 failed with 27 evidence-note provenance issues: missing 40-character source/provenance SHAs, missing explicit author-side/non-independent wording, and mismatched observation-date/task leads (including A1-0021 and A1-0024).

The appropriate repair is to distinguish immutable historical snapshots from the current mutable task register and make the historical-update schema validator handle its documented variants. Do not replace historical SHAs with current values indiscriminately, weaken adversarial checks, or treat provenance omissions as harmless.

The new `after` research and report commits were made after this run. A push-run lookup for latest report commit `249fc708e36befcf945596e67988b4ef91ef77fe` returned no workflow run; CI for that latest commit is therefore **NOT VERIFIED**.


## 6 December 2026 — A1 `do` exact-sense research and fresh CI audit

A dated author-side research packet was added for task `CEFR1000-A1-0121`:

- `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-DO-MAIN-VERB-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-DO-MAIN-VERB-EXACT-SENSE.md`

Cambridge Learner's Dictionary search-index evidence labels the selected main-verb ACTION/JOB sense A1. It separately labels auxiliary question/negative use A1, question-tag use A2, substitute use B1, emphatic use B2, and the main-verb make/prepare sense A2. These are not interchangeable: the shortlist item is POS=verb and must remain scoped to the action/task sense. The existing definition `To perform an action or task.`, Myanmar `လုပ်သည်`, and example `I do my homework.` are plausible candidates; the example is grammatical and uses a natural collocation. `I do my homework after dinner.` is recorded as an original contextual alternative. Fluent Myanmar and independent exact-sense review remain pending.

Sources observed 2026-12-06: [Cambridge Learner's Dictionary](https://dictionary.cambridge.org/us/dictionary/learner-english/do), [Cambridge Grammar Today — do](https://dictionary.cambridge.org/grammar/british-grammar/do), [Cambridge — do or make](https://dictionary.cambridge.org/grammar/british-grammar/do-or-make), and [British Council — do and does](https://learnenglish.britishcouncil.org/free-resources/grammar/english-grammar-reference/do-and-does). Cambridge evidence in this research packet is from search-index extracts; direct publisher-page access is not confirmed. British Council grammar is corroboration, not CEFR certification. No WordNet mapping or named-entity clearance is claimed.

The review task was updated with URLs and observation date only. Reviewer/signature remain null, all review dimensions remain PENDING, approval false and editorial hold true. Shortlist content and approval fields were not changed.

### Fresh canonical task-register recount

The current review-task JSON was parsed after the update (blob SHA `762d322720225a75b22f468bf15b01d1019bd3fb`): 1,000 tasks total, 200 per level. Author-side source-lead tasks: A1 73, A2 16, B1 15, B2 23, C1 59 (186 total). Source URL references: 470; unique URLs: 356. These are research leads, not independent checks. Independent checks and approvals remain 0 in every level. The preceding report's 182/453/343 source-lead snapshot is superseded by this recount.

### Latest inspected Actions run

[Run 47624992285](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47624992285), commit `3e5e612f06d6b160a4f67bdd5929d88f02fa1cf2`: **30 jobs; 11 success, 19 failure**. The five parallel level structural jobs A1–C1 all succeeded. Research-integrity jobs with successful conclusions included C1 common-word, B2 core, A2 exact-sense, C1 second-pass and B1 foundational. Failures remain in A1 common verbs, A1 articles/copula/first-person, A1 body-part provenance, shared source register/C1 provenance, B1 early/cross-publisher, A2 foundational/POS/comparative/noun-function/degree, B2 third-tranche/publisher-conflict, C1 racism/B2 publisher conflict, A1 school/study, A1 home/room, A1 locomotion, A1 food/animal and A1 education/social nouns. The jobs' test and frozen-source validation steps show that failures are mixed: some adversarial test steps fail; others pass tests but fail frozen packet/task binding validation. This is not one blanket SHA-only issue. Do not weaken historical snapshot or adversarial checks. Latest run's actual job conclusions are recorded here; no later commit CI pass is inferred.

Release gates remain fail-closed: 0/1,000 independent reviews/approvals; final George/Emma audio and real listening signoff incomplete; browser/mobile final regression incomplete; physical iPhone Safari evidence missing; GitHub Pages hosting measurements and production-preservation receipts missing; no confirmed production deployment. Main/production lessons/IELTS bank/established production audio remain untouched. Staging only.


## Fresh canonical recount and CI job-log audit — 6 December 2026

Canonical files were fetched directly from `cefr-5000-bilingual-qa-staging` during this audit:
- Shortlist blob: `475e68ae17ab97bd937e73e5ce4794e0dcd76551`
- Review-task blob: `762d322720225a75b22f468bf15b01d1019bd3fb`
- Report blob before this update: `0a143e29a696fd3764132e7138b9868d6948f61f`

Programmatic recount:
| Level | Written | Review tasks | Author-side source-lead tasks | Independent checks | Approved | Editorial holds |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 200 | 73 | 0 | 0 | 200 |
| A2 | 200 | 200 | 16 | 0 | 0 | 200 |
| B1 | 200 | 200 | 15 | 0 | 0 | 200 |
| B2 | 200 | 200 | 23 | 0 | 0 | 200 |
| C1 | 200 | 200 | 59 | 0 | 0 | 200 |
| **Total** | **1,000** | **1,000** | **186** | **0** | **0** | **1,000** |

Integrity totals: 1,000 shortlist entries; 1,000 tasks; 1,000 unique (level, lowercase headword, POS) keys; 470 source-URL references across 356 unique URLs; 0 assigned independent reviewers; 0 task approvals. Source leads are author-side research only, not independent evidence review.

### Actual workflow run 47630330142

[GitHub Actions run 47630330142](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47630330142) — 30 completed jobs: 11 success, 19 failure. The five CEFR level structural jobs succeeded (A1, A2, B1, B2, C1: 5/5).

Representative decoded job-log findings:
- A2 cross-publisher job 146021654077: `actual task blob SHA mismatch`.
- C1 publisher-level conflict job 146021654112: adversarial test raised `KeyError: 'packet_path'`; baseline also reported current review-task blob SHA and post-research task SHA mismatches.
- A1 common-verb job 146021654153: packet's `have` record had task source-date mismatch and exact source-URL-list mismatch.
- A1 food/animal job 146021654184: current review-task inventory SHA mismatch.
- B2 third-tranche job 146021654253: review-task Git blob SHA mismatch.
- A1 articles/copula job 146021654296: baseline reported current review-task inventory SHA mismatch and frozen input SHA map mismatch.

These are distinct classes of failures: stale immutable/frozen bindings, packet-to-task provenance/date/URL drift, and a brittle adversarial fixture assumption about optional `packet_path`. Do not suppress SHA/provenance checks or weaken tamper tests. Repair should separate immutable historical snapshots from the current task-register binding, reconcile exact per-task source dates/URLs against packet provenance, and make the adversarial test explicitly handle both packet-path-present and packet-path-absent records without weakening fail-closed validation.

No reviewer identity, signature, review status, or approval field was changed. The shortlist remains provisional and all 1,000 entries remain on editorial hold.

## Fresh 6 December run update — A1 “and” research and CI audit

A dated author-side exact-sense packet was added for task `CEFR1000-A1-0100`:
- `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-AND-CONJUNCTION-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-AND-CONJUNCTION-EXACT-SENSE.md`

Cambridge Learner's Dictionary indexed publisher content distinguishes JOIN (A1), AFTER sequence (A1), NUMBERS (A1), AFTER-VERB use such as “try and” (A2), and emphatic repeated forms (B1). The shortlist selects JOIN. The current example “My brother and sister are here.” is grammatical: a coordinated noun-phrase subject shares the plural predicate. “နှင့်” is a concise written Myanmar connector; “ပြီးတော့” can sound sequential/discourse-like, so fluent Myanmar review remains necessary. The learner entry was observed through indexed extracts, not direct page verification. Cambridge grammar pages were directly retrieved for syntax only, not CEFR labels. WordNet lineage and exhaustive named-entity screening remain unverified. Review dimensions stay PENDING, reviewer identity/signature null, approval false and editorial hold true.

Source-task register now has 1,000 tasks, exactly 200 per level. Author-side source-lead task counts after this update: A1 74, A2 16, B1 15, B2 23, C1 59 (187 total). Source URL references: 474; unique URLs: 360. These counts are research leads, not independent checks.

Latest inspected workflow: [run 47640075669](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47640075669), commit `c9e67634bbc9c0bde61338b107067106f16d01e7`: 30 jobs, 10 SUCCESS and 20 FAILURE. The five level-specific structural jobs succeeded. Ten research-integrity jobs succeeded; twenty failed. Actual logs show multiple distinct issues, including frozen task-blob SHA assertions after mutable-register updates, stale expected source URL lists, and 29 shared evidence-note provenance failures (missing 40-character source/provenance SHA, missing explicit non-independent wording, observation-date/task mismatches). Do not remove historical integrity checks or treat these failures as harmless. A1 body-part audit explicitly failed “tasks Git blob SHA mismatch”; A2 noun/function-word tests expected frozen blob `b69eb17...` but observed `762d322...`; A1 school/study fixture expected five URLs but observed an empty list. The shared register log reports 29 provenance failures. This run is a failure, not a release pass.

The latest report itself must still receive a new push-triggered workflow result after this commit. Current independent checks: 0/1,000; independently approved: 0/1,000. All 1,000 remain on editorial hold. Audio generation/listening, final browser/mobile regression, physical iPhone Safari evidence, measured GitHub Pages headroom, production preservation receipt and confirmed deployment remain blockers. No production assets, main branch, lessons or IELTS bank were changed.


## 6 December 2026 — A1 “about” preposition SUBJECT-sense research

Added a dated author-side research packet for `CEFR1000-A1-0109`:
- `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-ABOUT-PREPOSITION-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-ABOUT-PREPOSITION-EXACT-SENSE.md`

Cambridge Learner’s Dictionary indexed content explicitly labels the preposition SUBJECT sense (“relating to a particular subject or person”) A1 and gives subject-related examples. Cambridge English Grammar Today corroborates “on the subject of / connected with”. British Council A1–A2 grammar illustrates “about” after feeling adjectives, but this is grammatical corroboration, not a separate CEFR certification. The source search results were inspected on 2026-12-06; direct publisher-page opening is not claimed.

Exact-sense disambiguation recorded: the A1 adverb sense APPROXIMATELY is not evidence for this preposition task; the directional preposition/adverb use is separately labelled B2; “what/how about” interrogative uses must not be collapsed into the basic A1 SUBJECT sense. No WordNet mapping or named-entity clearance is claimed.

Editorial candidates (not applied to the provisional shortlist): clearer learner definition “Used to say what a book, conversation, or other thing is connected with”; explanatory Myanmar “တစ်စုံတစ်ရာနှင့် ပတ်သက်သည့်အကြောင်းအရာကို ဖော်ပြရာတွင် သုံးသည်။”; original example “I read a story about animals.” The example is grammatical present simple and selects the SUBJECT sense. The existing Myanmar gloss “အကြောင်း” remains unreviewed; fluent independent Myanmar review is still required.

The task register records four source URLs and observation date for `CEFR1000-A1-0109`. Reviewer identity/signature remain null; English, Myanmar, example, CEFR, pronunciation, named-entity, WordNet, cross-level and CEFR-risk review statuses remain pending; approval false; editorial hold true.

### Fresh canonical recount after this research update

Shortlist and review-task files were fetched directly from `cefr-5000-bilingual-qa-staging` and parsed:

| Level | Written | Tasks | Author-side source-lead tasks | Independent checks | Approved | Editorial holds |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 200 | 75 | 0 | 0 | 200 |
| A2 | 200 | 200 | 16 | 0 | 0 | 200 |
| B1 | 200 | 200 | 15 | 0 | 0 | 200 |
| B2 | 200 | 200 | 23 | 0 | 0 | 200 |
| C1 | 200 | 200 | 59 | 0 | 0 | 200 |
| **Total** | **1,000** | **1,000** | **188** | **0** | **0** | **1,000** |

Source URL references: 478; unique source URLs: 364. These are author-side research leads only, not independent checks.

### Actual CI job audit — run 47640075669

[GitHub Actions run 47640075669](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47640075669) was inspected through the job API and decoded logs. It completed 30 jobs: 11 SUCCESS and 19 FAILURE. The five CEFR-level structural jobs all succeeded. This is not an overall CI pass.

Representative actual log details:
- A1 body-parts job 146052215534: all 28 adversarial tests passed; subsequent audit failed with `tasks Git blob SHA mismatch`.
- Shared source-register/C1 provenance job 146052215568: 29 provenance failures, including missing 40-character source/provenance SHAs, missing explicit author-side/non-independent scope statements, and task/date/source-lead mismatches.
- B2 publisher-level/sense-conflict job 146052215662: two adversarial fixture errors raised `KeyError: 'packet_path'` where historical updates omit that optional field; valid-packet validation also failed on current review-task blob SHA mismatch.

These are distinct issues: stale immutable snapshot bindings, incomplete evidence-note provenance, and a brittle fixture assumption about optional historical schema. Preserve the frozen historical hashes and fail-closed checks; repair the fixture to handle documented optional-field variants without relaxing validation. The new “about” packet was added after this inspected run, so its CI status is not yet established.

Latest source files at recount time: shortlist blob `475e68ae17ab97bd937e73e5ce4794e0dcd76551`; review-task register after the new research `ef874c798e27d65b04d09ae0178ea5e57222e664`. Latest report commit CI must be checked after the report push; no pass is inferred.

Release blockers remain unchanged: 0/1,000 independently checked/approved; final George/Emma audio and actual listening signoff incomplete; browser/mobile final regression incomplete; physical iPhone Safari evidence missing; GitHub Pages hosting measurements and production-preservation evidence missing; no confirmed production deployment. Main branch, 54 lessons, IELTS bank and established production audio remain untouched. Staging only.


## Additional substantive A1 exact-sense research — 6 December 2026

A dated author-side evidence packet was added for **me** (first-person singular object pronoun), task `CEFR1000-A1-0039`:

- `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-ME-OBJECT-PRONOUN-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-ME-OBJECT-PRONOUN-EXACT-SENSE.md`

Cambridge Learner's Dictionary search-index evidence explicitly labels the selected object-pronoun sense A1 and defines it as referring to the speaker/writer after a verb or preposition. Cambridge Grammar distinguishes subject **I** from object **me**. British Council beginner grammar and an A1 institutional grammar resource corroborate the syntax/curriculum, not an item-specific publisher CEFR label. The existing example “Please help me.” is grammatical (imperative + object); “My sister called me.” is recorded only as an original alternative candidate. Myanmar gloss remains context/register-sensitive; Burmese may omit the explicit pronoun. Cambridge pages were observed through search-index extracts, not claimed as direct page openings. No historical WordNet lineage or exhaustive named-entity screening is claimed.

The task register received source URLs, observation date and a research note only. All independent dimensions remain PENDING, reviewer identity/signature null, approval false and editorial hold unchanged.

## Latest canonical recount after A1 me source-lead update

| Level | Written | Review tasks | Author-side source tasks | Independent checks | Approved |
|---|---:|---:|---:|---:|---:|
| A1 | 200 | 200 | 76 | 0 | 0 |
| A2 | 200 | 200 | 16 | 0 | 0 |
| B1 | 200 | 200 | 15 | 0 | 0 |
| B2 | 200 | 200 | 23 | 0 | 0 |
| C1 | 200 | 200 | 59 | 0 | 0 |
| **Total** | **1000** | **1000** | **189** | **0** | **0** |

Source URL references: **483**; unique source URLs: **368**. Source leads are author-side research, not independent checks.

## Latest push CI for this update

Task-register update commit: `106b48b27d9789d6f457020a9f2fb0cc0f66548b`. GitHub accepted **13** push-triggered workflow runs; all were still **queued** at inspection, so no conclusions or job logs can yet be reported. In particular, no CI pass is claimed for this update. The runs include parallel five-level structural QA, independent-evidence fail-closed gates, and staging/release regression workflows. The run list is available from the commit's Actions page. Re-check conclusions and job logs after completion.

**Release remains STAGING_HOLD_NOT_RELEASE_READY.** No independent review, audio listening, physical iPhone testing, hosting signoff or production deployment is claimed.


## Follow-up CI inspection — 6 December 2026

The push for task-register commit `106b48b27d9789d6f457020a9f2fb0cc0f66548b` created 13 workflow runs. Job-level inspection found:

- [Go-live evidence QC run 47654267094](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47654267094) — **FAILURE**. Its provisional inventory guard passed (22/22 synthetic forgeries rejected; exact 1,000 structure and zero-approval hold confirmed). The evidence-note validator failed with **32 provenance/note errors**: several earlier notes lack a dated observation, 40-character source/provenance SHA, explicit author-side/non-independent scope, or retained source URL; source-register date/lead mismatches were reported for A1 tasks 0021 and 0024. The new `me` note initially lacked a SHA in Markdown; it was corrected in commit `4a476ba9511c8c3c79abd70caac8e8567872871f` by adding the pinned shortlist blob SHA and an explicit author-side/no-independent-signoff statement. The other reported failures remain unresolved; no validation pass is claimed.
- [Source-scope guard run 47654267130](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47654267130) — its sole `approved-1000-scope-only` job completed **SUCCESS**.
- [Fail-closed regression run 47654267146](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47654267146) — A1, A2, B2 and C1 completed **SUCCESS**; B1 was still queued at inspection.
- [AI-reviewed release readiness run 47654267112](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47654267112) — B1, A2 and B2 structural jobs completed **SUCCESS**; source-binding integrity was in progress and A1/C1 jobs queued.
- Remaining structural, evidence, regression and independent-evidence workflows were still queued/in progress at inspection. No aggregate success is claimed.

The evidence-note validator's exact failures are retained as blockers rather than bypassed. A local note metadata correction does not repair the other historical notes or source-register mismatches. The next CI run after the correction must be inspected before claiming that the correction passes.

Current inventory remains 1,000 written (200 each level), 1,000 review tasks, 189 author-side source-lead tasks, 0 independent checks and 0 approvals. All 1,000 remain on editorial hold.


## 6 December 2026 — A1 “thank” verb exact-sense / CEFR conflict

Added author-side research for task `CEFR1000-A1-0020`:
- `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-THANK-VERB-CEFR-CONFLICT.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-THANK-VERB-CEFR-CONFLICT.md`

**Material finding:** the provisional shortlist places the transitive verb `thank` at A1, but Cambridge Learner’s Dictionary search results explicitly label that verb sense **A2**. Cambridge separately labels the exclamations `thanks` and `thank you` A1; these are different lexical entries/POS and cannot justify A1 for the verb. The fixed expression `thank God/goodness` is separately labelled B1. This is a concrete cross-POS/level conflict and a likely A1 placement risk, not a completed reassignment. The frozen shortlist remains unchanged pending independent adjudication.

Cambridge Grammar distinguishes the verb from the expressions and documents `thank + object`, commonly with `for + noun/-ing`. Existing `I thank my teacher.` is grammatical but formal/habitual in feel without context. Candidate only: `I thanked my teacher for her help.` Myanmar `ကျေးဇူးတင်သည်` is dictionary-style; conversational `ကျေးဇူးတင်ပါတယ်` is register-sensitive and requires fluent review. Cambridge observations were search-result extracts; direct publisher-page access is not claimed. Source URLs and observation date 2026-12-06 are recorded. No WordNet lineage or exhaustive named-entity clearance is claimed.

The review-task register now records five source URLs for this task. Reviewer identity/signature remain null; all review dimensions remain PENDING; approval false; editorial hold true. This is author-side source triage only.

### Fresh canonical inventory recount

Fetched and parsed the current branch shortlist and review-task register after the research update:

| Level | Written | Tasks | Author-side source tasks | Independent checks | Approved | Editorial holds |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 200 | 76 | 0 | 0 | 200 |
| A2 | 200 | 200 | 16 | 0 | 0 | 200 |
| B1 | 200 | 200 | 15 | 0 | 0 | 200 |
| B2 | 200 | 200 | 23 | 0 | 0 | 200 |
| C1 | 200 | 200 | 59 | 0 | 0 | 200 |
| **Total** | **1000** | **1000** | **189** | **0** | **0** | **1000** |

Source URL references: **487**; unique URLs: **371**. These remain author-side leads, not independent checks.

### Actual CI audit — run 47654396394

[GitHub Actions run 47654396394](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47654396394) completed with overall **FAILURE** on commit `5f0219cb488a674fc71072d1b49e08effaa33a4e`. All five level-specific structural jobs succeeded (A1, A2, B1, B2, C1); the C1 common-word packet integrity job also succeeded. Multiple author-side research integrity jobs failed. Decoded logs inspected:

- A2 contextual nouns/quantifiers job `146098241686`: all 61 unit tests passed; subsequent audit failed because the frozen review-task blob SHA no longer matched the mutable current register.
- A1 food/animal job `146098241733`: all 26 tests passed; audit then failed because its pinned current review-task inventory SHA expected `9015471d364ed7e6fada2682dcb4e8d537bb868f`, which was superseded by subsequent research updates.
- Shared source-register/C1 provenance job `146098241828`: 31 evidence-note/source-register provenance failures remain, including missing 40-character SHA markers, missing explicit author-side/non-independent scope, one note without a retained source URL, and date/source-lead mismatches for A1 tasks 0021 and 0024.

Other failed jobs include A2 noun/function-word, A2 cross-publisher and foundational packets, A1 home/room, family/relationship, body-part and locomotion packets, B1 next-tranche, and B2 third-tranche/publisher-conflict integrity. Successful tests do not override subsequent audit failures. These are actual completed job conclusions, not inferred aggregate results. The new `thank` packet was committed after this run and has no CI result yet.

Do not weaken frozen-snapshot or provenance checks. The structural pass establishes only inventory shape, not lexical accuracy or release readiness. The mutable-register SHA coupling in older packet audits needs a deliberate snapshot/version design before it can pass safely.

**Release remains STAGING_HOLD_NOT_RELEASE_READY.** Independent checks/approvals remain 0/1,000. Final George/Emma audio and actual listening signoff, final browser/mobile regression, physical iPhone Safari evidence, measured GitHub Pages headroom, production-preservation receipt and confirmed deployment remain blockers. Main branch, 54 production lessons, separate IELTS bank and established production audio remain untouched.


## Fresh automation-run audit — 2026-12-06

This section supersedes earlier headline counts where the live canonical task register has since changed. The provisional shortlist itself remains unchanged.

| Level | Written | Review tasks | Editorial holds | Independent checks | Independent approvals | Author-side source-lead tasks |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 200 | 200 | 0 | 0 | 76 |
| A2 | 200 | 200 | 200 | 0 | 0 | 16 |
| B1 | 200 | 200 | 200 | 0 | 0 | 15 |
| B2 | 200 | 200 | 200 | 0 | 0 | 23 |
| C1 | 200 | 200 | 200 | 0 | 0 | 59 |
| **Total** | **1000** | **1000** | **1000** | **0** | **0** | **189** |

- Level/headword/POS duplicate keys: 0 (computed across the live shortlist).
- Source URL references in review tasks: 490; unique URLs: 372.
- Shortlist blob SHA: `475e68ae17ab97bd937e73e5ce4794e0dcd76551`; review-task blob SHA: `ce4b22b314b0a53b18b83dda13ad886a5952d7fd`.
- New author-side packet: `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-YOU-ADDRESSED-PRONOUN-EXACT-SENSE.json` and matching Markdown notes. Cambridge Learner's Dictionary search evidence distinguishes addressed-person A1 from generic-you A2. Myanmar pronoun register remains a human-review issue. Direct Cambridge learner-page access, WordNet lineage and exhaustive named-entity screening are not claimed.
- Task `CEFR1000-A1-0005` gained dated source leads only. Reviewer identity/signature remain null; all independent review fields remain PENDING; approval false; editorial hold true.

### Current gate state

Independent English, Myanmar, example and exact-sense/CEFR review: **0/1,000**. Audio generation/listening signoff, final browser/mobile regression, physical iPhone Safari evidence, measured GitHub Pages headroom, formal production-preservation receipt and confirmed production deployment remain unverified or incomplete. Continue staging only; do not publish or merge.


## CI log audit addendum — 2026-12-06

Inspected actual job conclusions and decoded logs from these staging runs:

- [Run 47668450883](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47668450883): the five parallel level-structure jobs A1, A2, B1, B2 and C1 passed; adversarial fail-closed and release-preflight checks passed. The provisional review-provenance job failed with **32 evidence-note/source-register failures**.
- [Run 47668454308](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47668454308): documentary launch gate failed. Its decoded log reported **33 evidence-note provenance failures**, including missing 40-character source/provenance SHAs, missing explicit author-side/non-independent wording, missing source URL/date, and two task/date mismatches (A1-0021 and A1-0024). No approval was inferred.
- [Run 47668471708](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47668471708): documentary launch gate failed again with the same 33-note failure set.
- In the same run family, A2 change exact-sense evidence integrity passed (job 146141785287); A2 world exact-sense integrity was still in progress when inspected; source-scope guard passed (job 14614171787).

The newly added A1 `you` Markdown note initially lacked the validator's required explicit non-independent-signoff sentence and 40-character source/provenance SHA. This was repaired in commit `d5f80e657c6be496c482e6b387d13c3f7e1ba303`. The older failed runs predate that correction; a subsequent passing result has not yet been observed. Other legacy evidence-note failures and the two task/date mismatches remain unresolved. No validation rule was weakened.

The staging-report update itself is not a deployment or final release verification. The latest observed report commit remains staging-only.


## Fresh automation-run research and recount — 2026-12-06

Added an author-side exact-sense packet for `CEFR1000-A1-0021` (`water`, noun):

- `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-WATER-NOUN-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-06-A1-WATER-NOUN-EXACT-SENSE.md`

**Finding:** Cambridge Learner's Dictionary search evidence explicitly labels the selected liquid noun [U] A1, while a distinct area/body-of-water noun sense is A2. Cambridge Essential British English corroborates A1/no plural for the liquid. BBC Learning English explains ordinary water is uncountable (e.g. “some water”, “a glass of water”) and distinguishes plural `waters` for a particular sea, river or lake. The B2 verb `water` (“pour water over plants”) is a separate POS. This prevents a single headword from being assigned one level across unrelated senses.

The shortlist definition (“A clear liquid that people drink”), Myanmar gloss `ရေ`, and example “I drink water every day.” remain unchanged. The example is grammatical, natural present simple and uses the uncountable A1 liquid sense correctly. `ရေ` is an accurate concise everyday gloss; contextual compounds may specify drinking/hot/clean water but are not needed in the base entry. Fluent independent Myanmar review remains pending. Cambridge evidence was observed through search-result extracts; direct publisher-page opening is not claimed. BBC corroborates grammar/countability, not CEFR. No WordNet lineage or exhaustive named-entity screening is claimed.

The task register now records four additional source URLs for A1-0021, observation date 2026-12-06, and an explicit author-side/non-independent note. Reviewer identity/signature remain null; every review dimension remains PENDING; approval false; editorial hold true. The frozen shortlist was not changed.

### Fresh canonical inventory recount

Fetched and parsed the live branch shortlist and review-task register after the update:

| Level | Written | Review tasks | Editorial holds | Author-side source-lead tasks | Independent checks | Approved |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 200 | 200 | 76 | 0 | 0 |
| A2 | 200 | 200 | 200 | 16 | 0 | 0 |
| B1 | 200 | 200 | 200 | 15 | 0 | 0 |
| B2 | 200 | 200 | 200 | 23 | 0 | 0 |
| C1 | 200 | 200 | 200 | 59 | 0 | 0 |
| **Total** | **1,000** | **1,000** | **1,000** | **189** | **0** | **0** |

- Unique level/headword/POS keys: 1,000; duplicates: 0.
- Source URL references: 492; unique URLs: 374.
- Current shortlist blob SHA: `475e68ae17ab97bd937e73e5ce4794e0dcd76551` (unchanged).
- Current review-task blob SHA after A1-0021 evidence update: `337a0452197c1204d6b2a8f292a5de22ba1710e3`.

These 189 source-lead tasks are author-side research, not independent checks.

### CI status for this research update

The Markdown evidence-note commit `fda80eaad77ee81d3ddb3a375efd30ac39e20599` triggered six actual GitHub Actions runs: [47669630746](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47669630746), [47669630711](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47669630711), [47669630718](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47669630718), [47669630656](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47669630656), [47669630655](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47669630655), and [47669630673](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47669630673). All six were **queued** when inspected; no job conclusion or log is yet available, so no PASS is claimed. Inspect completed job conclusions and logs before treating the update as validated.

**Release remains `STAGING_HOLD_NOT_RELEASE_READY`.** Independent English, Myanmar, example and source-backed CEFR checks: 0/1,000. All 1,000 remain on editorial hold. Final George/Emma audio generation and real listening signoff, final browser/mobile regression, physical iPhone Safari evidence, measured GitHub Pages capacity, production preservation receipt and confirmed production deployment remain blockers. Main branch, 54 production lessons, separate IELTS 1,000-word bank and established production audio remain untouched.


## 7 December 2026 — A1 `be` main/linking verb exact-sense research

Added dated author-side research for `CEFR1000-A1-0003`:

- `draft/CEFR-1000-EVIDENCE-2026-12-07-A1-BE-MAIN-VERB-EXACT-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-07-A1-BE-MAIN-VERB-EXACT-SENSE.md`

Cambridge Learner's Dictionary search content explicitly labels the DESCRIBE main-verb use A1 and separately labels progressive auxiliary `be + -ing` A2. Cambridge Grammar Today and British Council beginner grammar corroborate the distinction between main/linking be and auxiliary uses. The existing definition (“To exist or to have a particular quality or identity”) may combine separate uses; this is flagged for independent adjudication without changing the frozen shortlist. Existing example “I want to be a teacher.” is grammatical but contains a want + infinitive construction; “She is a teacher.” is recorded only as a simpler reviewer candidate. Myanmar `ဖြစ်သည်၊ ရှိသည်` is context-sensitive and requires fluent independent review.

The task register gained dated source leads and a packet pointer only. Reviewer identity/signature remain null; all independent dimensions remain PENDING; approval false; editorial hold true. Cambridge labels were inspected in publisher search-result content rather than a recorded manual page-opening audit. No historical WordNet lineage or exhaustive named-entity clearance is claimed.

### Inventory and release state

The canonical shortlist remains exactly 1,000 entries (A1 200, A2 200, B1 200, B2 200, C1 200), with 0 independent checks and 0 approvals; all 1,000 remain on editorial hold. This update adds author-side evidence only and does not alter the provisional shortlist. Existing per-level author-side source-task count is not incremented here because task A1-0003 already had source URLs and a 2026-12-05 observation; this update enriches that existing lead.

The new packet and notes commits were accepted; task-register update commit: `f17e377da5159f7980d04c5bc58e3a37aa77ccb2`. The report is updated separately. CI for the new task-register/report commits must be checked after GitHub creates push-triggered runs; no test pass is inferred here.

Release blockers remain: independent bilingual/example/CEFR review, final George/Emma audio plus real listening signoff, browser/mobile regression, physical iPhone Safari evidence, GitHub Pages hosting measurements, production-preservation evidence and confirmed deployment. Staging only; no merge or publication.


### Per-level release-count snapshot (2026-12-07)

| Level | Written shortlist | Independent checks | Independent approvals | Editorial holds |
|---|---:|---:|---:|---:|
| A1 | 200 | 0 | 0 | 200 |
| A2 | 200 | 0 | 0 | 200 |
| B1 | 200 | 0 | 0 | 200 |
| B2 | 200 | 0 | 0 | 200 |
| C1 | 200 | 0 | 0 | 200 |
| **Total** | **1,000** | **0** | **0** | **1,000** |

These are shortlist/review-register counts, not evidence of linguistic correctness or independent review. No entry has been released from editorial hold.


## 2026-12-07 — B1 independent exact-sense cross-level research lead

Added author-side evidence for `CEFR1000-B1-0402` (independent, adjective). Cambridge Learner's Dictionary search-index observations distinguish the B1 NOT HELPED/NEED sense from B2 NOT RULED/NOT CONTROLLED and NOT INFLUENCED senses. The current B1 shortlist definition (“Not controlled by another person or organisation”) and example (“The team made an independent decision.”) appear to select a B2 sense. This is a high-priority cross-level editorial conflict. A candidate B1 definition/example and Myanmar wording are recorded for human consideration only; the shortlist was not changed. Direct publisher-page inspection is not claimed. All review fields remain PENDING, reviewer identity/signature null, approval false, editorial hold true. WordNet and exhaustive named-entity screening remain incomplete.

Evidence: [JSON](CEFR-1000-EVIDENCE-2026-12-07-B1-INDEPENDENT-ADJECTIVE-CROSS-LEVEL.json) · [Notes](CEFR-1000-EVIDENCE-2026-12-07-B1-INDEPENDENT-ADJECTIVE-CROSS-LEVEL.md)

Commits: review-task update `1d4295131cee95c8514d93f3185cbd2dbbeacdf5`; evidence JSON `2b60733b2a3a69232d3e0cf64132f3759b93784d`; notes `715631cc865b461aa2b5b7cf264f3d54695069e2`.

## Verified baseline and CI audit

Canonical shortlist blob `475e68ae17ab97bd937e73e5ce4794e0dcd76551`: 200 entries per level, 1,000 total. Review-task file initially fetched at blob `c5784762dc4e5e1901e09b4cd1714e3abb1a0e96`; all task dimensions and approvals remain pending/false. The B1 source lead above is not an independent check.

Previously latest completed release-readiness run `47682936298` on commit `f131ffe7041184abdb0b3181e199fa554aedb934` concluded FAILURE. The run exposed 44 jobs; sampled actual job records show B1 and B2 exact-sense research integrity jobs SUCCESS, C1 common-word source packet integrity SUCCESS, while A2 cross-publisher validation and A1 food/animal integrity failed. These are author-side integrity jobs, not independent review. The A2 failure occurred at frozen observation validation despite the adversarial test step succeeding. The new commits have not yet had completed CI conclusions verified.

Release remains fail-closed: 0 independently checked / 1,000 and 0 approved / 1,000. Audio generation/listening, browser/mobile regression, physical iPhone Safari evidence, hosting measurements, production asset preservation and confirmed production deployment remain blockers.


## 2026-12-07 — fresh canonical recount and completed Actions audit (run 47688033056)

The branch files were fetched directly before this recount. Canonical shortlist blob: `475e68ae17ab97bd937e73e5ce4794e0dcd76551`; review-task blob: `2ce3fabf16a298476a56b76aed547dadcd09707d`. The shortlist remains exactly 1,000 entries and the task register exactly 1,000 tasks. There are 1,000 unique (level, headword, POS) keys and no duplicate keys. Source register: 501 URL references, 382 unique URLs; these are author-side leads, not independent checks.

| Level | Written | Review tasks | Editorial holds | Independently checked | Approved | Author-side source-lead tasks |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 200 | 200 | 200 | 0 | 0 | 76 |
| A2 | 200 | 200 | 200 | 0 | 0 | 16 |
| B1 | 200 | 200 | 200 | 0 | 0 | 16 |
| B2 | 200 | 200 | 200 | 0 | 0 | 23 |
| C1 | 200 | 200 | 200 | 0 | 0 | 59 |
| **Total** | **1,000** | **1,000** | **1,000** | **0** | **0** | **190** |

Actual GitHub Actions run [47688033056](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47688033056), triggered for commit `c65650c8775c2e840cc7987899df3c7c4ab1a691`, completed with **failure**. The run exposed 30 jobs: 10 SUCCESS and 20 FAILURE. All five parallel level structural jobs succeeded. Author-side evidence-integrity jobs that succeeded included B2 second-tranche, B1 foundational, C1 common-word, C1 second-pass, and A2 exact-sense checks. Failures include repeated frozen review-task SHA mismatches in A1/A2 audits, a stale B1 cross-publisher packet pin (33 tests ran; 31 passed, 2 failed because the pinned review-task SHA no longer matches the canonical register), and additional A2/B1/B2/C1 tranche/source validators. In A2 cross-publisher, 47 adversarial tests passed, then the audit failed at `actual task blob SHA mismatch`; the test success does not make the job successful. A1 body-part tests passed 28/28 before the audit failed with `tasks Git blob SHA mismatch`. A1 home/room tests passed 26/26 before the same frozen-task SHA audit failure. These checks must be reconciled against immutable packet-era snapshots and current register identity without weakening frozen evidence checks.

The latest staging report is this commit's subject; its own push-triggered CI has not yet been checked. No independent review or approval is claimed. All 1,000 remain on editorial hold. Audio generation/real listening, browser/mobile final regression, physical iPhone Safari review, Pages capacity measurement, production-preservation evidence and confirmed production deployment remain unverified blockers. Main and production assets remain outside this branch's changes.


## 7 December 2026 continuation — B2 empire publisher-level conflict and refreshed CI audit

- Added author-side evidence packet for B2 noun **empire**, task `CEFR1000-B2-0615`: `draft/CEFR-1000-EVIDENCE-2026-12-07-B2-EMPIRE-PUBLISHER-LEVEL-CONFLICT.json` and matching Markdown note. Cambridge English search-index evidence labels the political and business senses C1; Oxford 5000 lists the noun at B2; Oxford Advanced Learner's Dictionary tags the political sense History B2. Cambridge Learner's extract distinguishes the political and business senses but the captured extract did not display a CEFR label. This is a material publisher conflict; no level change is made. The current example selects the political/history sense but presupposes an identifiable empire. Candidate narrower definition/example and Myanmar explanatory gloss are review prompts only.
- Evidence packet commit: `278caca7992ec4c80c92ac5253ae42e296999750`; notes commit: `4ffb705291da2c667653f9cecf320b985cd68151`; review-task source-lead update commit: `2f8a07d154cb6c9227cce88426a0e92881b663ba`. The task's reviewer identity/signature remain null; all review dimensions remain PENDING; approval false; editorial hold retained.
- Fresh canonical recount from current shortlist and review register: {"A1":{"written":200,"tasks":200,"sourceLeadTasks":76,"independentChecks":0,"approved":0,"aiHold":20,"aiPending":180},"A2":{"written":200,"tasks":200,"sourceLeadTasks":16,"independentChecks":0,"approved":0,"aiHold":15,"aiPending":185},"B1":{"written":200,"tasks":200,"sourceLeadTasks":16,"independentChecks":0,"approved":0,"aiHold":20,"aiPending":180},"B2":{"written":200,"tasks":200,"sourceLeadTasks":24,"independentChecks":0,"approved":0,"aiHold":10,"aiPending":190},"C1":{"written":200,"tasks":200,"sourceLeadTasks":59,"independentChecks":0,"approved":0,"aiHold":40,"aiPending":160}}. Totals: 1000 written entries; 1000 review tasks; 1000 unique level/headword/POS keys; 506 source URL references across 385 unique URLs. Independent checks 0; approvals 0. AI-assessment status is separately author-side: A1 20 HOLD/180 pending; A2 15/185; B1 20/180; B2 10/190; C1 40/160; total 105 HOLD, 895 pending, 0 PASS. AI assessments are not independent approvals. All 1,000 shortlist rows remain on editorial hold.
- Actual Actions run [47693784948](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47693784948), triggered by commit `12ee11d2c2aa9a06ce8ea637ec17daddae8c4a95`: **failure**, 44 jobs (13 success, 31 failure, 0 skipped). All five A1–C1 structural matrix jobs succeeded. The final human evidence/production release gate failed closed as expected. Failed author-side research jobs include stale/frozen evidence-binding or provenance checks and several tranche-specific validator/test failures; their failures are not waived. The run predates the empire evidence update.
- No direct manual publisher-page inspection, historical WordNet lineage recovery, exhaustive named-entity screening, independent review, audio listening, physical iPhone QA, hosting signoff or production deployment is claimed. Staging only; no merge, publication, main-branch change or production modification.


## 7 December 2026 continuation — A1 `time` exact-sense source leads

- Task `CEFR1000-A1-0042` now records author-side source URLs and observation date `2026-12-07`: Cambridge Learner's Dictionary (US and UK pages) and Oxford Advanced Learner's Dictionary.
- Cambridge distinguishes the A1 clock-time/particular-point sense (example: “What time is it?”) from A2 measurable duration and occasion senses. Oxford labels the clock-time noun sense Topic Time A1. Sources: https://dictionary.cambridge.org/us/dictionary/learner-english/time ; https://dictionary.cambridge.org/uk/dictionary/learner-english/time ; https://www.oxfordlearnersdictionaries.com/definition/english/time_1
- Editorial risk: the provisional definition “What clocks measure in hours and minutes” describes time broadly and may blur the A2 duration sense. A narrower candidate (“A particular point in the day or night, shown on a clock.”) is recorded for human consideration only. The existing example “What time is it?” fits the A1 clock-time sense. Myanmar gloss `အချိန်` remains provisional and requires fluent Myanmar review. No shortlist content was changed.
- Evidence is an author-side research lead, not independent publisher verification or signoff. Reviewer assignment/signature remain null; all review dimensions remain PENDING; approval false; editorial hold true.
- Task-register update commit: `cbb980369328acfb7c1c7343afa12019a38c85d5` (blob `994800093d23bdbcea296176ef2292dcaa3811b7`).
- Inventory remains A1–C1 200 written entries and 200 tasks per level; 1,000 total; 0 independent checks and 0 approvals. This one added source-lead task raises the author-side source-lead count by one; source leads are not reviews.
- No merge, publication, main-branch change or production deployment. Protected 54 lessons, IELTS 1,000-word bank and established George/Emma production audio remain untouched.



## 7 December 2026 continuation — A1 “an” article sound-rule evidence

- Added author-side research packet `draft/CEFR-1000-EVIDENCE-2026-12-07-A1-AN-ARTICLE-SOUND-RULE.json` and notes `.md`. Commits: packet `b3d70f1704a1e38f550825681b3c0dbc0c2cd8e9`; notes `b737b20207b035ed43ec66915aad462f720fc33e`.
- Updated only task `CEFR1000-A1-0002` in the separate review-task register with dated source leads and the research note. Register commit `1d959d83cc3dc6d3708f84ac9477b0d6aec42ec9`; new register blob `c299b450b08e9ad0b9a4e327ff8ca35a3650c238`.
- British Council beginner and A1–A2 grammar pages and Cambridge Grammar Today support the sound-not-spelling rule and the singular-count-noun context. Their beginner/A1–A2 labels are resource-level descriptions, not item-specific CEFR certification. The existing example “She has an apple” is grammatical; the candidate “We waited for an hour” tests silent-h/vowel-sound selection. The current definition's phrase “next word” is underspecified. Myanmar candidate is explanatory only; no direct Myanmar article equivalent is asserted. Sources observed 2026-12-07: https://learnenglish.britishcouncil.org/free-resources/grammar/english-grammar-reference/indefinite-article?page=1 ; https://learnenglish.britishcouncil.org/free-resources/grammar/a1-a2-grammar/articles-a-an-the ; https://dictionary.cambridge.org/grammar/british-grammar/a-an ; https://dictionary.cambridge.org/uk/grammar/british-grammar/a-an-and-the?q=When+do+we+use+articles .
- Review fields remain PENDING; reviewer identity/signature null; approval false. No shortlist wording or editorial-hold flag changed.

### Actual Actions audit for register commit `cbb980369328acfb7c1c7343afa12019a38c85d5`

- [Five-level structural QA run 47715904365](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47715904365): all five level structural jobs SUCCESS. Of 30 jobs, 13 SUCCESS and 17 FAILURE. Failed source-integrity jobs include A1 article/copula/first-person, A1 school/study and locomotion, B1 foundational, C1 publisher conflict and other historical tranches. A1 baseline log: current review-task inventory SHA mismatch and frozen input SHA map mismatch; B1 foundational baseline: packet-era/current review-task SHA boundary mismatch; C1 conflict suite: current review-task blob SHA mismatch, post-research task SHA mismatch, and a test KeyError because one expected evidence-update object lacked `packet_path`.
- [Independent evidence gate run 47715904421](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47715904421): SUCCESS; the negative assertion correctly confirms authenticated independent evidence is missing. This is not an approval.
- [AI review-register integrity run 47715904330](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47715904330): FAILURE; logs show frozen `review_tasks_blob_sha` and `source_register_blob_sha` mismatches.
- [Source-scope guard run 47715904267](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47715904267): SUCCESS.
- [A2 exact-sense integrity run 47715904283](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47715904283): SUCCESS.

These CI failures are preserved as genuine failures. Frozen snapshot/provenance pins must be reconciled deliberately; no tests or integrity guards were weakened. This report update itself has not yet been validated by a subsequent push-triggered run.


## 7 December 2026 continuation — A1 `old` adjective exact-sense evidence

- Added author-side packet `draft/CEFR-1000-EVIDENCE-2026-12-07-A1-OLD-ADJECTIVE-EXACT-SENSE.json` for task `CEFR1000-A1-0060`. Packet commit: `72b094039559317a82ffe6228955fe5b0f73b809`.
- Cambridge Learner's Dictionary item entry distinguishes A1 lived-long and age-description senses from A2 used/owned-long, former, and old-friend senses. Cambridge general and Essential British entries corroborate distinctions; Oxford corroborates age/not-young senses but no item-level CEFR label is claimed from its retrieved entry. Sources: https://dictionary.cambridge.org/dictionary/learner-english/old ; https://dictionary.cambridge.org/dictionary/english/old ; https://dictionary.cambridge.org/dictionary/essential-british-english/old ; https://www.oxfordlearnersdictionaries.com/definition/english/old . Observation date: 2026-12-07.
- Editorial risk: current example “My grandfather is old” is grammatical but may sound blunt; candidate “The old woman lives near our school” tests the A1 lived-long/person sense. The Myanmar gloss must distinguish age from used/previous meanings and requires fluent native review. Candidate text is not approved.
- Review-task register update commit: `a41742f1fc38985e7603d84a13f88143eeab316a`; task `CEFR1000-A1-0060` remains PENDING in every independent dimension, reviewer identity/signature null, approval false, editorial hold true. This is author-side research, not independent verification.
- Historical WordNet lineage remains unestablished; named-entity/homonym screening is not exhaustive. No shortlist content or approval flags changed.
- Push-triggered workflow runs for the register commit: `47730011373` queued/no conclusion (CEFR 1000 release gate adversarial regression (staging only)); `47730011356` queued/no conclusion (CEFR-1000 staging structural QA); `47730011362` queued/no conclusion (CEFR 1000 go-live evidence QC (staging only; NO deployment)); `47730011563` queued/no conclusion (CEFR-1000 AI review register integrity (staging only)); `47730011405` queued/no conclusion (CEFR-1000 five-level structural QA (staging only)); `47730011349` queued/no conclusion (CEFR 1000 review selection structural QA (staging only, never deploy)); `47730011519` queued/no conclusion (CEFR-1000 fail-closed QA); `47730011408` queued/no conclusion (CEFR-1000 provisional and release-gate regressions (staging only)).


## 7 December 2026 — A1 `old` age/register and cross-sense evidence addendum

- Added author-side packet `draft/CEFR-1000-EVIDENCE-2026-12-07-A1-OLD-AGE-REGISTER-AND-EXAMPLE-REVIEW.json` for `CEFR1000-A1-0060`; commit `7264c02d1539443ff763d1570630e063582ef7b5`.
- Cambridge Learner's Dictionary search-index evidence observed 7 December explicitly labels the lived-long/no-longer-young adjective sense A1, while used/owned-long, former/from-a-previous-time, and old-friend/known-for-a-long-time senses are separately labelled A2. Cambridge English independently presents A1 age/not-young senses and distinguishes from-the-past uses. URLs and observation scope are retained in the packet.
- Oxford Advanced Learner's Dictionary search-index extract corroborates the age/not-young versus not-new distinctions and warns that calling a person “old” can sound too direct; “older” may be preferred. No Oxford CEFR level is asserted.
- Editorial risk: the shortlist Myanmar gloss “အသက်ကြီးသော၊ ဟောင်းသော” may conflate the A1 person-age sense with A2 object-used/former senses. The packet records a narrower Myanmar explanatory candidate and two example candidates for human consideration, not automatic replacement. The existing “My grandfather is old” is grammatical but may be socially blunt depending on context.
- This is author-side source triage only. The review-task register and shortlist were not modified; all review dimensions remain pending, approval false, editorial hold true. Historical WordNet lineage and exhaustive named-entity screening remain unresolved.

## 7 December 2026 fresh verification — A1 `old` source recheck and fail-closed run audit

- Rechecked the existing author-side packet for `CEFR1000-A1-0060` against current Cambridge Learner's Dictionary and Oxford Advanced Learner's Dictionary search extracts on 2026-12-07. Cambridge explicitly labels both “having lived or existed for a long time” and the age-description/question sense A1; it separately labels “used or owned for a long time”, “former/from the past”, and “old friend (known for a long time)” A2. Sources: https://dictionary.cambridge.org/dictionary/learner-english/old ; https://dictionary.cambridge.org/dictionary/english/old ; https://dictionary.cambridge.org/dictionary/essential-british-english/old . Oxford corroborates the age/not-young and former/previous senses, but the retrieved entry does not supply item-specific CEFR labels: https://www.oxfordlearnersdictionaries.com/definition/english/old . Oxford topic metadata is not treated as CEFR certification. The existing A1 candidate example “The old woman lives near our school” is syntactically complete and targets the lived-long person sense; its Myanmar gloss remains provisional and requires fluent native review. No shortlist wording or level was changed; no independent review is claimed.
- Existing evidence packet blob: `1454b82d73c5f10fc05027f4a3c393fec8d39646`. Review task `CEFR1000-A1-0060` remains PENDING in all dimensions; reviewer identity/signature null; approval false; WordNet and named-entity checks pending.
- Actual Actions run [47740739840](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47740739840), branch-head commit `c1b23cc28acd33ce417f5dd040588fd0252ff0cd`: **FAILURE**. Job conclusions: 30 total, 11 success, 19 failure, 0 skipped. Parallel level structural jobs: A2: SUCCESS; B1: SUCCESS; B2: SUCCESS; C1: SUCCESS; A1: SUCCESS. The A1 education/social noun job failed because its fixture asserts that the `home` task has empty `source_evidence_urls`, while the current register contains two author-side Cambridge URLs; its frozen shortlist/task SHA pins are also stale. The B1 foundational job failed on a packet-era/current review-task SHA boundary mismatch. Other historical tranche validators also fail on frozen source/task snapshots; do not weaken tests or rewrite historical snapshots to hide drift. A1, A2, B1, B2 and C1 structural checks all succeeded, but that does not override the failing evidence/provenance jobs or the final release gate.
- Branch-head snapshot at audit: `c1b23cc28acd33ce417f5dd040588fd0252ff0cd`. No merge, publication, main-branch change, production deployment or shortlist edit. Keep all 1,000 entries on editorial hold.


## 7 December 2026 continuation — fresh A1 `thank` verb source recheck

- Added fresh dated author-side packet `draft/CEFR-1000-EVIDENCE-2026-12-07-A1-THANK-VERB-FRESH-RECHECK.json` (commit `04eeb01defbb5457a75b201952382d0fda6730fae`). Cambridge Learner's Dictionary and Cambridge Essential 2nd-edition extracts classify the transitive verb `thank` as A2; the Oxford 3000 official PDF extract lists `thank v.` as A1. This is a same-POS publisher conflict. Cambridge's A1 `thanks` / `thank you` exclamations are separate lexical entries and cannot settle the verb classification. Cambridge Grammar Today distinguishes the transitive verb construction from the expressions.
- Evidence URLs and observation date (2026-12-07) are recorded in the packet. Candidate `I thanked my teacher for her help.` remains an example-review suggestion only; Myanmar register/naturalness remains unreviewed. No shortlist change or CEFR decision made.
- Review-task register updated (commit `e858ac13b8982ac108ba50cf0a94f2ec113948bd`, blob `a1cab7442390c32d292c2aeb27e84709e2e68b78`). Task `CEFR1000-A1-0020` remains pending, reviewer null, all review dimensions pending, approval false. Author-side research is not independent review; WordNet and exhaustive named-entity checks remain unverified.
- Canonical shortlist remains 1,000 entries, 200 each A1–C1, with 0 independent approvals. All 1,000 remain on editorial hold. No main/production changes, merge, publication or deployment.


## 7 December 2026 — current branch recount and Actions audit after fresh A1 `thank` evidence

- Current canonical shortlist blob `475e68ae17ab97bd937e73e5ce4794e0dcd76551`; review-task blob `a1cab7442390c32d292c2aeb27e84709e2e68b78`. Programmatic recount: A1 200, A2 200, B1 200, B2 200, C1 200 (1,000 total); unique level/headword/POS keys 1000/1,000; duplicate keys 0. Editorial holds remain A1 200, A2 200, B1 200, B2 200, C1 200; approved flags remain zero at every level. Review register has 1000 tasks; 1000 pending independent-review tasks; independent approvals 0/1,000.
- [AI review register integrity run 47763708317](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47763708317): FAILURE. Actual job log reports `review_tasks_blob_sha` and `source_register_blob_sha` frozen input Git blob SHA mismatches. This is an immutable historical snapshot-binding issue; do not disable or weaken the validator. Reconciliation must preserve historical snapshot evidence while adding a current explicit snapshot/manifest.
- [Five-level structural QA run 47763708295](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47763708295): 16 jobs returned, all QUEUED at audit time; A1–C1 results not yet available, so no structural PASS claimed.
- [Staging structural checks run 47763708247](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47763708247): 8 jobs QUEUED at audit time.
- [Independent evidence gate run 47763708313](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47763708313): gate job QUEUED; no conclusion yet. [Source-scope guard run 47763708273](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47763708273): SUCCESS (scope guard only, not approval).
- Evidence packet commit `04eeb01defbb5457a75b201952382d0fda6730fae`; task-register commit `e858ac13b8982ac108ba50cf0a94f2ec113948bd`. Report commit follows separately. No shortlist edits, reviewer assignments, approvals, main/production changes, merge, publication or deployment.
