# C1 CEFR level-conflict triage: signature, diverse, neutral — 2026-12-01

**Scope:** Three existing C1 provisional rows only. This is dated author-side publisher research, not independent review, not independent signoff, not approval, and not a change to the frozen 1,000-word shortlist.

- Branch: `cefr-5000-bilingual-qa-staging`
- Observation date: 2026-12-01
- Frozen shortlist blob: `475e68ae17ab97bd937e73e5ce4794e0dcd76551`
- Updated review-task blob: `d9b5dc04b3632ee263a6332b53f9c0d7b5990726`
- Packet: `draft/CEFR-1000-EVIDENCE-2026-12-01-C1-SIGNATURE-DIVERSE-NEUTRAL-LEVEL-CONFLICTS.json`
- Publisher source records: 10; explicit exact-target CEFR labels: 5; Oxford wordlist headword/POS labels: 3; direct publisher-page inspections: 0; direct page attempts returning HTTP 403: 8; independent approvals: 0. The dated source pointers retained in the `signature` and `diverse` review-task rows are separately classified in the JSON as navigation/context-only (Cambridge learner-entry, Oxford list-PDF and methodology pointers), not as additional exact-sense CEFR signoff.

## 1. signature — noun, C1 provisional; B1 evidence strongly challenges placement

Frozen row `CEFR1000-C1-0804`:
- Definition: “A person's name written in their own handwriting.”
- Myanmar: “လက်မှတ်ရေးထိုးချက်”
- Example: “Please add your signature at the bottom of the form.”

**Source observations**
- Cambridge Advanced Learner's Dictionary labels the target handwritten-name noun B1. The Cambridge Learner's Dictionary independently labels the same noun B1. Sources: [Cambridge Advanced entry](https://dictionary.cambridge.org/us/dictionary/english/signature), [Cambridge Learner's entry](https://dictionary.cambridge.org/dictionary/learner-english/signature).
- Oxford's wordlist extract lists `signature noun` at B1. Oxford's dictionary entry distinguishes the written-name noun from the formal act of signing and the separate characteristic-quality noun, but the captured entry extract shows no CEFR label. Sources: [Oxford wordlist](https://www.oxfordlearnersdictionaries.com/us/wordlists/oxford3000-5000?cc=us&selLanguage=en), [Oxford signature entry](https://www.oxfordlearnersdictionaries.com/definition/english/signature).
- This is strong cross-publisher B1 evidence against the provisional C1 placement for the target noun. It is not an independent final level decision; keep the editorial hold until a reviewer adjudicates the intended scope and source methodology.

**Editorial triage, not signoff**
- The example is grammatical and idiomatic; “add your signature” is a natural noun collocation.
- “လက်မှတ်ရေးထိုးချက်” is understandable but may sound more abstract than the ordinary noun. A reviewer could compare “လက်မှတ်” with “မိမိအမည်ကို ကိုယ်တိုင်ရေးထားသော လက်မှတ်”.
- Keep the target noun separate from the adjective in “signature dish/style”.

## 2. diverse — adjective, C1 provisional; B2 evidence from two publishers

Frozen row `CEFR1000-C1-0809`:
- Definition: “Including people or things of many different types.”
- Myanmar: “အမျိုးမျိုးကွဲပြားသော”
- Example: “The conference brought together a diverse group of researchers.”

**Source observations**
- Cambridge Advanced Learner's Dictionary labels the exact adjective B2 and defines it as including many different types of people or things. Source: [Cambridge diverse entry](https://dictionary.cambridge.org/dictionary/english/diverse).
- Oxford's 3000/5000 wordlist extract lists `diverse adjective` at B2. The Oxford Advanced American Dictionary entry supports the sense “very different from each other and of various kinds” but the captured entry extract shows no CEFR label. Sources: [Oxford wordlist](https://www.oxfordlearnersdictionaries.com/wordlists/oxford3000-5000?dataset=english&level=c1&list=ox5000), [Oxford diverse entry](https://www.oxfordlearnersdictionaries.com/us/definition/american_english/diverse).
- Cambridge exact-entry B2 and Oxford wordlist B2 both challenge C1. Oxford's list label is headword/POS-level evidence, not a separate sense tag. Do not automatically retier.

**Editorial triage, not signoff**
- Definition and example are grammatical and sense-matched; “a diverse group of researchers” is idiomatic.
- The Myanmar gloss is concise and broad. In a people-focused explanation, “နောက်ခံအမျိုးမျိုးမှ ပါဝင်သော” may help, but do not narrow the general definition to people only.

## 3. neutral — adjective, C1 provisional; publisher granularity conflict

Frozen row `CEFR1000-C1-0815`:
- Definition: “Not supporting either side in a disagreement.”
- Myanmar: “ဘက်မလိုက်သော”
- Example: “The mediator remained neutral during the talks.”

**Source observations**
- Cambridge Advanced Learner's Dictionary labels the no-opinion adjective sense C1. Source: [Cambridge neutral entry](https://dictionary.cambridge.org/dictionary/english/neutral).
- Oxford's Advanced Learner's entry defines its first adjective sense as not supporting either side in a disagreement or competition. The captured extract does not show a CEFR tag on this first sense; it separately shows B2 for the war-related sense and C1 for the colour sense. Source: [Oxford neutral adjective entry](https://www.oxfordlearnersdictionaries.com/definition/english/neutral_1).
- Oxford's 3000/5000 wordlist extract lists `neutral adjective` at B2. This is headword/POS wordlist evidence, not a separate level for every sense. Source: [Oxford wordlist](https://www.oxfordlearnersdictionaries.com/wordlists/oxford3000-5000).
- The evidence is not a clean same-sense B2-vs-C1 comparison: Cambridge explicitly tags the no-opinion sense C1; Oxford's overall wordlist gives adjective B2, while its topic tags distinguish other senses. Keep on hold for independent adjudication.

**Editorial triage, not signoff**
- The definition, Myanmar gloss and example are concise and sense-matched. “Remain neutral during the talks” is idiomatic.
- Keep the no-opinion sense distinct from colour, chemistry, electrical, vehicle and military uses.

## Retrieval limitations and provenance

All source records preserve publisher URLs, observation date, search-result references, exact headword/POS, label scope, and direct-open status. Cambridge direct attempts for the three target entries and Oxford direct attempts for signature, neutral and the wordlist pages returned HTTP 403. The Oxford diverse dictionary result was a search-indexed extract and was not opened directly. No direct publisher-page inspection is claimed; the captures are search-indexed extracts.

Cambridge's help page says A1–C2 symbols show the English Profile level of a word, phrase or meaning. Oxford explains that its 3000/5000 lists are CEFR-aligned word lists selected for frequency and learner relevance. These methodologies reinforce the need to record whether a label is sense-specific or wordlist-level; neither publisher list is treated as a universal level oracle.

No WordNet version/synset provenance was supplied for these rows in this batch. No CEFR level was inferred from WordNet. The three headwords are common lexical items, not named entities. POS and sense distinctions remain explicit.

All source URLs and observation dates are retained in this author-side evidence packet. The separate review-task file remains byte-for-byte frozen and unchanged. Reviewer identity/signature fields remain null, all review dimensions remain pending, all approvals remain false, and all shortlist editorial holds remain true.

**Release effect:** no approval, no retiering, no shortlist change, no production change, and no deployment. All three entries remain on editorial hold.
