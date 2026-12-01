# CEFR-1000 A1 food and animal exact-sense triage

**Observed:** 2026-12-01  
**Scope:** Ten existing A1 provisional shortlist entries only  
**Status:** Author-side source research leads; not independent verification  
**Frozen shortlist blob:** `475e68ae17ab97bd937e73e5ce4794e0dcd76551`  
**Updated review-task blob:** `c58d1509e507ba5ccc4bf45968811512f164f59a`  
**Evidence packet:** `draft/CEFR-1000-EVIDENCE-2026-12-01-A1-FOOD-AND-ANIMAL-EXACT-SENSE-TRIAGE.json`

## Publisher evidence

Ten Cambridge dictionary search-result extracts display A1 for the selected noun senses. Direct opens of all ten Cambridge pages returned HTTP 403 during this observation; no direct Cambridge-page inspection is claimed. The official [Oxford 3000 by CEFR level PDF](https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/The_Oxford_3000_by_CEFR_level.pdf) was opened directly. It lists all ten headwords as A1 nouns at the extracted line locations recorded in the JSON packet.

| A1 headword | Cambridge selected sense | Oxford PDF line | Main editorial issue |
|---|---|---:|---|
| bird | Animal with feathers and wings | 86 | Separate informal person / UK slang senses |
| cow | Farm animal kept for milk or meat | 179 | Myanmar နွား may be broader than female cow; consider နွားမ |
| fish | Animal living in water | 299 | Food noun is also A1; fishing verb is B1 |
| bread | Basic baked flour food | 104 | Uncountable noun; avoid *a bread* for the general food sense |
| egg | Chicken egg eaten as food | 235 | Separate B2 biological/embryo sense |
| milk | White liquid for feeding babies | 487 | Current English definition says only animals; Cambridge A1 noun includes human milk |
| potato | Round vegetable growing in the ground | 622 | Example “The potato is hot.” is grammatical but context-dependent |
| soup | Hot liquid food | 732 | Normally uncountable; definition omits the common hot feature |
| banana | Long curved fruit with yellow skin | 60 | Countable noun; current “when ripe” is an extra qualifier |
| rice | Small grains from a plant, cooked and eaten | 661 | Myanmar ဆန် = uncooked rice; ထမင်း = cooked rice; example selects cooked sense |

## Myanmar and example-grammar prompts

These are editorial observations for a fluent Myanmar reviewer, not approved translations or edits:

- **bird — ငှက်:** standard broad equivalent. Keep the animal sense separate from informal person uses.
- **cow — နွား:** natural general wording, but it may cover cattle broadly. A reviewer should decide whether **နွားမ** is needed to preserve the female-animal distinction.
- **fish — ငါး:** covers both animal and food. The current example selects the living animal; the B1 verb “to try to catch fish” is outside this noun record.
- **bread — ပေါင်မုန့်:** natural. English uses the general food noun as uncountable: “I eat bread for breakfast.”
- **egg — ဥ၊ ကြက်ဥ:** **ကြက်ဥ** is more specific for the A1 food example. Keep it separate from the B2 biological sense.
- **milk — နို့:** natural and broad. The current English definition may be too narrow because Cambridge's A1 noun definition includes human milk as well as animal milk.
- **potato — အာလူး:** natural. “The potato is hot.” is grammatical, but the definite article assumes a particular potato already known to the listener.
- **soup — ဟင်းချို၊ စွပ်ပြုတ်:** both are understandable; a fluent reviewer should select the most natural general beginner equivalent.
- **banana — ငှက်ပျောသီး:** natural. “I eat a banana after lunch.” correctly uses a singular count noun and article.
- **rice — ဆန်၊ ထမင်း:** retain the raw/cooked distinction. “We eat rice for lunch.” refers to cooked rice, so **ထမင်း** is the closer contextual Myanmar equivalent.

Grammar observations:
- Countable singular nouns in the examples correctly take an article: **a banana**, **an egg**.
- General food nouns **bread, milk, rice** are correctly used without an article in these examples.
- **The bird / the cow / the fish / the potato / the soup** are grammatical definite noun phrases, but their standalone naturalness depends on an identifiable referent or shared context.
- Present-simple subject–verb agreement is correct in “The cow eats grass” and “The fish swims in the river.”

## Sense and level risks

1. **egg:** Cambridge labels the food noun A1 and separately shows an egg containing a developing animal at B2. This is a same-headword, same-POS sense distinction.
2. **fish:** Cambridge labels the animal and food noun senses A1, but the fishing verb B1. The shortlist is explicitly noun.
3. **bird:** Cambridge also shows informal person and UK slang meanings. They are not the selected animal sense.
4. **cow:** Cambridge shows an offensive insult sense. It must not be confused with the animal noun.
5. **milk:** noun and verb senses must remain separate. The A1 record is the liquid noun, not “milk someone” or the verb meaning to obtain milk.

The Oxford PDF corroborates headword/POS placement only; it is not proof that every possible sense has the same level. Oxford's [CEFR explanation](https://www.oxfordlearnersdictionaries.com/about/wordlists/cefr) states that CEFR grades language skills, not individual vocabulary items, while the Oxford 3000 is aligned to CEFR to guide vocabulary learning. These publisher labels are useful placement evidence, not universal CEFR certification.

## Provenance and limits

- Cambridge source URLs and observation date **2026-12-01** are recorded per entry in the JSON packet and linked to the corresponding A1 review tasks.
- All Cambridge direct-page opens returned **HTTP 403**. The evidence is explicitly labelled official search-result extracts with direct page access **NOT_CONFIRMED**.
- The Oxford PDF was directly opened on **2026-12-01**; the A1 headword/POS entries and extracted line numbers are recorded per entry.
- No third-party CEFR labels were used.
- No Princeton WordNet synset mapping was performed. WordNet sense order/frequency must not be treated as CEFR.
- No comprehensive named-entity screening was performed.
- The ten records remain **NOT_REVIEWED**, with no independent reviewer, no signoff and no release approval. The source leads and QA prompts do not change any shortlist wording or CEFR level.

References:
- [Cambridge Learner's Dictionary](https://dictionary.cambridge.org/dictionary/learner-english/)
- [Oxford 3000 by CEFR level PDF](https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/The_Oxford_3000_by_CEFR_level.pdf)
- [Oxford explanation of CEFR and word lists](https://www.oxfordlearnersdictionaries.com/about/wordlists/cefr)
- [Princeton WordNet](https://wordnet.princeton.edu/)
