# CEFR-1000 B2 second-tranche exact-sense research

**Observed:** 2026-12-01  
**Scope:** user-approved CEFR-1000 only; B2 provisional tranche 2  
**Status:** author-side source leads only — not independent verification  
**Frozen shortlist blob:** `475e68ae17ab97bd937e73e5ce4794e0dcd76551`  
**Updated review-task blob:** `ef4ae8b6008b84c5565e2c5c16565a330f7c65a4`

## Main findings

Ten existing B2 entries were checked against official Cambridge/Oxford publisher evidence. Five have Cambridge B2 exact-sense alignment. Five are challenged by lower-level evidence or a sense split that means the current example does not clearly use the B2 sense.

| Headword | Current example sense | Publisher observation | Editorial risk |
|---|---|---|---|
| client | professional-services recipient | Cambridge Learner's B2 exact sense | B2 alignment lead; Burmese ဖောက်သည် may be broader than the selected service-recipient sense |
| incident | unusual/unpleasant event | Cambridge Learner's B2 exact sense | B2 alignment lead; the article “the” presupposes a known incident in the example |
| expansion | increase in size/amount | Cambridge Learner's B2 exact sense; Oxford 5000 lists noun B2 | B2 alignment lead; Oxford is headword/POS corroboration only |
| significantly | by a large/noticeable amount | Cambridge B2 exact sense; Oxford word list B2 adverb | B2 alignment lead; second Myanmar gloss fragment may imply importance rather than degree |
| widely | across many people/places | Cambridge Learner's B2 exact sense | B2 alignment lead; Myanmar collocation should fit distribution/use |
| sight | ability to see | Cambridge exact sense B1; Oxford word list noun B1 | Strong B2-to-B1 challenge |
| manage | succeed in doing something difficult | Cambridge exact sense B1 | Strong B2-to-B1 challenge; `manage + to-infinitive` pattern is correct |
| quit | leave a job / stop an activity | Cambridge exact sense B1; Oxford word list verb B1 | Strong B2-to-B1 challenge; two senses are merged in the Myanmar gloss |
| attractive | pleasant to look at | Cambridge visual sense A2; separate “interesting or useful” sense B2; Oxford Appearance topic marker A2 | B2 label belongs to a different sense from the current packaging-design example |
| height | measurement of how tall/high something is | Oxford dictionary search-index extract marks measurement topic A2 | B2-to-A2 challenge; current definition/example are basic measurement sense |

No level has been changed. These are author-side challenges for independent reviewers, not automatic reclassification.

## Myanmar and example-grammar prompts

- **client:** ဖောက်သည် is familiar but may mean an ordinary buyer. A reviewer should test ဝန်ဆောင်မှု သို့မဟုတ် အကြံဉာဏ်ရယူသူ against the professional-service context.
- **incident:** မမျှော်လင့်ထားသော (“unexpected”) is not identical to unusual. ထူးခြားသော သို့မဟုတ် မနှစ်မြို့ဖွယ် ဖြစ်ရပ် may be closer, subject to fluent Myanmar review.
- **expansion:** တိုးချဲ့မှု is concise; the reviewer should check the natural noun form for a factory/company becoming larger.
- **significantly:** သိသိသာသာ is natural for a large/noticeable degree. အရေးပါသော အတိုင်းအတာဖြင့် may introduce an “importance” nuance.
- **widely:** ကျယ်ကျယ်ပြန့်ပြန့် fits broad use; နေရာအနှံ့အပြားတွင် may fit a distribution-focused sentence.
- **sight:** အမြင်အာရုံ fits visual ability, not a view or tourist attraction.
- **manage:** the current Myanmar gloss is accurate but long; check whether အခက်အခဲရှိသော်လည်း လုပ်နိုင်သည် preserves the success sense.
- **quit:** the current gloss combines leaving a job and stopping an activity; the example uses only the job sense.
- **attractive:** the visual sense should be separated from the B2 “interesting/useful” sense; ဆွဲဆောင်မှုရှိသော may be too broad without context.
- **height:** အမြင့် is natural for the measurement sense; figurative “high point/peak” uses need separate treatment.

Grammar observations:
- `incident`: “the incident” is grammatical but assumes the event is already identifiable; “an incident” would be more self-contained for a first mention.
- `manage`: `manage + to-infinitive` is correct.
- `quit`: `decide + to-infinitive` and `quit + direct object` are correct; no preposition is needed.
- `attractive design` and `height of the box` are grammatically sound.
- `widely used` is a natural passive collocation.
- Other examples are grammatical in their stated contexts; all remain unapproved pending independent review.

## Source and provenance notes

Official Cambridge search-index observations:
- [client — Cambridge Learner's Dictionary](https://dictionary.cambridge.org/dictionary/learner-english/client)
- [incident — Cambridge Learner's Dictionary](https://dictionary.cambridge.org/dictionary/learner-english/incident)
- [expansion — Cambridge Learner's Dictionary](https://dictionary.cambridge.org/dictionary/learner-english/expansion)
- [significantly — Cambridge English Dictionary](https://dictionary.cambridge.org/dictionary/english/significantly)
- [widely — Cambridge Learner's Dictionary](https://dictionary.cambridge.org/dictionary/learner-english/widely)
- [sight — Cambridge Learner's Dictionary](https://dictionary.cambridge.org/dictionary/learner-english/sight)
- [manage — Cambridge English Dictionary](https://dictionary.cambridge.org/dictionary/english/manage)
- [quit — Cambridge Learner's Dictionary](https://dictionary.cambridge.org/dictionary/learner-english/quit)
- [attractive — Cambridge Learner's Dictionary](https://dictionary.cambridge.org/dictionary/learner-english/attractive)

Official Oxford observations:
- [Oxford 5000 PDF](https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/The_Oxford_5000_by_CEFR_level.pdf) — directly opened; `expansion` appears as a B2 noun in the B2 section.
- [Oxford word lists](https://www.oxfordlearnersdictionaries.com/wordlists/oxford3000-5000) — search-index observations show `sight` noun B1, `quit` verb B1, and B2 adverb evidence for `significantly`; these are headword/POS-level tags.
- [Oxford attractive entry](https://www.oxfordlearnersdictionaries.com/definition/english/attractive) — search-index extract shows the appearance sense under Appearance A2.
- [Oxford height entry](https://www.oxfordlearnersdictionaries.com/definition/english/height) — search-index extract shows measurement topics at A2.

Cambridge and Oxford dictionary-page opens returned HTTP 403 in this run; therefore their search-index extracts are retained as author-side leads only. The Oxford 5000 PDF was directly opened. Each observation is dated 2026-12-01 in the JSON packet. No third-party CEFR source was used.

## Historical WordNet, named entities and conflicts

No WordNet synset mapping was performed. Historical WordNet sense order must not be treated as CEFR evidence. Named-entity/canonical-form screening remains unperformed. Cross-level conflict and unsubstantiated-CEFR risk reviews remain pending for all ten tasks.

## Review boundary

All ten entries remain `editorial_hold: true`; all shortlist review flags and release approvals remain false; all review-task dimensions remain `PENDING`; no reviewer identity or signature is supplied. This packet does not approve, relevel or rewrite any entry.
