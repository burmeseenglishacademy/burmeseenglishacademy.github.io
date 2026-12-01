# CEFR-1000 B1 foundational exact-sense triage — 2026-12-01

**Scope:** Ten provisional B1 entries in the user-approved 1,000-word CEFR A1–C1 project only.  
**Status:** AUTHOR-SIDE RESEARCH ONLY — NOT INDEPENDENTLY REVIEWED. All ten remain on editorial hold.  
**Review boundary:** This is not an independent signoff. No reviewer decision or approval is claimed.  
**Frozen shortlist:** `475e68ae17ab97bd937e73e5ce4794e0dcd76551`  
**Frozen review tasks after dated source URLs were added:** `1cd50b9f17259d663b02cfabc3a863564dda7da7`

## Findings

| Headword / POS | Cambridge exact-sense observation | Oxford 3000 observation | B1-lane triage |
|---|---|---|---|
| weekend — noun | A1 Saturday/Sunday period | A1 noun | A1 challenge; both publisher word resources agree |
| rich — adjective | A2 money/wealth sense; other rich senses have different labels | Not used | A2 challenge; frozen example is wealth sense |
| machine — noun | A2 powered equipment | Not used | A2 challenge; frozen example selects equipment sense |
| band — noun | A1 group of musicians | Not used | A1 challenge; music sense only |
| worst — adjective | A2 superlative adjective; Cambridge separately labels the noun B1 and adverb B2 | A2 adjective; Oxford lists other POS uses separately | A2 adjective challenge; do not borrow another POS label |
| cash — noun | A2 coins/notes sense; separate B1 sense means money in any form | Not used | A2 challenge; frozen wording explicitly selects coins/notes |
| trip — noun | A2 journey sense; a separate fall/tripping sense exists | Not used | A2 challenge; journey example |
| ship — noun | A2 large boat sense | Not used | A2 challenge; noun, not the verb meaning to send goods |
| basic — adjective | B1 main/necessary/simple adjective senses | Not used | B1 alignment lead; not approval |
| grow — verb | A2 plant-growth sense; B1 increase/hair senses; B2 gradual-become sense | Not used | A2 challenge; plant example selects A2 |

**Triage count:** 9 challenged lower-level senses; 1 B1-aligned sense; 0 independent approvals.

## Myanmar and example observations

- **weekend:** `သီတင်းပတ်ကုန်` is concise and natural. The frozen `at the weekend` phrase is standard British English. The sentence is grammatical, but its grammar does not make the noun B1.
- **rich:** `ချမ်းသာကြွယ်ဝသော` fits the wealth sense. It must not be reused indiscriminately for rich food, colour, voice, history or “rich in” uses. `become + adjective` is correct in the example.
- **machine:** `စက်` is natural and concise; `စက်ကိရိယာ` may be more formal but needs a fluent reviewer’s decision. The example’s `cuts ... into smaller pieces` construction is grammatical.
- **band:** `တေးဂီတအဖွဲ့` clearly selects the music-group sense. Singular collective noun + `played` is grammatical and natural.
- **worst:** `အဆိုးဆုံး` is a natural superlative gloss. The example uses `worst` as an adjective modifying `storm`; it is not the B1 noun `the worst` or B2 adverb.
- **cash:** `ငွေသား` is the normal concise gloss for physical cash. `accepts cash only` is idiomatic. Cambridge’s B1 “money in any form” sense is broader than the frozen notes-and-coins definition.
- **trip:** `ခရီး` is natural; `ခရီးစဉ်` may be more specific for a particular journey. `take a trip` is a common collocation and the example is grammatical.
- **ship:** `သင်္ဘော` is the standard noun. `arrive at the port` is natural; the example selects the A2 boat noun, not the verb.
- **basic:** `အခြေခံကျသော` is natural for the adjective. `basic computer skills` is a standard collocation and `teach + object` is grammatical.
- **grow:** `ကြီးထွားသည်` fits plant growth; `ဖွံ့ဖြိုးသည်` is broader and may imply development. A fluent reviewer should choose a single gloss or explain the distinction. `plants grow` is a natural intransitive construction.

