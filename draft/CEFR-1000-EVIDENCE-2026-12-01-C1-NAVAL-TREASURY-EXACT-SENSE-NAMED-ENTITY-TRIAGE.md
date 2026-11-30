# CEFR-1000 C1 exact-sense and lexical-unit triage — naval and treasury

**Observed:** 2026-12-01 (Asia/Singapore)  
**Scope:** User-approved CEFR-1000 project only; two held C1 noun/adjective entries.  
**Branch:** `cefr-5000-bilingual-qa-staging`  
**Frozen shortlist blob:** `475e68ae17ab97bd937e73e5ce4794e0dcd76551`  
**Frozen review-task blob:** `b1272a7a74b885547d7feb7b10574ed3cce7bf0a`  
**Method:** Publisher dictionary and topic-tag search-result extracts. Direct page-open attempts for all four publisher URLs returned HTTP 403. These are dated author-side search-result observations, not direct-page verification, independent review, or approval. This is not independent signoff. URLs, exact POS/sense, source form, observation date and access method are preserved in the companion JSON packet.

## Findings

### CEFR1000-C1-0814 — naval (adjective)

- **Held sense:** connected with a country's navy.
- **Cambridge:** the exact adjective entry labels the navy-related sense **C2**: https://dictionary.cambridge.org/dictionary/english/naval
- **Oxford:** the exact adjective entry displays the **War and conflict C1** topic tag: https://www.oxfordlearnersdictionaries.co.uk/us/definition/english/naval
- **Disposition:** **C1/C2 publisher conflict** for the same adjective sense. The provisional C1 label is not resolved by selecting one publisher or averaging levels. A human reviewer must adjudicate the discrepancy.
- **English/example:** the first-pass definition matches the observed sense. “The port hosts an annual naval exercise.” is grammatical; “naval exercise” is a natural adjective–noun combination.
- **Myanmar direction (unapproved):** “ရေတပ်ဆိုင်ရာ” is concise and aligned; fluent review should check register and whether the military nuance is adequately conveyed.
- **WordNet/entity:** no WordNet version or synset is used to assign CEFR. The word is used as an ordinary adjective here; the project-wide historical WordNet and named-entity audits remain open.

### CEFR1000-C1-0822 — treasury (noun)

- **Held sense:** the department managing a government's money and finances.
- **Cambridge:** the search result's relevant form is **“the Treasury”**, a government department responsible for public financial matters; no CEFR label was visible: https://dictionary.cambridge.org/dictionary/english/treasury
- **Oxford:** the first noun sense is **“the Treasury”**, the government department controlling public money, with the **Money C2** topic tag. A separate noun sense refers to a place where valuable things are stored: https://www.oxfordlearnersdictionaries.com/definition/english/treasury
- **Disposition:** **C1 challenged by C2 evidence, with a lexical-unit/capitalization caveat.** The source sense is the definite, capitalized government department. The shortlist headword is lowercase “treasury” and the example uses “The treasury…”. Before calling this a direct CEFR conflict, an independent reviewer must decide whether the intended entry is the named institution “the Treasury” or a generic lowercase common noun. Do not transfer the treasure-storehouse sense to the government-department gloss.
- **English/example:** the definition captures the government-department meaning. The example is syntactically possible, but capitalization may be wrong for the proper-name reading. A reviewer should choose either a capitalized, country-specific “The Treasury…” example or a genuinely generic lowercase sense and definition.
- **Myanmar direction (unapproved):** “အစိုးရဘဏ္ဍာရေးဌာန” fits the government-department sense; a fluent reviewer should confirm whether the teaching context needs a country-specific proper name or a generic finance-department term.
- **WordNet/entity:** this row requires an explicit named-entity and lexical-unit decision. No WordNet version or synset is recorded and no WordNet-derived CEFR is allowed.

## Required human decisions

1. Adjudicate the Cambridge C2 versus Oxford C1 conflict for **naval** without changing the shortlist level automatically.
2. Decide whether **treasury** should be a common noun or the named institution **the Treasury**, including capitalization, definite article, exact sense and example.
3. Review both English definitions, Myanmar meanings and original examples independently; these source observations are not reviewer signoffs.
4. Keep both entries on editorial hold until genuine independent decisions and content-bound receipts exist.

## State after this research

- Two additional exact-sense/lexical-unit research packets recorded; **0 independent approvals**.
- No shortlist or review-task content was changed; all reviewer fields and approval flags remain pending/false.
- No WordNet-derived CEFR, audio generation/listening, browser/mobile regression, physical iPhone Safari review, hosting measurement or deployment is claimed.
- Release remains **STAGING ONLY — DO NOT PUBLISH**.
