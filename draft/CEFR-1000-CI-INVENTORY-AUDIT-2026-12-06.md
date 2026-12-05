# CEFR-1000 CI and inventory audit — 6 December 2026

Scope: user-approved 1,000-word A1–C1 project only. This is an author-side operational audit, not independent linguistic review or release approval.

## Verified staging snapshot

Authorized branch: `cefr-5000-bilingual-qa-staging`
Branch head at inspection: `40b1c4510d62235b23520d2a6ff66dced5bd9256`.

The canonical shortlist and review-task JSON were fetched from this branch and parsed directly. Results:

| Level | Written shortlist | Unique level + headword + POS | Review tasks | Independently checked | Approved |
|---|---:|---:|---:|---:|---:|
| A1 | 200 | 200 | 200 | 0 | 0 |
| A2 | 200 | 200 | 200 | 0 | 0 |
| B1 | 200 | 200 | 200 | 0 | 0 |
| B2 | 200 | 200 | 200 | 0 | 0 |
| C1 | 200 | 200 | 200 | 0 | 0 |
| **Total** | **1,000** | **1,000** | **1,000** | **0** | **0** |

All 1,000 shortlist entries still have `editorial_hold=true`; all entry-level English, Myanmar, example and level review flags remain false. The shortlist's release status remains provisional / do-not-publish. These structural counts do not establish lexical accuracy.

## Actual Actions run and job logs

Run: [47570710036](https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/47570710036).

The connector returned 30 completed jobs: **11 success, 19 failure**. All five level-specific structural jobs succeeded (A1, A2, B1, B2, C1). Successful research-integrity jobs included A2 exact-sense, B1 foundational, B2 core and second-tranche, C1 second-pass and common-word, and the A1 SMALL evidence job.

The 19 failed author-side research-integrity jobs are not to be treated as linguistic failures of the 1,000 entries; they are failures of frozen evidence/provenance assertions and adversarial test suites. Representative actual log findings:

- A1 common verbs: task `have` has a source-date mismatch and exact source-URL-list mismatch.
- B1 foundational: packet-era/current review-task SHA boundary mismatch.
- A1 articles/copula/first-person: current review-task inventory SHA and frozen input SHA map mismatch.
- A2 cross-publisher: actual task blob SHA mismatch.
- A2 temporal/quantifier: review-task blob SHA mismatch.
- A1 food/animal: current review-task inventory SHA mismatch; observed digest `ab1337baa722de9bf374e4f9a5c63cabd7492601`.
- A2 comparative lexical conflict: observed task SHA `1337baa722de9bf374e4f9a5c63cabd7492601` did not match frozen expected `b69eb17ce4bef363c774024439c2e2f928e68500`.
- A2 noun/function-word: the same observed-versus-expected task digest conflict.
- A1 family/relationship: historical task snapshot expects pre-existing source URLs/dates/provenance to remain unchanged, but the current task snapshot differs.
- A2 lexical-conflict tranche: frozen review-task Git blob SHA mismatch.

The logs show that some adversarial test steps themselves completed successfully before the subsequent frozen-snapshot validation failed. The failures must not be “fixed” by weakening provenance checks, silently replacing historical observations, or changing approval state. A safe repair requires explicit versioned snapshots or migration-aware fixture expectations that preserve the original packet bytes and provenance.

## Release gate interpretation

The structural pass is limited to count, uniqueness and task linkage. It is not an end-to-end release pass. Independent human English, fluent Myanmar, example and source-backed CEFR signoffs remain **0/1,000**. Complete British George/Emma audio generation plus real listening signoff, final browser/mobile regression on the release candidate, physical iPhone Safari evidence, measured GitHub Pages hosting limits, production-asset preservation verification and confirmed production deployment remain blockers.

No reviewer identity or signature was fabricated. No reviewed/approved flags were promoted. No main-branch change, merge, publication or deployment was made. The 54 production lessons, separate IELTS 1,000-word bank and established production audio remain out of scope and unmodified.

**Decision: STAGING ONLY — RELEASE NOT READY.**
