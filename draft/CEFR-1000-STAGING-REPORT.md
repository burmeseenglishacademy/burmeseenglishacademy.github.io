# CEFR-1000 staging report

**Observed:** 2026-12-01  
**Branch:** `cefr-5000-bilingual-qa-staging`  
**Scope:** the user-approved 1,000-word CEFR A1–C1 project only. This is not the superseded 5,000-word plan.  
**Release state:** `STAGING_HOLD_NOT_RELEASE_READY`

## Written and independently checked counts

“Written” below means the existing provisional first-pass shortlist entry is present. It does not mean the entry is correct or approved.

| Level | Written shortlist entries | Independent checks completed | Independently approved | Tasks with author-side source leads |
|---|---:|---:|---:|---:|
| A1 | 200 | 0 | 0 | 2 |
| A2 | 200 | 0 | 0 | 2 |
| B1 | 200 | 0 | 0 | 5 |
| B2 | 200 | 0 | 0 | 6 |
| C1 | 200 | 0 | 0 | 40 |
| **Total** | **1,000** | **0** | **0** | **55** |

The review-task file contains 1,000 tasks and 123 author-side source URLs across 55 tasks. These are research leads only. They do not count as independent source verification, human review or approval. All 1,000 entries remain on editorial hold.

## Substantive research added

A dated 19-entry C1 risk-tranche research log was added at `draft/CEFR-1000-SOURCE-EVIDENCE-RESEARCH-LOG.json`. It records the shortlist sense, Myanmar first-pass meaning, example, publisher URLs, observed CEFR labels, sense alignment and unresolved risks.

High-priority C1 conflicts or cautions identified:

- **racism:** Cambridge and Oxford list B2, not the shortlist's C1.
- **signature:** Cambridge lists the handwritten-name sense at B1 and Oxford lists the noun at B2, not C1.
- **diverse:** Cambridge and Oxford list B2, not C1.
- **functional:** Cambridge learner entry indicates B2 while Oxford lists C1; retain as a publisher disagreement.
- **spy:** Cambridge learner entry indicates B1 while Oxford lists C1; retain as a publisher disagreement.
- **asset:** Cambridge marks the useful-quality/person and financial-asset senses C1 while Oxford lists the noun at B2; the current definition blends distinct senses.
- **upgrade:** Cambridge lists the relevant verb sense at B2, not C1.
- **discipline:** Cambridge lists the training/self-control noun sense at B2; the current wording combines related but distinguishable meanings.
- **dominant:** Oxford lists the adjective at B2, not C1.
- **furthermore:** Cambridge lists the linking adverb at B2, not C1.
- **interpretation:** Oxford lists the noun at B2, not C1.

Other findings: Cambridge supports C1 for the moral adjective sense of **noble** and for the pregnancy-ending sense of **abortion**; Cambridge and Oxford support C1 for **integration**; Oxford lists **advocate**, **custody**, **excess**, and **operational** in its C1 section. The current **custody** definition joins child-custody and detention senses and needs disambiguation. **Treasury** has an exact Cambridge learner-dictionary definition but no displayed CEFR label in the observed entry and was not found in the Oxford 5000 search; no level is inferred from absence.

Source provenance is explicitly marked author-side automated research only. All 19 records also now include Myanmar-meaning prompts, example-grammar observations and sense-disambiguation notes; these are explicitly marked `AUTHOR_SIDE_OBSERVATION_NOT_REVIEWED`. Cambridge direct-page opens returned 403 for some pages, so reviewers must reopen publisher pages themselves. Oxford's official British-English Oxford 5000 by CEFR PDF was opened and searched directly. None of these observations changes any reviewed or approved flag.

## Structural and release safeguards

Added a read-only fail-closed validator at `scripts/qa/validate_cefr_1000_release.py` and a GitHub Actions workflow at `.github/workflows/cefr-1000-release-readiness.yml`.

The workflow is scoped to pushes on this staging branch and manual dispatch. It defines parallel A1, A2, B1, B2 and C1 structural jobs, a whole-manifest structural job, and a separate release-readiness job. The validator checks exact per-level counts, task-to-entry provenance linkage by headword, POS, source path, source index and source blob SHA, unique task IDs, duplicate headword/POS/sense records and required review dimensions. Its release mode requires human task approvals and evidence for every release gate; it does not write or promote any approval.

A same-run data-shape audit of the fetched repository files found:
- 1,000 shortlist entries and 1,000 review tasks;
- exactly 200 entries and 200 tasks at each of A1, A2, B1, B2 and C1;
- zero duplicate task IDs, zero duplicate same-level headword/POS/sense keys and zero task-link mismatches;
- all four added provenance/conflict review dimensions present on all 1,000 tasks;
- zero approvals.

This is a data-shape audit, not a GitHub Actions pass. No push-run ID, job conclusion or job log was available through the connected workflow-run read action in this run; the available commit-run read returned no PR-triggered runs for the workflow commit. Therefore CI execution remains **NOT VERIFIED** and no Actions pass is claimed.

Implementation commits:
- Initial research log: `4e7fe65578a8dbd30b51a69fcba81a21f8b6f3e4`
- Myanmar/example editorial prompts added to research log: `1c301495fb27a4dc59241c1c6b78464b3d06cbdb`
- Release-gate evidence manifest: `71b588bfd7dac9bcc1af69672dc43590534f9beb`
- Review-task provenance/conflict dimensions: `0ee1085c679941fe54c9b260c9a540d1de3a0977`
- Validator initial implementation: `dd9483b3a11d38ba9f206de808005d9395921438`
- Validator exact-sense/source-key matching: `1a0096b90f4c156dc88e186f443ca61eeaccefb0`
- Validator SHA-256 manifest and numeric run-ID validation: `dfbe3f7ea0423b2fd18669908970e9040e1f1c4e`
- GitHub Actions workflow: `72a0369ab144af268d78434829bc1f1b7cb1fba7`

## Remaining release blockers

| Gate | Evidence state |
|---|---|
| Independent English, fluent Myanmar, original example, exact-sense/CEFR, named-entity, legacy WordNet and cross-level review | 0/1,000 independently checked; all pending |
| George and Emma British headword + example audio | Not generated for final shortlist; 0 clips signed off |
| Real listening signoff for both voices | Not performed |
| Browser and mobile regression | Workflow added; actual run/job results not verified |
| Physical iPhone Safari review | No evidence |
| GitHub Pages hosting capacity | Official limits recorded; actual repository/site size, build duration and traffic headroom not measured |
| Confirmed production deployment | Not verified; no production release performed |
| Preservation of 54 lessons, separate IELTS 1,000-word bank and established production audio | No production assets changed by this staging work; before/after checksum evidence still required |

The official GitHub Pages limits reference is https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits. It documents a recommended 1 GB source-repository size, a 1 GB published-site maximum, a 10-minute deployment timeout, a soft 100 GB/month bandwidth limit and a soft 10-builds/hour limit (with the stated custom-Actions exception). Actual project measurements remain outstanding.

The machine-readable gate checklist is `draft/CEFR-1000-RELEASE-GATE-EVIDENCE.json`. All seven gates remain `NOT_VERIFIED`. Do not merge, publish, alter `main`, or claim launch readiness until independent human evidence, audio/listening, browser/mobile, physical iPhone, hosting, deployment and production-asset preservation gates all pass.
