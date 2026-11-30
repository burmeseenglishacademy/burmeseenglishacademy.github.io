# CEFR-1000 cross-level exact-sense blocker register — 2026-11-13

**Scope:** approved 1,000-total target only; staging branch `cefr-5000-bilingual-qa-staging`. This is an internal editorial triage record, **not independent review, CEFR certification, or permission to publish**.

## Reproducible snapshot
Read `draft/CEFR-1000-PROVISIONAL-SHORTLIST.json` from staging on 2026-11-13; blob SHA `475e68ae17ab97bd937e73e5ce4794e0dcd76551`. The 1,000 entries contain 200 first-pass English definitions, Myanmar meanings and examples per level (A1/A2/B1/B2/C1). Independent approvals are **0/200 for every level**. All 200 per level lack populated `source_level`; `source_english` and `source_burmese` are also empty. This is a **manifest field audit**, not a claim that external research was performed for every entry.

| Level | First-pass written | Independently approved | Missing source_level | Release |
|---|---:|---:|---:|---|
| A1 | 200 | 0 | 200 | HOLD |
| A2 | 200 | 0 | 200 | HOLD |
| B1 | 200 | 0 | 200 | HOLD |
| B2 | 200 | 0 | 200 | HOLD |
| C1 | 200 | 0 | 200 | HOLD |

## High-priority review tickets, preserving source identity
1. **A1 `i`, pronoun** — source `draft/A1-EDITORIAL-STARTER.json`, index 3, blob `ff1e93f60828ef2f94c9146522ce94075183b0ae`. Manifest headword is lowercase `i`, but the original example is `I am a student.`. Normalize the orthographic display to capital `I` only after confirming canonical headword rules; check normalization-based deduplication. Myanmar `ကျွန်တော်၊ ကျွန်မ` is context-sensitive and should not be replaced by a single gendered gloss without review.
2. **B1 `independent`, adjective** — source `draft/A2-C1-EDITORIAL-STARTER.json`, index 11, blob `b04dd85db5cfae131c25aa4c73109778991b6fdc`. Definition `Not controlled by another person or organisation.`; example `The team made an independent decision.`. Ask reviewers to distinguish institutional autonomy from a decision made without influence; verify example alignment and Myanmar `အမှီအခိုကင်းသော၊ လွတ်လပ်သော`.
3. **B1 `wonder`, verb** — same source, index 13. `I wonder why the shop is closed today.` exemplifies curiosity rather than amazement. Explicitly restrict the CEFR lookup to the curiosity verb sense, not the unrelated noun or amazement senses.
4. **B2 `anniversary`, noun** — same source, index 107. Example `The company celebrated its tenth anniversary.`; inspect the commemorative-date sense specifically. Prior staging research flagged a possible B1-versus-B2 conflict; do not silently relevel or treat that prior self-research as independent approval.
5. **C1 `signature`, noun** — same source, index 75. Example `Please add your signature at the bottom of the form.`; this is the handwritten-name sense, not `signature` as a distinctive characteristic. Prior research flagged a possible B1-versus-C1 conflict. Seek exact-sense independent adjudication.
6. **C1 `upgrade`, verb** — same source, index 263. `We will upgrade the software next month.` is the improvement/replacement sense; prior research flagged possible B2-versus-C1 conflict. Do not infer C1 from technical subject matter.
7. **C1 `neutral`, adjective** — same source, index 155. `The mediator remained neutral during the talks.` exemplifies nonpartisanship; do not substitute the electrical or colour sense when collecting CEFR evidence.

## Independent-review evidence protocol
For each ticket, record **exact headword, POS, meaning/sense, source publisher, exact source page URL, source-stated CEFR level (or explicitly 'no level supplied'), access/observation date, quotation-length-safe evidence notes, reviewer identity and independent timestamp**. A dictionary page that does not explicitly grade the *same sense* must not be counted as level evidence. Verify natural Myanmar grammar and register with a fluent independent reviewer, and confirm the example uses the graded sense. The existing review-task file must remain the authoritative review workflow; this register does not change any `reviewed_*`, `release_approved`, or editorial-hold flags.

Research entry points for reviewers (**not newly verified sources in this run**):
- Cambridge Dictionary: https://dictionary.cambridge.org/
- English Vocabulary Profile: https://www.englishprofile.org/wordlists
- British Council LearnEnglish: https://learnenglish.britishcouncil.org/

