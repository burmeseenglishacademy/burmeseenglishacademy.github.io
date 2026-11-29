# A2 ten-word CEFR-boundary and example-alignment audit — 2026-11-29

**Scope:** author-side evidence triage only; not independent review and not an approval.  
**Observation date:** 2026-11-29.  
**Repository branch:** `cefr-5000-bilingual-qa-staging`.  
**Frozen shortlist blob:** `475e68ae17ab97bd937e73e5ce4794e0dcd76551`.  
**Frozen review-task blob:** `77abf35146825f05e3e58cfdd7a73b3c7302c967`.  
**Source batch:** `draft/A2-C1-EDITORIAL-STARTER.json`, blob `b04dd85db5cfae131c25aa4c73109778991b6fdc`.

This pass joins each entry by canonical task ID, headword, POS, source path/index and source blob SHA. It does not modify either frozen JSON file. Cambridge/Oxford levels are recorded for the selected sense/POS where the cited source explicitly supplies them. A missing label is not treated as evidence for A2.

## Findings

| Task | Headword / selected POS | Current A2 sense and example | Source-backed finding | Editorial disposition |
|---|---|---|---|---|
| CEFR1000-A2-0211 | company / noun | A business that sells goods or services. “She works for a small company.” | Cambridge Learner’s Dictionary labels the business-organization noun **A2**. The selected definition and example align with that sense. | A2 support found. Myanmar `ကုမ္ပဏီ၊ လုပ်ငန်း` is understandable; `ကုမ္ပဏီ` is the more exact equivalent for the defined organization. |
| CEFR1000-A2-0214 | system / noun | A set of connected parts that work together. “The new system keeps track of our orders.” | Cambridge labels the set/device and computer-equipment senses **B1**. The example points to a software/business tracking system, not a simpler physical set. | Strong A2 placement challenge; consider B1 or a genuinely simpler, source-supported A2 sense if one is documented. `စနစ်` is a suitable Myanmar gloss. |
| CEFR1000-A2-0215 | case / noun | A particular situation or example. “In this case, we should wait.” | Cambridge Learner’s Dictionary labels the situation/example sense **B1**. The Oxford 3000 indexed entry lists `case noun A2`, so publisher evidence conflicts for the lemma/POS; the Oxford list snippet does not expose the selected sense detail. | Retain as a publisher-level conflict, not a settled A2 result. The current example is the Cambridge B1 situation sense. `အခြေအနေ` is more exact than the broader pair `အခြေအနေ၊ ဖြစ်ရပ်` in this sentence. |
| CEFR1000-A2-0217 | change / verb | To make or become different. “We need to change the meeting time.” | Cambridge Learner’s Dictionary labels the selected “make or become different” verb sense **A2**. It separately labels “exchange one thing for another” A1 and clothing/journey/money senses A2. | A2 support found for the intended sense. Keep the definition anchored to “make or become different”; avoid mixing in the A1 exchange sense. |
| CEFR1000-A2-0218 | enough / determiner | As much or as many as needed. “We have enough chairs for everyone.” | Cambridge Grammar confirms that `enough` functions as a determiner before nouns. Oxford 3000 labels `enough determiner` **A1** (and separately labels its adverb and pronoun uses). No Cambridge CEFR label for this exact determiner entry was confirmed in this pass. | A1 placement challenge from Oxford; do not transfer the adverb or pronoun label to the determiner without checking POS. Myanmar `လုံလောက်သော` is understandable; `လုံလောက်တဲ့` is more natural in a learner-facing phrase such as `လူတိုင်းအတွက် လုံလောက်တဲ့ ကုလားထိုင်တွေ`. |
| CEFR1000-A2-0219 | support / verb | To help someone succeed or manage a difficulty. “My colleagues support me when I need help.” | Cambridge labels the selected practical/emotional help verb sense **B1**. It separately labels support-for-a-sports-team B1, support-an-activity B2, and the physical-holding sense C2. | Strong A2 placement challenge. The Myanmar gloss `ကူညီပံ့ပိုးသည်` fits the selected help sense; do not substitute a different sense merely to preserve the level. |
| CEFR1000-A2-0220 | power / noun | The ability to control or influence what happens. “The manager has the power to approve requests.” | Cambridge Learner’s Dictionary labels the control/influence noun sense **B2**. It labels the energy noun sense B1; the current manager/approval example is authority/control, not energy. | Strong A2 placement challenge. Myanmar `အာဏာ၊ သြဇာလွှမ်းမိုးနိုင်စွမ်း` is more precise for this example than the broad `အာဏာ၊ စွမ်းအား`. |
| CEFR1000-A2-0221 | believe / verb | To think that something is true. “I believe his explanation.” | Cambridge Learner’s Dictionary labels the selected true/thinking verb sense **A2**. Oxford 3000 lists `believe verb A1`. | Publisher-level A1/A2 difference. The selected meaning and example align with Cambridge A2; keep the disagreement visible rather than treating one list as universal. Myanmar `ယုံကြည်သည်` is suitable. |
| CEFR1000-A2-0222 | job / noun | Paid work that someone does regularly. “She found a new job in a factory.” | Cambridge labels paid employment **A1** and a distinct “piece of work/task” sense **A2**. | Strong A2 placement challenge for the current entry: definition and example are clearly the A1 employment sense. If retained at A2, a separately documented task sense and a new example would be needed; its Myanmar gloss would shift toward `လုပ်စရာအလုပ်၊ တာဝန်`. |
| CEFR1000-A2-0226 | order / noun | A request to buy goods or services. “The customer placed an order for ten boxes.” | Cambridge labels the request-for-goods noun sense **A2**; its Learner’s Dictionary also distinguishes other noun senses such as tidiness (B2). Oxford’s Cooking and Eating topic list displays `order noun A2`, though topic-list context is not a complete exact-sense adjudication. | A2 support found for the request sense. `မှာယူမှု` is suitable; the countable noun and collocation `place an order` are correctly represented. |

