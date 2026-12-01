# CEFR-1000 C1 exact-sense, CEFR and bilingual triage — dignity and harassment

**Observed:** 2026-12-01 (Asia/Singapore)  
**Scope:** User-approved CEFR-1000 only; two existing C1 noun tasks.  
**Branch:** `cefr-5000-bilingual-qa-staging`  
**Frozen shortlist blob:** `475e68ae17ab97bd937e73e5ce4794e0dcd76551`  
**Frozen review-task blob:** `d9b5dc04b3632ee263a6332b53f9c0d7b5990726`  
**Status:** Author-side publisher search-result research only; not independent signoff, not approval and not release evidence.

The two review-task rows now retain the dated Cambridge and Oxford source URLs in `source_evidence_urls`, with `source_observed_on=2026-12-01`. All English, Myanmar, example, exact-sense/CEFR and pronunciation review dimensions remain `PENDING`; reviewer identity/signature remain unset and approval remains false.

## CEFR1000-C1-0889 — dignity (noun)

- Frozen definition: “The quality of deserving respect and being treated with honour.”
- Frozen Myanmar: `ဂုဏ်သိက္ခာ`
- Frozen example: “Every patient deserves to be treated with dignity.”
- **Sense:** Oxford confirms an uncountable noun sense meaning being given honour and respect; Cambridge's second definition describes the importance and value a person has that makes others respect them or themselves. The example naturally selects this respect/honour sense.
- **CEFR:** Cambridge Dictionary displays **C2** on the noun entry. This is an entry-level label, not a separate label printed beside the selected sense. It challenges provisional C1 but does not settle exact-sense CEFR.
- Cambridge Dictionary: https://dictionary.cambridge.org/dictionary/english/dignity — search `turn938468search8`; direct open `turn210856view0` returned HTTP 403.
- Cambridge Learner's Dictionary: https://dictionary.cambridge.org/dictionary/learner-english/dignity — search `turn938468search3`; direct open `turn210856view2` returned HTTP 403; no CEFR label visible.
- Oxford Advanced Learner's Dictionary: https://www.oxfordlearnersdictionaries.com/definition/english/dignity — search `turn938468search1`; direct open `turn210856view1` returned HTTP 403; three uncountable noun senses, no CEFR label visible.
- **Myanmar prompt (unapproved):** `ဂုဏ်သိက္ခာ` is concise; for “treated with dignity”, `လူ့ဂုဏ်သိက္ခာကို လေးစားစွာ ဆက်ဆံခြင်း` may express the intended meaning more clearly. Fluent Myanmar review is required.
- **Example prompt:** The example is grammatical and natural; `with dignity` is idiomatic and the noun is uncountable. Review whether the definition should distinguish personal worth from dignified behaviour.

## CEFR1000-C1-0896 — harassment (noun)

- Frozen definition: “Repeated unwanted behaviour that causes distress or fear.”
- Frozen Myanmar: `နှောင့်ယှက်စော်ကားမှု`
- Frozen example: “The company has a policy against workplace harassment.”
- **Sense:** Cambridge defines the uncountable noun broadly as behaviour that annoys or upsets someone. Oxford describes annoying or worrying someone through pressure or unpleasant actions and includes workplace harassment examples. Cambridge Business adds legal/workplace context involving mental or emotional suffering and repeated unwanted contacts.
- **CEFR:** Cambridge Dictionary displays **C1** on the noun entry; Oxford shows **Oxford 3000 — B2** for the headword. This is a publisher-level disagreement; both captured tags are entry/headword level, not sense-local. Do not call it a resolved sense-specific C1/B2 verdict.
- Cambridge Dictionary: https://dictionary.cambridge.org/us/dictionary/english/harassment — search `turn340726search12`; direct open `turn499940view0` returned HTTP 403.
- Cambridge Learner's Dictionary: https://dictionary.cambridge.org/dictionary/learner-english/harassment — search `turn340726search19`; direct open `turn499940view2` returned HTTP 403; no CEFR label visible.
- Oxford Advanced Learner's Dictionary: https://www.oxfordlearnersdictionaries.com/us/definition/english/harassment — search `turn340726search1`; direct open `turn499940view1` returned HTTP 403; Oxford 3000 B2 tag visible in the captured result.
- **Myanmar prompt (unapproved):** `နှောင့်ယှက်စော်ကားမှု` is understandable, but `စော်ကားမှု` may add an insult/offence nuance. For workplace context, `လုပ်ငန်းခွင်အတွင်း မလိုလားအပ်သော နှောင့်ယှက်မှု` may be more neutral. Fluent review is required.
- **Example prompt:** The original is grammatical and idiomatic; `workplace harassment` is natural and the noun is uncountable. The frozen definition may be too narrow because repetition and fear are not necessary in every use.

## Provenance and unresolved risks

- All six source records were observed on **2026-12-01** as publisher search-result extracts. Direct opens returned HTTP 403; none is represented as directly inspected.
- No CEFR level was inferred from WordNet, rarity, formality or topic alone. No WordNet version/synset was supplied; historical WordNet ancestry audit is **NOT PERFORMED**.
- The two rows are ordinary lowercase common nouns in the selected senses; project-wide named-entity/homonym audit remains open.
- Both entries remain on editorial hold; independent review fields, reviewer identity/signature and approval remain pending/false.
- This packet does not alter shortlist or review-task JSON and does not create independent English, Myanmar, example or CEFR signoff.

**Release effect:** no shortlist change, no review-task change, no approval, no merge, no publication and no deployment. **STAGING ONLY — DO NOT PUBLISH.**
