# B1 cross-publisher exact-sense and level-conflict research

**Observed:** 2026-12-02  
**Scope:** CEFR-1000 only; author-side research leads, not independent review.  
**Branch:** `cefr-5000-bilingual-qa-staging`

## Findings

Ten B1 provisional entries were checked against Cambridge exact-sense search-result extracts and the Oxford 3000 by CEFR level static PDF. For seven records, a current Oxford online-wordlist search-index extract was also retained.

| Headword | Cambridge exact sense | Oxford static PDF | Current Oxford online extract | Main issue |
|---|---|---|---|---|
| direction (n.) | B1 positional sense | A2 noun | A2 | Cambridge exact sense vs Oxford headword/POS |
| independent (adj.) | B2 not-controlled/influenced sense; separate B1 autonomy sense | A2 adjective | A2 | Exact sense differs from Cambridge B1 autonomy sense |
| weekend (n.) | A1 | A1 noun | — | A1 common noun in B1 lane |
| wonder (v.) | B1 question/curiosity sense | B2 verb/noun | B1 | Oxford static/current version discrepancy |
| cash (n.) | A2 notes/coins; separate B1 money-in-any-form sense | A2 noun | A2 | A2 selected sense in B1 lane |
| clearly (adv.) | A2 ease/clarity; separate B1 obvious/certain sense | A2 adverb | — | A2 selected sense in B1 lane |
| effort (n.) | B1 | B1 noun | — | Clearer B1 alignment |
| imagine (v.) | B1 mental-picture sense; separate B2 probably-true sense | A1 verb | A1 | Cambridge exact sense vs Oxford headword/POS |
| impact (n.) | B2 powerful-effect sense; C2 physical-force noun and C1 verb are separate | B1 noun/verb | B1 | Cambridge exact sense vs Oxford headword/POS |
| cancer (n.) | B1 disease sense | B2 noun | B2 | Cambridge exact sense vs Oxford headword/POS |

Eight entries are challenged by lower-level or cross-publisher evidence; five show current Cambridge/Oxford level disagreements; one (wonder) has a source-version discrepancy; effort is the clearest B1 alignment. These are evidence conflicts, not automatic decisions to move words between levels.

## Sense and bilingual review prompts

- **direction:** The singular positional noun is B1 in the captured Cambridge extract; plural *directions* meaning instructions is A2. `ဦးတည်ချက်` fits the positional sense; `လမ်းညွှန်ချက်များ` belongs to the plural instruction sense.
- **independent:** Cambridge distinguishes B1 personal autonomy (not needing help) from B2 not being controlled/influenced. The frozen definition appears closer to the B2 sense; `အမှီအခိုကင်းသော` and `လွတ်လပ်သော` should not be used as interchangeable blanket glosses.
- **weekend:** The frozen noun is A1 in both captured publisher sources. `သီတင်းပတ်ကုန်` is concise; a reviewer should check whether the Myanmar explanation consistently covers the possible Friday-evening extension. `At the weekend` is correct British English.
- **wonder:** `သိချင်မိသည်` fits `I wonder why...`; the example is grammatical. The older static Oxford PDF lists B2, while the current online search extract lists B1. The online page could not be directly opened, so retain the discrepancy.
- **cash:** `ငွေသား` fits notes and coins (A2). Cambridge separately shows B1 for money in any form; the current definition explicitly selects the narrower A2 sense.
- **clearly:** `ရှင်းလင်းစွာ` fits `Please speak clearly` (A2). The B1 stance adverb means obviously/certainly and needs a different Myanmar rendering.
- **effort:** `ကြိုးစားအားထုတ်မှု` is natural. `Regular effort` is an uncountable general use; `make an effort` is a countable collocation.
- **imagine:** `စိတ်ကူးကြည့်သည်` fits the mental-picture sense; imagine + -ing in the example is grammatical. Do not merge it with the B2 probably-true sense.
- **impact:** `သက်ရောက်မှု` fits the effect noun; `have an impact on` is grammatical. Physical collision force and the verb are separate senses/POS.
- **cancer:** `ကင်ဆာရောဂါ` fits the disease sense. Capitalized *Cancer* can also name a zodiac sign/constellation; this is only a targeted collision note, not a full named-entity screen.

## Source access and provenance

- Cambridge official search-result extracts were observed on 2026-12-02. Direct opens for all ten exact Cambridge pages returned HTTP 403; no direct Cambridge page inspection is claimed.
- The Oxford 3000 by CEFR level static PDF was directly opened. PDF line/page locators are stored per record. It is a legacy static snapshot; the exact publication date is not visible in the extracted pages.
- Current Oxford online wordlist search-index extracts were retained for direction, independent, wonder, cash, imagine, impact and cancer. The dynamic page could not be directly opened; these remain search-index observations, not direct inspection.
- Oxford list labels are headword/POS-level evidence, not exact-sense CEFR certification. Oxford's own CEFR explanation states CEFR grades language skills and that its wordlists are aligned to guide vocabulary learning.
- No historical WordNet release/synset mapping was performed. The original WordNet lineage remains unresolved.
- No comprehensive named-entity screening was performed. The packet records only targeted collision prompts for *wonder* and *Cancer/cancer*.

## Review and approval boundary

The ten corresponding review tasks now carry dated source URLs. Their English, Myanmar, example, exact-sense/CEFR, pronunciation, named-entity, WordNet, cross-level and unsubstantiated-CEFR review fields remain PENDING. Reviewer assignments/identities/signatures remain absent; approvals remain false; editorial holds remain true. The canonical shortlist was not modified.

## Safeguards added

- `scripts/qa/audit_cefr1000_b1_cross_publisher_conflicts.py`
- `tests/test_cefr1000_b1_cross_publisher_conflicts.py` (26 adversarial tests)
- Parallel `b1-cross-publisher-level-sense-research-integrity` GitHub Actions job, included as a dependency of the fail-closed release-readiness job.

These checks validate frozen bilingual/example snapshots, source URL/date provenance, exact task linkage, publisher label scope, static/current Oxford discrepancy, and the no-review/no-approval boundary. They do not perform independent human review.


## Frozen source inputs and task-file boundary

- Provisional shortlist blob SHA: `475e68ae17ab97bd937e73e5ce4794e0dcd76551`
- Canonical independent-review task blob SHA: `2a4a098a23910ebdf56d1507fe69e5d822848477`
- Original editorial starter blob SHA: `b04dd85db5cfae131c25aa4c73109778991b6fdc`

The ten task IDs are linked from the packet records, and all dated source URLs are preserved in those records. The canonical review-task JSON is intentionally left byte-identical to its frozen blob because existing cross-level and source-provenance audits pin that file. No task review, reviewer, approval or editorial-hold field is changed.
