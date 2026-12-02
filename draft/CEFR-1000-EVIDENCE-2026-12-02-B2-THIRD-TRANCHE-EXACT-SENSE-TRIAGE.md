# CEFR-1000 B2 third-tranche exact-sense and cross-publisher triage

**Observed:** 2026-12-02  
**Scope:** user-approved CEFR-1000 only; staging branch only  
**Status:** author-side source observations; not independent review or approval

## Method and source limitations

Ten frozen B2 shortlist entries were compared with official Cambridge Dictionary search-index extracts and the directly opened Oxford 3000 by CEFR level static PDF. All ten direct Cambridge page-open attempts returned HTTP 403; Cambridge evidence below is therefore search-index evidence only, not direct page inspection. The Oxford PDF was directly opened; its entries establish headword/POS list placement only, not exact-sense certification. Oxford explains that CEFR grades language skills rather than individual vocabulary items and that its lists are aligned as learner guidance: https://www.oxfordlearnersdictionaries.com/about/wordlists/cefr

Oxford PDF: https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/The_Oxford_3000_by_CEFR_level.pdf

## Frozen input provenance

- Provisional shortlist Git blob SHA: `475e68ae17ab97bd937e73e5ce4794e0dcd76551`
- Independent review-task manifest Git blob SHA: `2a4a098a23910ebdf56d1507fe69e5d822848477`
- Research packet Git blob SHA: `ef03f7c52b5b62e8102247502269b411758e05d5`

## Ten-record findings

| Headword | Selected shortlist sense | Cambridge evidence | Oxford 3000 PDF | Editorial risk |
|---|---|---|---|---|
| broad | wide range of subjects/ideas | B1 wide-range/outline senses | B2 adjective, line 2669 | B2 lane challenged; Oxford is headword/POS only |
| heavily | large amount/great force; example rain heavily | B1 degree/intensity | B1 adverb, line 2137 | B2 lane challenged by both |
| hide | conceal an object | B1 put something where it cannot be seen/found | A2 verb, line 1288 | B2 lane challenged; Cambridge/Oxford labels differ |
| print | printed letters/words noun | C2 text noun | B2 noun, line 3101 | B2 headword label does not validate this C2 noun sense |
| reporting | activity of giving information about events | no exact-sense label captured; page open 403 | not found in Oxford 3000 PDF | B2 CEFR claim remains unsubstantiated |
| closely | carefully, paying attention to details | C1 carefully sense; separate B2 relationship sense | B2 adverb, line 2700 | Frozen example selects C1, not B2 relationship sense |
| constantly | all the time or often | B2 | B2 adverb, line 2725 | strongest B2 alignment in this tranche |
| contest | competition in which a winner is chosen | B1 competition noun | B2 noun/verb, line 2729 | B2 combined headword/POS marker is not exact-sense proof |
| hardly | almost not at all | B1 only-just/almost-not sense | B1 adverb, line 2132 | B2 lane challenged by both |
| motor | machine device producing movement/power | B2 device noun | B2 noun/adjective, line 3018 | B2 alignment lead; refine definition precision |

### Cross-level and exact-sense distinctions

- **broad:** the frozen definition and example select the broad-range/coverage sense. Cambridge marks the relevant Learner's Dictionary senses B1; Oxford lists the headword adjective in B2. Do not let the headword-only marker overrule the sense label.
- **heavily:** the example “It rained heavily all night” is grammatical and selects the ordinary degree/intensity use. Cambridge and Oxford both show B1 evidence.
- **hide:** the example selects physical concealment of documents. “ဝှက်ထားသည်” is narrower than “ဖုံးကွယ်သည်”; the latter also covers feelings and information.
- **print:** the entry is a noun, not the Cambridge B2 verb senses for producing books or including text in a newspaper. Cambridge's captured text-noun sense is C2.
- **reporting:** no CEFR level is inferred from the related headword “report”; the derived noun needs its own evidence. Absence from Oxford 3000 is not proof of any particular level.
- **closely:** the frozen “examined the drawing closely” example selects the C1 carefully sense. The same Cambridge page has a separate B2 relationship sense. If an independent editor wants to retain B2, one possible sense-aligned example to assess is “The two departments work closely on safety projects.” This is only a proposal.
- **constantly:** the current example is grammatical and fits the Cambridge B2 all-the-time-or-often sense.
- **contest:** the frozen example selects the B1 competition noun, not a separate contest-for-power sense. Oxford's combined noun/verb entry is headword/POS evidence only.
- **hardly:** “I could hardly hear the speaker” selects the B1 almost-not sense and is grammatical.
- **motor:** the device noun is Cambridge B2. A more exact definition option is “A device that converts electricity or fuel into movement and makes a machine work.” The Myanmar loanword “မော်တာ” may need a short learner-facing explanation.

## Myanmar and example editorial prompts

All ten current examples are grammatical on the evidence checked. The principal concerns are level/sense fit rather than basic grammar. A fluent Myanmar reviewer should assess collocation, register and the distinctions above; none of these notes is an independent Myanmar signoff.

- **broad:** “ကျယ်ပြန့်သော” is understandable but broad; assess whether the translation conveys coverage/range rather than physical width.
- **heavily:** for rain, “မိုးသည်းထန်စွာ ရွာသည်” is more idiomatic than a generic “များစွာ”.
- **hide:** prefer a physical-object gloss such as “ဝှက်ထားသည်” for the selected example; do not merge feelings/information senses.
- **print:** “ပုံနှိပ်စာသား” or “ပုံနှိပ်စာလုံးများ” may be more compact than the current gloss.
- **reporting:** choose between “သတင်းတင်ပြမှု” and “အစီရင်ခံမှု” according to the intended register.
- **closely:** “အသေအချာ” fits carefully; “အနီးကပ်” normally selects a different proximity sense.
- **constantly:** “အမြဲမပြတ်” expresses continuity; “မကြာခဏ” expresses frequency. They are not always interchangeable.
- **contest:** “ပြိုင်ပွဲ” is natural for the selected event sense.
- **hardly:** the Myanmar equivalent is sentence-pattern dependent; assess “မ…သလောက်” in the full sentence.
- **motor:** “မော်တာ” is a familiar loanword; consider whether a concise explanatory gloss is needed for general learners.

## Provenance and non-claims

- Observation date for this packet: 2026-12-02.
- Cambridge source URLs and per-sense label scope are pinned in the JSON. Direct page access is marked NOT_CONFIRMED after HTTP 403.
- Oxford PDF line/page locators are pinned in the JSON. Oxford evidence is explicitly HEADWORD_POS_ONLY.
- No shortlist entry or review task was modified. All ten entries remain on editorial hold.
- No reviewer identity, signature, approval or independent review is claimed.
- No historical WordNet synset mapping or comprehensive named-entity screen is claimed.

## Counts

- Cambridge exact-sense B2 alignment leads: **2** (constantly, motor).
- Lower-level or selected-sense challenges to the B2 lane: **7**.
- Cross-publisher CEFR disagreements: **5**.
- Unsubstantiated CEFR risk: **1** (reporting).
- Independent approvals: **0**.
