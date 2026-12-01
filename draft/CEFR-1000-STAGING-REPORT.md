# CEFR-1000 staging report

**Observed:** 2026-12-01  
**Branch:** `cefr-5000-bilingual-qa-staging`  
**Scope:** user-approved 1,000-word CEFR A1–C1 project only; not the superseded 5,000-word plan.  
**Release state:** `STAGING_HOLD_NOT_RELEASE_READY`

## Written and independently checked counts

“Written” means the provisional first-pass shortlist entry is present. It does not mean the entry is correct or approved.

| Level | Written shortlist entries | Independent checks completed | Independently approved | Tasks with author-side source leads |
|---|---:|---:|---:|---:|
| A1 | 200 | 0 | 0 | 2 |
| A2 | 200 | 0 | 0 | 2 |
| B1 | 200 | 0 | 0 | 15 |
| B2 | 200 | 0 | 0 | 23 |
| C1 | 200 | 0 | 0 | 42 |
| **Total** | **1,000** | **0** | **0** | **84** |

The review-task file contains 1,000 tasks, 174 source-URL references (137 unique URLs) across 84 tasks. These are author-side research leads only, not independent verification. All 1,000 entries remain on editorial hold.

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

## Existing research and review safeguards

The prior C1, A2, B1 and B2 research packets remain author-side leads only. They do not alter the provisional CEFR levels or independent-review status. Historical WordNet synset mapping and full named-entity screening remain unperformed; exact version/synset provenance must be recorded if WordNet is later used.

The structural workflow retains parallel A1/A2/B1/B2/C1 level jobs, whole-manifest structural checks and the fail-closed human/production release gate. This run added a second B2 author-side integrity job; no review/approval field was promoted.

## CI execution state and code review

The workflow definition was updated in commit `f096c711e9ea33420eb1854675af61dd28d02493` to include the B2 second-tranche test/audit in parallel with the existing research-integrity jobs. The subsequent audit code fix is `24e527e6ecafc698cfe211e509e306f614f67475`.

A post-write code review found that the new audit's Git blob hash separator was escaped as a literal backslash-plus-zero rather than the required NUL byte. This was repaired in `24e527e6ecafc698cfe211e509e306f614f67475`. Comparing the prior report commit `bb87e8d509654ea8cd7944d95d758862a9b649b8` with the fix commit confirms exactly one file changed: `scripts/qa/audit_cefr1000_b2_second_tranche.py` (one line added, one removed).

A same-turn repository data audit confirms:
- exactly 1,000 shortlist entries and 1,000 review tasks;
- exactly 200 entries and tasks at each of A1, A2, B1, B2 and C1;
- ten new B2 research records each link to exactly the intended task and shortlist entry;
- every packet source URL is present in the corresponding author-side task lead list;
- all ten task records remain pending/unapproved and all ten shortlist entries remain on editorial hold;
- the new test file contains 20 adversarial test cases.

These are repository-content checks, not executed Python or Actions test results. The connected commit-status read returned no status records for the audit fix. The available commit-workflow-run read is limited to pull-request-triggered runs and returned no run for the push commit. Consequently the final push-run ID, job conclusions and logs are **NOT_VERIFIED**. The presence of the workflow and static repository checks are not a CI pass.

## Release blockers

| Gate | Evidence state |
|---|---|
| Independent English, fluent Myanmar, example grammar, exact-sense/CEFR, named-entity, historical WordNet and cross-level review | **0/1,000 independently checked; 0 approved** |
| British George + Emma headword and example audio | Not generated for final shortlist; 0 final clips signed off |
| Real human listening signoff for both voices | Not performed |
| Browser and mobile regression on final approved manifest | Existing CI coverage is not release-commit evidence for an approved manifest; current final run not verified |
| Physical iPhone Safari review | No physical-device evidence |
| GitHub Pages hosting capacity | Official limits recorded; actual published artifact, build duration, bandwidth and headroom not measured |
| Confirmed production deployment | Not performed; no production release |
| Production asset preservation | No production assets changed by staging research; formal before/after checksums and preservation receipt still required for 54 lessons, separate IELTS 1,000-word bank and established George/Emma audio |

The official GitHub Pages limits reference is https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits. Actual repository/published artifact size, deployment duration and traffic headroom remain unmeasured.

## Protected production and branch policy

All work in this run targeted `cefr-5000-bilingual-qa-staging`. No merge, publish, production deploy or main-branch write was requested or performed. The 54 lessons, separate IELTS 1,000-word bank, established George/Emma production audio and privacy assets were not intentionally edited. A formal before/after checksum receipt is still required before any eventual launch.

## Implementation commits

- Review-task author-side source leads: `d64c4553677f0acefb127b3ee06ab96f5fde2637`
- New B2 research packet: `bd0f939353d014aabe994366464a9c9ef85a888e`
- B2 research note: `9c9ec77c2e8128af84ff538228ac5eea9aba885c`
- B2 fail-closed audit: `f542bf898011424d6190e8809a76faa4f2bb2d2c`
- B2 adversarial tests: `66435fa8fe698bbdd74b905929a7225df8593bbd`
- Workflow integration: `f096c711e9ea33420eb1854675af61dd28d02493`

All new evidence is dated 2026-12-01. This report is staging-only and does not claim independent verification or release readiness.