## Release-blocker inventory
No evidence here establishes independent review, final approved lexical-sense manifest, George/Emma four-recordings-per-entry generation and actual listening, browser/mobile regression, physical iPhone Safari QA, GitHub Pages hosting clearance, or production deployment. Existing production 54 lessons, separate IELTS 1,000-word bank, audio and privacy remain protected. **Do not merge, publish or promote.**


---

## 2026-11-30 addendum — A1 `stand` verb publisher-level conflict

**Ticket:** `CEFR1000-A1-0197` — `stand`, verb, selected meaning “to be upright on your feet.” The frozen A1 example is “I stand near the door.” Myanmar gloss: `မတ်တတ်ရပ်သည်`.

- Cambridge Learner's Dictionary, `stand` verb (ON FEET), labels the upright body-position sense **A2**: https://dictionary.cambridge.org/dictionary/learner-english/stand
- Oxford University Press, official Oxford 3000 PDF, lists `stand v. A1` and `stand n. B2` (directly opened/searched 2026-11-30, PDF line 2564): https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/The_Oxford_3000.pdf
- Cambridge's selected-sense label is more explicit for the body-position meaning; Oxford supplies word/POS-level evidence without a finer sense split. This is a genuine publisher disagreement, not a basis for automatic retiering.
- Disposition: **retain provisional A1 only as a held candidate; require independent exact-sense adjudication before any decision**. Do not mark source-reviewed or approved. The headword/POS is not a named entity. A per-lemma WordNet 3.1 audit has not been performed; WordNet must not be used as a CEFR label.
- Observation date: 2026-11-30. Research packet: `draft/CEFR-1000-EVIDENCE-2026-11-30-A1-BANANA-TO-SPEAK-EXACT-SENSE-AND-MYANMAR-TRIAGE.md`. Source shortlist blob `475e68ae17ab97bd937e73e5ce4794e0dcd76551`; review-task blob `77abf35146825f05e3e58cfdd7a73b3c7302c967`.

This is author-side triage only. The review-task file remains authoritative; no reviewer identity, receipt, `reviewed_*` flag, approval or editorial-hold field was changed.


---

## 2026-11-30 addendum — A2 `world`, `life`, `through`, `while`, `part`, `better`, `team`, `someone`

**Tickets:** `CEFR1000-A2-0201`–`CEFR1000-A2-0208`. All eight frozen A2 records remain on editorial hold.

- **world (0201), noun:** frozen Earth-and-people definition is Cambridge A1; Oxford 3000 word/POS A1 (PDF line 903). The A2 “your life and experiences” sense is distinct and does not match the frozen definition.
- **life (0202), noun:** Cambridge English Dictionary A1 wording includes the experience/state of being alive; Oxford 3000 noun A1 (line 444). This is a stronger A1 challenge to the frozen definition than the earlier 2026-11-03 note could establish; independent sense adjudication is still required.
- **through (0203), preposition:** Cambridge labels the selected side-to-side traversal sense A2, while Oxford 3000 lists the word/POS A1 (line 805). Record as a publisher-level discrepancy; do not transfer B1 labels from duration/cause senses.
- **while (0204), conjunction:** Cambridge time conjunction A2 and Oxford 3000 conjunction A2 (line 1780) align. Keep separate from B1 comparison, B2 although, and B1 noun `a while`.
- **part (0205), noun:** Cambridge selected whole-component sense A1; Oxford 3000 noun A1 (line 583). Strong A1 challenge to provisional A2.
- **better (0206), adjective:** Cambridge comparative adjective A1; Oxford 3000 adjective A1 (line 80). The A2 `had better` construction is not the selected adjective. Strong A1 challenge.
- **team (0207), noun:** Cambridge sports-group sense A2 but work-group sense B1; Oxford 3000 noun A1 (line 775). Frozen definition blends the senses and frozen example “Our team meets every Monday morning” reads as a work group (B1). A proposed sports-aligned A2 example is “Our team plays football every Saturday”; proposal only.
- **someone (0208), pronoun:** Cambridge indefinite pronoun A2 versus Oxford 3000 pronoun A1 (line 723). Retain as a source discrepancy.

