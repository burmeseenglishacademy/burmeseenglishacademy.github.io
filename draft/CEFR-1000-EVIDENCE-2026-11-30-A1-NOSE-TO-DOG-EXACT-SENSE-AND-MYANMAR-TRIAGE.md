# CEFR-1000 A1 nose-to-dog exact-sense and Myanmar triage

**Observation date:** 2026-11-30  
**Scope:** author-side source research only; not independent review, approval, or a reviewer receipt  
**Branch:** `cefr-5000-bilingual-qa-staging`  
**Frozen source provenance:**
- Provisional shortlist blob: `475e68ae17ab97bd937e73e5ce4794e0dcd76551`
- Independent-review task blob: `77abf35146825f05e3e58cfdd7a73b3c7302c967`
- Exact held task IDs: `CEFR1000-A1-0174`–`CEFR1000-A1-0180`

## Findings by selected sense

| Task / headword | Selected sense and publisher evidence | Sense boundaries / risks | Myanmar and first-pass example triage |
|---|---|---|---|
| A1-0174 **nose** | Noun: the body part above the mouth used for breathing and smelling. Cambridge Dictionary search-indexed entry labels this body-part sense A1. Oxford 3000 by CEFR level lists `nose n.` in A1 (PDF line 539). | Cambridge also records a specialised wine-aroma sense and a vehicle-front sense. Do not transfer the body-part A1 label to those senses. | `နှာခေါင်း` is precise. “My nose is cold.” is grammatical and natural. The draft definition is serviceable; a clearer learner version is “The part of the face above the mouth that you use to breathe and smell.” |
| A1-0175 **mouth** | Noun: the body opening used for eating, drinking and speaking. Cambridge labels the body-part sense A1. Oxford lists `mouth n.` in A1 (line 504). | Cambridge separately labels the opening of a container, cave or river mouth C1. This is a material cross-level polysemy trap: the A1 label applies to the body-part sense, not the C1 opening sense. | `ပါးစပ်` is the ordinary Myanmar equivalent. “Open your mouth, please.” is a natural imperative and grammatically sound. |
| A1-0176 **face** | Noun: the front of the head containing the eyes, nose and mouth. Cambridge labels this head sense A1; it also labels the facial-expression noun sense A1. Oxford lists `face n.` in A1 (line 269). | Cambridge separately marks “make a face” B1; the verb “face” has other meanings. Do not extend the A1 noun label to the B1 expression or verb. | `မျက်နှာ` is accurate. “Wash your face.” is a natural imperative. |
| A1-0177 **hair** | Noun: the mass of hair growing on a person's head. Cambridge's main entry gives A1 for hair; the Learner's Dictionary explicitly labels the head-hair mass A1. Oxford lists `hair n.` in A1 (line 350). | Cambridge labels an individual strand (“a hair”) B2 in the Learner's Dictionary. The current draft definition “thin strands” is potentially too broad because it can be read as the countable single-strand sense. | `ဆံပင်` is correct for head hair. “Her hair is long.” is natural; `hair` is uncountable in this mass sense and takes singular agreement. Prefer a definition such as “The mass of hair that grows on a person's head.” |
| A1-0178 **foot** | Noun: the body part at the bottom of the leg on which a person or animal stands. Cambridge labels this body-part sense A1. Oxford lists `foot n.` in A1 (line 308). | Cambridge labels the unit of measurement B1, the bottom/end sense C1, and “on foot” A2. Keep the selected body-part sense explicit. | The draft `ခြေဖဝါး၊ ခြေထောက်` is understandable but `ခြေထောက်` can refer more broadly to the leg. Prefer `ခြေဖဝါး (ခြေထောက်အောက်ဆုံးပိုင်း)` for the selected sense. “My left foot hurts.” is correct and natural. |
| A1-0179 **cat** | Noun: the familiar furry four-legged animal commonly kept as a pet. Cambridge labels the ordinary animal sense A1. Oxford lists `cat n.` in A1 (line 132). | Cambridge also includes the wider cat-family/felid sense; the abbreviation `CAT` is a separate initialism and not this headword sense. | `ကြောင်` is precise. “My cat is sleeping.” is grammatical and natural. |
| A1-0180 **dog** | Noun: the familiar four-legged animal commonly kept as a pet. Cambridge labels the animal sense A1. Oxford lists `dog n.` in A1 (line 217). | Cambridge also records slang/person senses, a verb meaning to follow persistently, and idioms. The A1 animal-noun label must not be transferred to those senses. | `ခွေး` is precise. “The dog is friendly.” is grammatical and natural. |

## Source register

All observations below were made on **2026-11-30**. Cambridge search results exposed publisher-owned dictionary content and explicit sense-level CEFR labels. Direct page opens were attempted but returned **HTTP 403** in this run; therefore Cambridge observations are retained as search-indexed publisher evidence leads, not claims of a successful direct-page inspection or independent human verification.

- Nose: https://dictionary.cambridge.org/dictionary/english/nose
- Mouth: https://dictionary.cambridge.org/dictionary/english/mouth
- Face: https://dictionary.cambridge.org/dictionary/english/face
- Hair: https://dictionary.cambridge.org/dictionary/english/hair
- Foot: https://dictionary.cambridge.org/dictionary/english/foot
- Cat: https://dictionary.cambridge.org/dictionary/english/cat
- Dog: https://dictionary.cambridge.org/dictionary/english/dog
- Oxford 3000 by CEFR level (official OUP PDF): https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/The_Oxford_3000_by_CEFR_level.pdf
- Oxford word-list methodology and scope: https://www.oxfordlearnersdictionaries.com/us/about/wordlists/oxford3000-5000.html

The Oxford PDF was opened directly and its A1 lines checked. Oxford's list is word/POS-level evidence, not a complete exact-sense judgment. Its inclusion corroborates A1 list placement but does not replace human review of the selected sense, bilingual definition, example, or teaching rationale.

## Risk and release handling

- The seven entries are ordinary common nouns in the selected senses; this packet found no proper-name or named-entity reason to retier them.
- Historical WordNet synset coverage was **not** independently audited in this packet. Polysemy is recorded above; WordNet membership or synset frequency must not be treated as CEFR evidence.
- The Cambridge and Oxford evidence is consistent for the selected everyday A1 senses, but all seven remain provisional. The Oxford evidence is a list placement, and Cambridge direct-page access was blocked.
- No automatic CEFR retiering is proposed. No shortlist content, review task, reviewer identity, receipt, approval flag, pronunciation flag, audio asset, approved manifest, or production asset was changed.
- All seven tasks remain `PENDING_INDEPENDENT_REVIEW`; all seven entries remain on editorial hold. A separate human reviewer must independently verify English, fluent Myanmar, original example grammar and source-backed exact-sense CEFR placement before any signoff.