## Source URLs and provenance

Cambridge publisher search-index extracts were observed on **2026-12-01**. The extracts displayed the CEFR labels and sense descriptions recorded in the JSON packet. Direct publisher-page inspection was not confirmed; these observations must be reopened and independently checked by reviewers.

- [Cambridge — weekend](https://dictionary.cambridge.org/dictionary/english/weekend)
- [Cambridge — rich](https://dictionary.cambridge.org/dictionary/english/rich)
- [Cambridge — machine](https://dictionary.cambridge.org/us/dictionary/learner-english/machine)
- [Cambridge — band](https://dictionary.cambridge.org/us/dictionary/learner-english/band)
- [Cambridge — worst](https://dictionary.cambridge.org/dictionary/learner-english/worst)
- [Cambridge — cash](https://dictionary.cambridge.org/dictionary/learner-english/cash)
- [Cambridge — trip](https://dictionary.cambridge.org/dictionary/english/trip)
- [Cambridge — ship](https://dictionary.cambridge.org/uk/dictionary/english/ship)
- [Cambridge — basic](https://dictionary.cambridge.org/dictionary/learner-english/basic)
- [Cambridge — grow](https://dictionary.cambridge.org/dictionary/learner-english/grow)
- [Oxford 3000 by CEFR level](https://www.oxfordlearnersdictionaries.com/wordlists/oxford3000-5000)

The Oxford search-index excerpt showed **weekend noun A1** and **worst adjective A2**, alongside different levels for other POS uses of *worst*. Oxford’s wordlist is a headword/POS band list, not a definition-level sense classification. It is corroborating evidence only for the two matching POS observations, not a substitute for exact-sense review.

The machine-readable packet preserves each task ID, shortlist source path/index/blob SHA, frozen definition, Myanmar gloss, example, source URL, CEFR label, sense alignment, observation date, capture method and unresolved risks. The task file was updated only to add source URLs and `source_observed_on` for these ten B1 tasks. No review status, reviewer identity, review dimension, editorial hold or approval flag was changed.

## Review boundary and open risks

- No headword-specific WordNet synset mapping was performed. The legacy WordNet review remains pending for all ten, but official historical-method context was checked directly on 2026-12-01:
  - [Princeton WordNet homepage](https://wordnet.princeton.edu/) states that Princeton WordNet is no longer developed, while the database and tools remain available. It distinguishes POS-specific synsets and represents distinct word meanings in distinct synsets; it also distinguishes common-noun types from named instances (persons, countries and geographic entities).
  - [WordNet library reference](https://wordnet.princeton.edu/documentation/wnintro3wn) documents noun/verb/adjective/adverb POS codes and uses WordNet 3.0 as the default installation path.
  - [WordNet CLI reference](https://wordnet.princeton.edu/documentation/wn1wn) explains POS-specific sense searches and that sense ordering is only an estimate based on frequency tags in a small corpus.
  - **Risk control:** do not treat a legacy WordNet sense number as a CEFR level, frequency guarantee or difficulty ranking. A historical mapping must record the exact WordNet version, POS, synset offset/sense key and matching gloss/example; no such mapping is claimed for these ten entries.
  - The named-entity/type-instance distinction is relevant to screening, but these ten common-word examples have not received a formal instance/homonym audit.
- No entry was screened as finally clear of named-entity or homonym risks; the named-entity review remains pending.
- No CEFR level, definition, Myanmar meaning or example was changed in the shortlist.
- Publisher disagreements and sense-specific distinctions must be adjudicated by an independent reviewer; no majority-vote or author-side approval is implied.
- All ten independent review tasks remain pending. **Independent approvals: 0/10.**
