# CEFR-1000 C1 exact-sense and Oxford B2 conflict — misconstrue

**Observed:** 2026-12-01 (Asia/Singapore)  
**Scope:** User-approved CEFR-1000 only; task `CEFR1000-C1-0990`.  
**Branch:** `cefr-5000-bilingual-qa-staging`  
**Frozen shortlist blob:** `475e68ae17ab97bd937e73e5ce4794e0dcd76551`  
**Frozen review-task blob:** `d9b5dc04b3632ee263a6332b53f9c0d7b5990726`  
**Source batch:** `draft/A2-C1-SOURCE-RECOVERY-EDITORIAL-BATCH58.json`, blob `da7df62123acfac89a0acedad4652ec499c7ed3d`, source index 44.  
**Status:** Author-side publisher research only. This is **not an independent review**, not a reviewer receipt, not approval, and not release evidence.

## Frozen provisional entry

- **Headword / POS / level:** `misconstrue` — verb — C1 provisional.
- **Task:** `CEFR1000-C1-0990`.
- **English:** “To understand someone's words or actions in the wrong way.”
- **Myanmar:** `တစ်စုံတစ်ဦး၏ စကား သို့မဟုတ် လုပ်ရပ်ကို အဓိပ္ပာယ်လွဲမှားစွာ နားလည်သည်`
- **Original example:** “Please do not misconstrue my question as criticism of your work.”

## Publisher evidence observed 2026-12-01

| Publisher entry | Exact headword/POS and sense | CEFR evidence | Access and provenance |
|---|---|---|---|
| [Oxford Advanced Learner's Dictionary](https://www.oxfordlearnersdictionaries.com/definition/english/misconstrue) | Verb: understand somebody's words or actions wrongly | Oxford 5000 **B2** tag appears on the same headword entry (page-level list evidence; not an independent sense signoff) | Direct page inspected, lines 88–140; HTTP 200; result `turn718114view5` |
| [Cambridge Dictionary](https://dictionary.cambridge.org/dictionary/english/misconstrue) | Formal transitive verb: form a false understanding of the meaning or intention of something someone does or says | No explicit CEFR label observed | Search extract `turn566519search3`; direct open `turn9090view0` returned HTTP 403 |
| [Cambridge Dictionary — US entry](https://dictionary.cambridge.org/us/dictionary/english/misconstrue) | Transitive verb: form a false understanding of meaning or intention | The extract shows “Intermediate English”; this is **not a CEFR label** and is not mapped to B1/B2 | Search extract `turn566519search12`; direct open `turn159924view0` returned HTTP 403 |

Oxford's opened page shows the headword, verb label, sense and Oxford 5000 B2 word-list tag together. The tag is useful publisher evidence against the provisional C1 placement, but it is not a separately adjudicated CEFR label for every possible sense. Cambridge independently corroborates the same verb meaning in its search extracts, but both direct Cambridge opens were blocked. No Cambridge CEFR badge is claimed.

## Editorial triage — not approval

- **English definition:** The frozen wording is sense-aligned with both publishers. It correctly covers misinterpreting a person's words or actions.
- **Myanmar:** The frozen wording is understandable. A possible concise reviewer prompt is `တစ်စုံတစ်ဦး၏ စကား သို့မဟုတ် လုပ်ရပ်ကို မှားယွင်းစွာ အဓိပ္ပာယ်ကောက်ယူသည်`. This is only a candidate for a fluent Myanmar reviewer; it is not approved.
- **Example grammar:** “Please do not misconstrue my question as criticism of your work.” is grammatical and natural. The negative imperative correctly uses the base verb after “do not”; the verb pattern is `misconstrue X as Y`. The example is original shortlist content, not copied from a dictionary.
- **CEFR conflict:** Oxford's B2 word-list tag strongly challenges C1. The Cambridge “Intermediate English” label must not be mapped to CEFR. Keep the item on editorial hold for independent adjudication; do not automatically retier.
- **WordNet:** No version or synset is recorded, no CEFR is derived from WordNet, and the historical WordNet audit remains **NOT PERFORMED**.
- **Named entities:** `misconstrue` is treated here as a common verb; the project-wide named-entity/homonym audit remains **NOT PERFORMED**.

## Review-task boundary

The separate review-task row was **not modified** in this research packet. Its `source_evidence_urls` remains empty and `source_observed_on` remains null; its English, Myanmar, example, exact-sense/CEFR, pronunciation, named-entity, WordNet, cross-level and unsubstantiated-CEFR dimensions remain pending. The packet stores the source URLs, observation date, exact-sense notes and source provenance without changing the task blob or invalidating other frozen task-blob pins. A future coordinated task refresh must rebind dependent auditors and packets.

**Release effect:** no shortlist change, no task-status change, no reviewer identity, no approval, no merge, no publication and no deployment. **STAGING ONLY.**