## Source register

All sources below were observed on 2026-11-29.

1. Cambridge Learner’s Dictionary, **company** (business noun, A2): https://dictionary.cambridge.org/us/dictionary/learner-english/company
2. Cambridge Dictionary, **system** (set/computer system noun, B1): https://dictionary.cambridge.org/us/dictionary/english/system?topic=computer-concepts
3. Cambridge Learner’s Dictionary, **case** (situation noun, B1): https://dictionary.cambridge.org/dictionary/learner-english/case
4. Oxford Learner’s Dictionaries, Oxford 3000/5000 indexed word-list entry (`case noun A2` appears in the indexed result; exact sense is not exposed in that snippet): https://www.oxfordlearnersdictionaries.com/wordlists/oxford3000-5000?dataset=english&level=b2&list=ox3000
5. Cambridge Learner’s Dictionary, **change** (verb, “become/make different”, A2): https://dictionary.cambridge.org/dictionary/learner-english/change
6. Cambridge Grammar, **enough** (determiner/pronoun/adverb distinction; grammar support, not a CEFR label): https://dictionary.cambridge.org/grammar/british-grammar/enough
7. Oxford Learner’s Dictionaries, Oxford 3000/5000 indexed entry (`enough determiner A1`): https://www.oxfordlearnersdictionaries.com/wordlists/oxford3000-5000?dataset=english&level=a2&list=ox3000
8. Cambridge Dictionary, **support** (help verb, B1; other senses separately B1/B2/C1/C2): https://dictionary.cambridge.org/dictionary/english/support
9. Cambridge Learner’s Dictionary, **power** (control/influence noun, B2; energy noun B1): https://dictionary.cambridge.org/dictionary/learner-english/power
10. Cambridge Learner’s Dictionary, **believe** (true/thinking verb, A2): https://dictionary.cambridge.org/dictionary/learner-english/believe
11. Oxford Learner’s Dictionaries, Oxford 3000/5000 indexed entry (`believe verb A1`): https://www.oxfordlearnersdictionaries.com/wordlists/oxford3000-5000?dataset=english&level=b1&list=ox3000
12. Cambridge Learner’s Dictionary, **job** (paid employment A1; task/piece-of-work A2): https://dictionary.cambridge.org/us/dictionary/learner-english/job
13. Cambridge Dictionary, **order** (request noun A2): https://dictionary.cambridge.org/dictionary/english/order
14. Oxford Learner’s Dictionaries, **Cooking and Eating** topic list (`order noun A2`; contextual topic evidence): https://www.oxfordlearnersdictionaries.com/topic/cooking-and-eating

## Overall disposition

- **A2 evidence aligned:** company, change, order.
- **Publisher disagreement:** case (Cambridge B1 vs Oxford 3000 A2), believe (Cambridge A2 vs Oxford 3000 A1).
- **Clear A1/B1/B2 challenge to current A2 sense:** system (B1), enough determiner (Oxford A1), support (B1), power control/influence noun (B2), job paid-employment noun (A1).
- No automatic level changes, quota replacements, shortlist edits, Myanmar/example rewrites or approvals are made by this note. These are source-backed author-side triage findings for a later independent reviewer to adjudicate.
- Every task remains `PENDING_INDEPENDENT_REVIEW`; reviewer identity/signature and source-observation fields in the task JSON remain unchanged. This note does not count as an independently checked word.
