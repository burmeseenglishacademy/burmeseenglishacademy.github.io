# CEFR-1000 C1 exact-sense and CEFR source triage — obfuscate

**Observed:** 2026-12-01 (Asia/Singapore)  
**Scope:** User-approved CEFR-1000 only; existing task `CEFR1000-C1-0991`.  
**Branch:** `cefr-5000-bilingual-qa-staging`  
**Frozen shortlist blob:** `475e68ae17ab97bd937e73e5ce4794e0dcd76551`  
**Frozen review-task blob:** `d9b5dc04b3632ee263a6332b53f9c0d7b5990726`  
**Source batch:** `draft/A2-C1-SOURCE-RECOVERY-EDITORIAL-BATCH58.json`, blob `da7df62123acfac89a0acedad4652ec499c7ed3d`, source index 45.  
**Status:** Author-side publisher research only; this is **not an independent review**, not independent signoff, not approval, and not release evidence.

## Frozen provisional entry

- **Headword / POS / level:** `obfuscate` — verb — C1 provisional.
- **Task:** `CEFR1000-C1-0991`.
- **Definition:** “To make information deliberately difficult to understand.”
- **Myanmar:** `သတင်းအချက်အလက်ကို ရည်ရွယ်ချက်ရှိရှိ နားလည်ရခက်အောင် ရှုပ်ထွေးစေသည်`
- **Original example:** “Technical jargon can obfuscate the real reasons for a delay.”
- **Existing task source pointer:** https://dictionary.cambridge.org/dictionary/english/obfuscate, recorded in the review task with observation date **2026-11-30**. This is an author-side source pointer, not a review receipt.

## Exact-sense evidence observed 2026-12-01

| Publisher entry | Exact POS / sense observed | CEFR label | Access and provenance |
|---|---|---|---|
| [Cambridge Learner's Dictionary](https://dictionary.cambridge.org/dictionary/learner-english/obfuscate) | Formal verb; make something harder to understand or less clear | No explicit label observed | Search extract `turn669298search4`; direct open `turn611172view1` returned HTTP 403 |
| [Cambridge Dictionary](https://dictionary.cambridge.org/us/dictionary/english/obfuscate) | Formal verb; make something less clear and harder to understand, especially intentionally | No explicit label observed | Search extract `turn669298search1`; direct open `turn611172view0` returned HTTP 403 |
| [Oxford Advanced Learner's Dictionary](https://www.oxfordlearnersdictionaries.com/definition/english/obfuscate) | Formal verb; sense 1 makes something less clear and more difficult to understand, usually deliberately | No explicit label observed | Search extract `turn669298search0`; direct open `turn611172view2` returned HTTP 403 |
| [Oxford Advanced American Dictionary](https://www.oxfordlearnersdictionaries.com/definition/american_english/obfuscate) | Formal transitive/intransitive verb; make something less clear and more difficult to understand, usually deliberately | No explicit label on the opened entry | Direct page `turn611172view3`, lines 88–120; HTTP 200 |

The Cambridge entry also shows separate senses involving online tracking and difficult-to-understand computer code. The frozen definition and example select the general clarity/communication sense, not those separate senses. The Oxford American entry directly inspected above confirms the same formal verb sense. Cambridge and Oxford Advanced Learner's entry-page opens returned HTTP 403, so their observations remain search-result extracts rather than direct inspections.

## CEFR disposition — C1 remains unsubstantiated

- Four publisher dictionary entry extracts were consulted; **zero explicit CEFR labels** were observed for this verb.
- The Oxford 3000/5000 methodology page ([source](https://www.oxfordlearnersdictionaries.com/about/wordlists/oxford3000-5000), search extract `turn789553search9`, direct open `turn611172view4` HTTP 403) describes the list ranges, but it does not assign a level to `obfuscate`. It must not be used as a word-level label.
- The formal register and the abstract meaning do not, by themselves, prove C1. No automatic retiering is justified. Keep the entry on editorial hold for an independent source-backed CEFR decision.
- The historical WordNet/synset audit and project-wide named-entity/homonym audit remain **NOT PERFORMED**. No WordNet version or synset has been supplied and no CEFR level is derived from WordNet.

## English, Myanmar and example triage — not approval

- **English definition:** The frozen wording is understandable but narrows the object to “information”; publisher usage also applies the verb to arguments, figures and issues. A broader candidate for a reviewer to consider is “To make something less clear or harder to understand, especially deliberately.”
- **Myanmar:** The frozen wording is understandable but long. A possible concise candidate for a fluent Myanmar reviewer to assess is `သတင်းအချက်အလက်ကို တမင် နားလည်ရခက်အောင် လုပ်သည်`. This is only an editorial prompt; it is not approved.
- **Example grammar:** “Technical jargon can obfuscate the real reasons for a delay.” is grammatical and natural. The modal `can` correctly takes the base verb, and the object phrase selects the general clarity sense. The example is original shortlist content, not copied from a dictionary.

**Release effect:** no shortlist or review-task change, no review status change, no reviewer identity, no approval, no merge, no publication and no deployment. **STAGING ONLY.**
