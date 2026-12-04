# CEFR-1000 staging report addendum — 2026-12-04 A1 `be`

**Branch:** `cefr-5000-bilingual-qa-staging`  
**Scope:** user-approved CEFR A1–C1 1,000-word project only.  
**Disposition:** `STAGING_HOLD_NOT_RELEASE_READY`.

## New exact-use research

Added an author-side research packet for `CEFR1000-A1-0003`, headword **be** (verb), without modifying the canonical shortlist or review-task file:

- `draft/CEFR-1000-EVIDENCE-2026-12-04-A1-BE-DESCRIPTION-SENSE.json`
- `draft/CEFR-1000-EVIDENCE-2026-12-04-A1-BE-DESCRIPTION-SENSE.md`

Publisher evidence observed 2026-12-04:
- [Cambridge Learner's Dictionary](https://dictionary.cambridge.org/dictionary/learner-english/be): search-index extract labels the description/linking use A1, existential and position uses separately A1, and auxiliary `be + present participle` A2. Direct page access is not confirmed in this run.
- [Cambridge Dictionary](https://dictionary.cambridge.org/dictionary/english/be): search-index extract corroborates A1 description/linking use; direct page access is not confirmed.
- [Oxford Advanced Learner's Dictionary](https://www.oxfordlearnersdictionaries.com/us/definition/english/be_1): search-index extract distinguishes linking, existence, location and other uses; no CEFR label is claimed from this entry.
- [Oxford CEFR methodology](https://www.oxfordlearnersdictionaries.com/about/wordlists/cefr): search-index extract explains that CEFR grades language skills, not individual words/grammar points; Oxford wordlists are learner guidance.

Editorial issue: the provisional definition (“To exist or to have a particular quality or identity”) blends several uses. The current example (“I want to be a teacher.”) is grammatical but introduces the `want + to-infinitive` and become/future-identity frame. A clearer original example candidate for the selected A1 description/occupation use is **“Mya is a nurse.”** A Myanmar explanatory candidate and reviewer prompts are in the note; neither is approved copy.

No historical WordNet mapping or exhaustive named-entity screening is claimed. No independent review, reviewer, signature, or approval is claimed. The packet records the frozen shortlist blob `475e68ae17ab97bd937e73e5ce4794e0dcd76551` and task blob `65eba56ded2367065c69c0aaf7e7a07a5eff2d72` at research time.

Commits:
- JSON packet: `ebfaa3000d9c081c438d434a3b454efcf74f5e4f`
- Editorial note: `46b4bc469e512f0c16db7b875441782eff296dd9`

## Actual CI/log review

- [Run 47298251244](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47298251244): 30 jobs were returned. Structural checks for A1, A2, B1, B2 and C1 passed; multiple author-side research-integrity jobs failed due to stale frozen review-task blob pins, a hard-coded observation-date set that omitted 2026-12-04, and a frozen input SHA map mismatch. Specific log examples:
  - shared evidence-note test expected only dates 2026-11-30/12-01/12-02 and rejected the legitimate 2026-12-04 observation;
  - A1 locomotion audit rejected a frozen task SHA mismatch;
  - A2 foundational audit test rejected a task-blob SHA mismatch;
  - A1 article/copula audit rejected a frozen input SHA map mismatch;
  - A2 comparative and noun/function-word tests expected old task blob `b69eb17ce4bef363c774024439c2e2f928e68500`, while the checked-out canonical file was `65eba56ded2367065c69c0aaf7e7a07a5eff2d72`;
  - A1 education/social audit rejected the task Git blob SHA;
  - A2 lexical-conflict audit rejected the task blob SHA.
- Research jobs that did pass in that run include B2 core and second-tranche, A1 food/animal, A1 family/relationship, A1 locomotion adversarial tests (the subsequent audit step failed), B1 tranches, A2 verb/noun tests (the baseline test failed on SHA), A2 core-sense, A2 temporal/quantifier, B2 third tranche, C1 racism and C1 implement.
- [Run 47301752572](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47301752572) returned one completed job, **“Assert authenticated evidence is missing”**, conclusion **success**. This is a successful fail-closed assertion that required authenticated evidence is absent; it is not a release pass.

These failures are not waived. They require pin reconciliation or tests that correctly accept dated, per-record evidence without weakening source/task identity checks. No run is described as a complete release-readiness pass.

## Current written and review counts

| Level | Written | Independently checked | Approved |
|---|---:|---:|---:|
| A1 | 200 | 0 | 0 |
| A2 | 200 | 0 | 0 |
| B1 | 200 | 0 | 0 |
| B2 | 200 | 0 | 0 |
| C1 | 200 | 0 | 0 |
| **Total** | **1,000** | **0** | **0** |

The canonical review-task file remains 1,000 tasks, 200 per level, with 0 approvals. Its existing author-side source-lead inventory is 127 tasks, 254 URL references and 183 unique URLs; the new `be` packet is separate and is not silently counted as an independent check or canonical task-file source lead. All 1,000 shortlist entries remain on editorial hold.

## Release blockers remain

- Independent English, fluent Myanmar, example, exact-sense/CEFR, WordNet, named-entity and cross-level review: **0/1,000 independently checked; 0 approved**.
- Final shortlist George/Emma British audio and real listening: **not verified; 0/4,000 listening signoffs**.
- Browser/mobile regression against the approved final manifest: **not verified**; prior browser simulations do not establish physical iPhone Safari QA.
- Physical iPhone Safari evidence: **absent**.
- GitHub Pages actual artifact/build/bandwidth headroom measurements: **not verified**.
- Formal preservation receipt for 54 lessons, separate IELTS 1,000-word bank and established George/Emma production audio: **absent**.
- Confirmed production deployment: **not performed**.

No main-branch write, merge, publication, deployment, production-asset edit, or approval-field change was performed. This addendum is a staging research/status record only.


## Follow-up provenance repairs (2026-12-04)

The fresh push run for the report addendum was [47314375791](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47314375791). Its documentary job failed because the shared evidence-note test still hard-coded the prior date set and rejected the newly valid 2026-12-04 observation. The five-level structural run [47314375812](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47314375812) was queued at inspection; the separate staging structural run [47314375909](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47314375909) had A1/A2 structural jobs pass, while its provisional provenance job failed on the same date assertion. The independent evidence gate [47314375831](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47314375831) successfully asserted that authenticated evidence is missing; this is a deny-by-default check, not release approval.

Applied narrow staging-only repairs:
- `tests/test_cefr1000_evidence_notes.py`: permit the legitimate 2026-12-04 observation date while retaining the per-task source/date matching assertions — commit `3916880cc08bac7048a442d725eb87bc92a6425f`.
- A1 locomotion current task blob pin updated to the actual canonical task blob SHA — `5072f7e6f3c0b329aeaa6189d0291361a3235cc3`.
- A1 education/social current task blob pin updated to the actual canonical task blob SHA — `4b70e31beaf86e0d3ece103fc2bdd12d222e7220`.
- A2 lexical-conflict current task blob pin updated to the actual canonical task blob SHA — `3241481dbad13e3756a3cc9ffcc86971126d5221`.

These changes update only author-side test/audit provenance. They do not rewrite the frozen task file, relax reviewer/signoff requirements, or change any approval. The A1 foundational and article/copula failures and remaining stale task-SHA checks still require diagnosis. No follow-up run for these four repair commits has yet been verified; do not infer a CI pass.