Oxford 3000 PDF was opened directly on 2026-11-30; its word/POS list is not a sense-by-sense CEFR judgement. Cambridge publisher-indexed extracts were observed on 2026-11-30, while direct page opens returned HTTP 403. Exact URLs, source limits, Myanmar triage and source/task/starter provenance are recorded in `draft/CEFR-1000-EVIDENCE-2026-11-30-A2-WORLD-LIFE-THROUGH-WHILE-PART-BETTER-TEAM-SOMEONE-EXACT-SENSE-TRIAGE.md`.

No automatic retiering. No shortlist, task, reviewer, review flag, approval, audio, release manifest or production field changed. No independent reviewer participated. These are author-side research leads only. No per-lemma WordNet audit or comprehensive named-entity audit was performed; the selected entries are ordinary common-word senses and WordNet is not CEFR evidence.


---

## 2026-11-30 addendum — B1 final-ten source conflicts and exact-sense triage

**Tasks:** `CEFR1000-B1-0591`–`CEFR1000-B1-0600` (silver, spread, adult, artist, edition, apparently, prison, handle, produce, leadership). Frozen shortlist/task blobs: `475e68ae17ab97bd937e73e5ce4794e0dcd76551` / `77abf35146825f05e3e58cfdd7a73b3c7302c967`; original starter blob `b04dd85db5cfae131c25aa4c73109778991b6fdc`, indices 839–843 and 884, 887–890.

Cambridge publisher page extracts observed 2026-11-30 provide exact-sense challenge leads: **silver** metal noun A2; **spread** wider-area verb B2; **adult** noun A1; **artist** visual-art noun A2; **apparently** adverb B2; **prison** noun B1; **handle** deal-with verb B1; **produce** make/grow verb B1; **leadership** noun C1. The earlier edition cross-publisher B1/B2 discrepancy remains unresolved. High-priority provisional-level challenges are silver, spread, adult, artist, apparently and leadership. Do not auto-retier: word/POS, sense, frequency, curriculum fit and exact source granularity need human adjudication.

Myanmar/example triage is in `draft/CEFR-1000-EVIDENCE-2026-11-30-B1-SILVER-TO-LEADERSHIP-EXACT-SENSE-AND-MYANMAR-TRIAGE.md`. In particular, apparently blends reported information and inference; edition remains a prior publisher conflict; and the selected examples are generally grammatical, but the reviewer must confirm sense alignment. This is author-side research only. All ten remain held and pending; no `reviewed_*`, `release_approved`, reviewer identity, signature or task status was changed.

## 2026-11-30 addendum — B2 final-ten source conflicts and unsubstantiated formula sense

**Tasks:** `CEFR1000-B2-0791`–`CEFR1000-B2-0800` (household, occur, alongside, anxiety, charity, discovery, formal, formula, innocent, mystery). Frozen shortlist/task blobs: `475e68ae17ab97bd937e73e5ce4794e0dcd76551` / `77abf35146825f05e3e58cfdd7a73b3c7302c967`; original starter blob `b04dd85db5cfae131c25aa4c73109778991b6fdc`, indices 905–914.

Cambridge publisher page extracts observed 2026-11-30: **household** B2; **occur** selected happen verb B2; **alongside** preposition/adverb C1; **anxiety** worry noun B2; **charity** organisation noun B1; **discovery** finding noun B2; **formal** official/procedural adjective C1 (separate serious/occasion sense B2); **innocent** not-guilty adjective B2; **mystery** unexplained-thing noun B1. **Formula** is a critical source-granularity blocker: Cambridge's C1 marker applies to a standard/accepted method sense, not clearly to the selected mathematical-rule sense; Oxford's “Maths and measurement / Scientific research c1” are topic tags, not headword CEFR. Do not use them as proof of C1 or treat B2 as substantiated without independent exact-sense evidence.

The strongest provisional-level challenges are alongside, charity, formal and mystery; formula remains unsubstantiated for the mathematical sense. Myanmar and original-example triage is in `draft/CEFR-1000-EVIDENCE-2026-11-30-B2-HOUSEHOLD-TO-MYSTERY-EXACT-SENSE-AND-MYANMAR-TRIAGE.md`. In particular, discovery's definition describes the act while its example leans toward the result; reviewers should align the sense. No automatic retiering or copy change was made. All ten remain held and pending; no independent receipt or approval was created.
