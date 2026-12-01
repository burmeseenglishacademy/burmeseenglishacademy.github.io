# C1 exact-sense and part-of-speech triage: spy, sacred, legendary — 2026-12-01

**Scope:** Three existing C1 provisional shortlist rows only. This is author-side source research, not independent review, not independent signoff, not an approval, and not a change to the frozen 1,000-word shortlist.

- Branch: `cefr-5000-bilingual-qa-staging`
- Observation date: 2026-12-01
- Frozen shortlist blob: `475e68ae17ab97bd937e73e5ce4794e0dcd76551`
- Updated review-task blob after adding only source URLs/date for these three rows: `d9b5dc04b3632ee263a6332b53f9c0d7b5990726`
- Packet: `draft/CEFR-1000-EVIDENCE-2026-12-01-C1-SPY-SACRED-LEGENDARY-POS-SENSE-TRIAGE.json`
- Publisher source records: 13; direct publisher page inspections: 2; independent approvals: 0.

## 1. `spy` — noun, C1 provisional; serious exact-POS conflict

Frozen row `CEFR1000-C1-0818`:

- Definition: “A person who secretly collects information for another organisation.”
- Myanmar: “သူလျှို”
- Example: “The spy passed information to another country.”

**Evidence observed**

- Cambridge Advanced Learner's Dictionary labels the exact noun **B1**; its same entry separately labels the espionage **verb C1**. Cambridge Learner's Dictionary also labels the noun **B1**. Sources: [Cambridge Advanced entry](https://dictionary.cambridge.org/us/dictionary/english/spy), [Cambridge Learner's entry](https://dictionary.cambridge.org/dictionary/learner-english/spy).
- Oxford Advanced Learner's Dictionary's noun entry defines a person seeking secret information and carries War and conflict C1 and Jobs C1 topic tags. Oxford's War and conflict list directly inspected on this date shows **spy noun C1** at lines 3902–3908 and **spy verb C1** at lines 3910–3912. Sources: [Oxford noun entry](https://www.oxfordlearnersdictionaries.com/definition/english/spy_1), [Oxford War and conflict list](https://www.oxfordlearnersdictionaries.com/topic/war-and-conflict), [Oxford verb entry](https://www.oxfordlearnersdictionaries.com/definition/english/spy_2).
- Cambridge noun B1 versus Oxford noun C1 is a real cross-publisher level conflict for the target POS. The Cambridge C1 verb label must never be transferred to the noun. Do not automatically retier; keep the row on hold for independent adjudication.
- Direct Cambridge and Oxford entry-page attempts returned HTTP 403. The Oxford topic list opened successfully; its noun/verb rows were inspected directly. Search-indexed extracts are not described as direct entry-page verification.

**Editorial triage, not signoff**

The definition is understandable but broad. The example is grammatical, though “passed information to another country” is less precise than naming a recipient. Possible new original example for reviewer consideration: “The spy secretly sent military information to a foreign government.” The Myanmar gloss “သူလျှို” is concise; a longer explanation could mention secretly collecting and passing information, but a fluent reviewer must decide whether that is natural and useful.

## 2. `sacred` — adjective, C1 provisional; sense split is material

Frozen row `CEFR1000-C1-0817`:

- Definition: “Considered holy or deserving religious respect.”
- Myanmar: “အထွတ်အမြတ်ထားသော၊ ဘာသာရေးအရ မြင့်မြတ်သော”
- Example: “The temple is a sacred place for many people.”

**Evidence observed**

- Cambridge Advanced Learner's Dictionary labels the holy/deserving-respect and connected-with-religion adjective senses **C1**, but labels a separate figurative sense meaning “too important to be changed” **C2**. The Cambridge Learner's entry also separates the religious and figurative senses, but the captured extract shows no CEFR label. Sources: [Cambridge Advanced entry](https://dictionary.cambridge.org/us/dictionary/english/sacred), [Cambridge Learner's entry](https://dictionary.cambridge.org/dictionary/learner-english/sacred).
- Oxford's entry directly inspected on this date defines sense 1 as connected with God/a god and holy; its Religion and festivals topic tag is C1 (lines 107–117). Sense 2 means very important and treated with great respect (lines 134–138), without a separate CEFR tag shown in the inspected entry. Source: [Oxford sacred entry](https://www.oxfordlearnersdictionaries.co.uk/us/definition/english/sacred).
- The frozen definition and example select the religious/holy sense, not the separate C2 figurative sense. This is C1-aligned publisher evidence for the intended sense, not a universal CEFR verdict.

**Editorial triage, not signoff**

The English definition and example are grammatical and sense-matched. The Myanmar wording is understandable; a fluent reviewer should decide whether its two phrases are complementary or unnecessarily repetitive.

## 3. `legendary` — adjective, C1 provisional; keep two senses distinct

Frozen row `CEFR1000-C1-0836`:

- Definition: “Very famous and admired, often because of achievements.”
- Myanmar: “ဒဏ္ဍာရီလာလို ထင်ရှားကျော်ကြားသော”
- Example: “The legendary singer performed one final concert.”

**Evidence observed**

- Cambridge Advanced Learner's Dictionary explicitly labels both adjective senses C1: (1) very famous and admired/spoken about, and (2) from a legend. Source: [Cambridge legendary entry](https://dictionary.cambridge.org/us/dictionary/english/legendary).
- Oxford's captured entry confirms the two senses—very famous and talked about a lot; and mentioned in stories from ancient times—but no CEFR label was visible in the captured extract. Source: [Oxford legendary entry](https://www.oxfordlearnersdictionaries.com/definition/english/legendary).
- Cambridge direct page open returned HTTP 403; Oxford direct page open returned HTTP 403. The publisher search extracts are retained as search-indexed evidence only.

**Editorial triage, not signoff**

The English definition and example select the famous/admired sense, not the “from a legend” sense. The phrase “often because of achievements” may be too narrow: a person can be legendary because of reputation or repeated public discussion. The Myanmar wording “ဒဏ္ဍာရီလာလို” may blur the two senses. Possible clearer gloss for the target sense: “အလွန်ကျော်ကြားပြီး လူအများက လေးစားပြောဆိုကြသော”; reserve “ဒဏ္ဍာရီထဲက” for the story-origin sense. A fluent Myanmar reviewer must decide.

## Provenance and limits

All source URLs, search-result references, direct-open attempts/statuses, exact POS, observed labels and date are retained in the JSON packet. The two direct inspections are Oxford's War and conflict topic list and Oxford's sacred entry. Cambridge and most Oxford entry-page attempts were blocked with HTTP 403; this is disclosed rather than silently treated as direct access.

No CEFR level, shortlist definition, Myanmar meaning or example was changed. Only `source_evidence_urls` and `source_observed_on` were populated for the three matching review tasks. For `spy`, the task's Cambridge learner-entry URL is also represented in the main source evidence; the Oxford 5000 PDF and Oxford core-list methodology URL are now separately classified in the JSON packet as contextual word/POS and methodology references, not exact-sense CEFR proof. All reviewer identities/signatures remain null, all review dimensions remain pending, and all approvals remain false.

No WordNet version or synset was supplied; no CEFR level was inferred from WordNet. Historical WordNet/synset provenance and the project-wide named-entity/homonym audit remain **NOT PERFORMED**. These three target forms are ordinary common lexical items; proper names occurring in publisher examples are not project vocabulary candidates.

**Release effect:** no approval, no retiering, no shortlist change, no production change, and no deployment. All three entries remain on editorial hold.
