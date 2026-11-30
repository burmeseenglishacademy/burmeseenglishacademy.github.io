# A1 phone-to-shoe exact-sense, CEFR and Myanmar triage

**Observed:** 2026-11-30  
**Scope:** Author-side publisher-source research and editorial triage only. This is **not an independent review, CEFR adjudication, approval, or permission to publish**.

## Frozen task and provenance

| Task ID | Headword | POS | Frozen source index |
|---|---|---|---:|
| CEFR1000-A1-0156 | phone | noun | 157 |
| CEFR1000-A1-0157 | computer | noun | 158 |
| CEFR1000-A1-0158 | picture | noun | 159 |
| CEFR1000-A1-0159 | bag | noun | 160 |
| CEFR1000-A1-0160 | money | noun | 161 |
| CEFR1000-A1-0161 | key | noun | 162 |
| CEFR1000-A1-0162 | shirt | noun | 163 |
| CEFR1000-A1-0163 | shoe | noun | 164 |

- Frozen source: `draft/A1-EDITORIAL-STARTER.json`, blob SHA `ff1e93f60828ef2f94c9146522ce94075183b0ae`.
- Frozen shortlist: `draft/CEFR-1000-PROVISIONAL-SHORTLIST.json`, blob SHA `475e68ae17ab97bd937e73e5ce4794e0dcd76551`.
- Independent-review tasks: `draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json`, blob SHA `77abf35146825f05e3e58cfdd7a73b3c7302c967`.
- The eight task IDs were checked against the frozen task and shortlist records. They were not found in the existing 2026-11-29 A1 evidence-note set; this packet adds source coverage rather than duplicating those notes.
- All eight shortlist records still have blank source fields, `editorial_hold=true`, and false review/approval flags. The corresponding review tasks remain pending with empty source receipts and no reviewer identity.

## Publisher evidence and exact-sense alignment

Cambridge English Dictionary page extracts were retrieved from Cambridge-owned URLs on 2026-11-30. They are publisher-indexed research leads, not a claim that an independent human reviewer has reopened each page. The Oxford 3000 by CEFR level PDF was opened and searched directly on 2026-11-30. Its entries below occur in the A1 section; this is **word/POS list evidence**, not a separate Oxford CEFR label for each dictionary sense.

| Headword / selected sense | Cambridge publisher evidence | Oxford 3000 evidence | Disposition |
|---|---|---|---|
| **phone** — noun: telephone equipment/device | Cambridge Learner's Dictionary labels the EQUIPMENT noun sense A1 and defines equipment used to talk to someone elsewhere. The separate SYSTEM noun heading has no visible A1 label in the retrieved extract; the verb is also A1 but is not the selected POS. https://dictionary.cambridge.org/us/dictionary/learner-english/phone | A1 list: `phone n., v.` (PDF line 597). https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/The_Oxford_3000_by_CEFR_level.pdf | **A1 support for the selected equipment noun.** Do not silently treat the phone-service/system sense or the verb as the selected noun sense. |
| **computer** — noun: electronic information-processing machine | Cambridge Learner's Dictionary labels the noun A1 and defines an electronic machine that stores and arranges information. https://dictionary.cambridge.org/us/dictionary/learner-english/computer | A1 list: `computer n.` (line 167), same PDF. | **Convergent A1 word/POS and noun-sense support.** The draft's phrase “used to work with information” is understandable but less precise than a storage/processing definition. |
| **picture** — noun: drawing, painting or photograph | Cambridge Learner's Dictionary labels the DRAWING ETC noun sense A1. It separately labels the FILM sense B1 and TV-image and IDEA senses B2. https://dictionary.cambridge.org/dictionary/learner-english/picture | A1 list: `picture n.` (line 602), same PDF. | **A1 support for the representation sense only.** The current draft definition aligns with A1; do not transfer B1/B2 labels from the film, screen-image or figurative senses. |
| **bag** — noun: container used to hold/carry things | Cambridge's CONTAINER noun entry is labelled A1; its entry includes paper/plastic containers for goods and a personal-carrying bag. Other slang, baseball and verb senses are separate. https://dictionary.cambridge.org/dictionary/english/bag | A1 list: `bag n.` (line 58), same PDF. | **A1 support for the ordinary container noun.** The draft's broad gloss is serviceable; the selected sense should not include the insulting slang use or the baseball base sense. |
| **money** — noun: coins/banknotes used to buy things | Cambridge Learner's Dictionary labels this noun sense A1 and explicitly marks the noun uncountable. https://dictionary.cambridge.org/us/dictionary/learner-english/money | A1 list: `money n.` (line 496), same PDF. | **Convergent A1 support.** Preserve uncountable grammar: `some money / much money`, not `a money` or `many moneys` for the ordinary sense. |
| **key** — noun: shaped metal object for a lock | Cambridge labels the LOCK noun sense A1; the keyboard-part noun sense and the adjective meaning “very important” are B2. https://dictionary.cambridge.org/dictionary/english/key | A1 list: `key n., adj.` (line 423), same PDF. | **A1 support for the lock noun, with a material POS/sense warning.** Oxford's combined A1 `n., adj.` listing conflicts with Cambridge's B2 adjective label; it must not be used to claim the adjective is A1. The provisional task is noun/lock only. |
| **shirt** — noun: upper-body garment, typically with collar/buttons | Cambridge labels the ordinary shirt noun A1 and describes an upper-body garment, usually with a collar and buttons. https://dictionary.cambridge.org/dictionary/english/shirt | A1 list: `shirt n.` (line 696), same PDF. | **Convergent A1 support.** Avoid a gender-exclusive definition; the ordinary garment can be worn by anyone. Keep `shirt` distinct from the broader `T-shirt` category where the teaching distinction matters. |
| **shoe** — noun: footwear for one foot | Cambridge Learner's Dictionary labels the noun A1 and defines a strong covering for the foot, often made of leather. https://dictionary.cambridge.org/us/dictionary/learner-english/shoe | A1 list: `shoe n.` (line 697), same PDF. | **Convergent A1 support.** Preserve countability and the common pair pattern (`a shoe`, `shoes`, `a pair of shoes`). |

## English, Myanmar and original-example editorial triage

The following are author-side suggestions for a future human reviewer. They do not change the frozen first-pass shortlist.

| Word | English definition / sense refinement | Myanmar gloss check | Existing example and grammar |
|---|---|---|---|
| phone | “A device used to call or talk to people” fits the A1 equipment sense. Keep the telephone-system sense separate. | `ဖုန်း` is natural and concise. Do not force the service/system meaning into the device gloss. | “My phone is on the table.” Correct: possessive determiner + singular count noun + present simple be + place phrase. |
| computer | Prefer “An electronic machine that stores and processes information” for a more precise beginner definition. | `ကွန်ပျူတာ` is accurate and standard. | “I use a computer at school.” Correct: present simple, first-person subject, singular count noun with `a`. |
| picture | Prefer “A drawing, painting or photograph of someone or something” to keep the A1 representation sense explicit. | `ပုံ၊ ရုပ်ပုံ` is suitable. `ဓာတ်ပုံ` alone is too narrow because a picture may be drawn or painted. | “This picture is beautiful.” Correct: demonstrative determiner + singular noun + linking verb + adjective. |
| bag | “A container used to carry things” is a reasonable simple gloss for the A1 container sense. | `အိတ်` is accurate and broad enough for an ordinary bag. | “The bag is under the chair.” Correct: definite noun phrase + be + prepositional place phrase. |
| money | Keep the ordinary medium-of-exchange sense; do not confuse it with wealth, funds or a particular sum. | `ငွေ၊ ပိုက်ဆံ` is accurate; `ပိုက်ဆံ` is more conversational. | “I need money for the bus.” Correct: `money` is uncountable and has no article here. |
| key | Keep the physical lock-opening noun, not figurative `သော့ချက်` (“key point”) or the B2 adjective. | `သော့` is the direct gloss. | “Where is the key?” Correct: singular definite noun phrase in a wh-question. |
| shirt | Prefer “A piece of clothing worn on the upper body, usually with a collar and buttons at the front.” This is more discriminating than generic “clothing worn on the upper body”. | `ရှပ်အင်္ကျီ` is more precise than generic `အင်္ကျီ`. | “He wears a blue shirt.” Correct: third-person singular `wears`; `a` before singular count noun; adjective before noun. |
| shoe | Keep the physical footwear sense, not a horseshoe or idiom. | `ဖိနပ်` is accurate; context supplies singular/plural. | “My shoe is wet.” Grammatically correct, but “My left shoe is wet” is a more natural original example because it makes the singular shoe explicit. |

## Risk and release disposition

1. **Exact-sense boundaries matter even in A1.** `picture` has B1/B2 senses, `key` has B2 senses, and `phone` has a separate system noun and verb. The task remains limited to the recorded noun sense.
2. **Word/POS list evidence is not a sense-level verdict.** Oxford's A1 word-list placement supports inclusion at the headword/POS level, but the Cambridge exact-sense labels are needed to distinguish polysemous meanings. The combined Oxford `key n., adj.` entry must not erase the Cambridge A1/B2 distinction.
3. **No named-entity or historical WordNet issue was identified in these eight ordinary common-noun target senses.** This is a bounded triage observation, not a complete lexical-resource audit.
4. Cambridge examples were not copied into the shortlist; the examples above are the existing project-authored sentences and proposed editorial refinements only.
5. **No independent review was performed.** Cambridge indexed extracts and the Oxford list are evidence leads for a human reviewer to reopen, verify against the exact current sense and content hash, and assess alongside fluent Myanmar and example grammar.
6. No review task, reviewer identity, source receipt, approval flag, editorial hold, shortlist field, audio asset, release manifest, production file or protected lesson was changed.

**Result:** eight A1 source-research rows documented; **0 independently reviewed, 0 approved, all 8 still on editorial hold**. This packet is not independent verification and does not change release readiness.
