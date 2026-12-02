# A2 noun and function-word exact-sense / cross-publisher triage — 2 December 2026

**Scope:** user-approved 1,000-word CEFR A1–C1 project only; not the superseded 5,000-word plan.  
**Status:** author-side research only. No independent review, approval, CEFR promotion or editorial-hold release.  
**Observed:** 2026-12-02.  
**Frozen inputs:** shortlist blob `475e68ae17ab97bd937e73e5ce4794e0dcd76551`; review-task blob `2a4a098a23910ebdf56d1507fe69e5d822848477`.

## Findings

Ten A2 provisional entries were checked against Cambridge publisher-owned search-result extracts and the directly opened Oxford 3000 by CEFR level PDF.

| Word | Provisional | Cambridge exact sense | Oxford 3000 headword/POS | Main issue |
|---|---:|---|---:|---|
| season | A2 | B1 special-time noun | A2 | “rainy season” selects the Cambridge B1 special-time sense; Oxford lists the noun at A2 |
| important | A2 | A1 valuable/useful/necessary; B1 powerful/influential | A1 | Current definition blends A1 and B1; example selects A1 |
| price | A2 | A2 cost noun | A1 | Cross-publisher level disagreement |
| account | A2 | B1 bank-account noun; B2 report sense | A2 | Current definition/example select bank sense; Cambridge B1 vs Oxford A2 |
| clear | A2 | A2 easy-to-understand adjective | A2 | Definition combines understand and see senses; example selects understand |
| contact | A2 | A2 communicate verb | B1 | Cambridge A2 vs Oxford B1; preserve verb POS |
| plan | A2 | A2 decision/arrangement noun | A1 | Cambridge A2 vs Oxford A1 |
| cost | A2 | A2 money noun | A1 | Cambridge A2 vs Oxford A1; example is semantically awkward |
| project | A2 | A2 school-work / planned-work noun in Essential British English | A1 | Example selects class project; definition is broader; Cambridge advanced source separately labels broad planned-work sense B2 |
| offer | A2 | A2 agree-to-give verb; B1 provide/supply sense | A2 | Current example selects B1 provide/supply, not the A2 sense in the definition |

Seven records show Cambridge/Oxford level differences. These are not grounds for automatic re-leveling: Oxford's list is headword/POS-level evidence, and the publishers' frameworks differ.

## Bilingual, definition and example QA prompts

- **season:** `ရာသီ` is broad; `မိုးရာသီ` is more specific for the current example.
- **important:** `အရေးကြီးသော` fits the A1 valuable/necessary sense. The current English definition also says “influence”, which risks blending the B1 powerful/influential sense.
- **price:** `ဈေးနှုန်း` is a clear gloss for the amount paid to buy something.
- **account:** `ဘဏ်စာရင်း` is precise for the bank sense; keep it separate from a report/account of events.
- **clear:** `ရှင်းလင်းသော` fits instructions; `ကြည်လင်သော` is more suitable for transparent water or a clear image.
- **contact:** `ဆက်သွယ်သည်` is natural for phone, email or message. The example's transitive pattern `contact + object` is correct.
- **plan:** `အစီအစဉ်` is a concise natural gloss. “Our plan is to visit …” has a correct to-infinitive complement.
- **cost:** `ကုန်ကျစရိတ်` fits the money sense. “The cost of the ticket includes lunch” is grammatically possible but semantically awkward; the ticket, not its cost, includes lunch. A clearer noun example for a human reviewer to consider is “The cost of the ticket is £20.”
- **project:** `စီမံကိန်း` can suggest a larger undertaking. For a class project, a reviewer may prefer `ကျောင်းလေ့လာရေးလုပ်ငန်း` or `ကျောင်းပရောဂျက်`, depending on audience and register.
- **offer:** `ကမ်းလှမ်းသည်` fits the A2 willingness/agree-to-give sense. “They offer free lessons …” uses the B1 provide/supply sense; an A2 example could be “She offered me a seat.”

These are author-side editorial prompts, not fluent-Myanmar signoff or example approval. No shortlist text was changed.

## Provenance and limitations

- Cambridge source URLs and exact-sense observations are retained per record in the JSON packet. The ten official Cambridge target pages all returned HTTP 403 when opened directly in this run. Their evidence is therefore explicitly labelled publisher-owned search-result extracts, not direct page inspections.
- Oxford source: [The Oxford 3000 by CEFR level PDF](https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/The_Oxford_3000_by_CEFR_level.pdf). It was directly opened and inspected. Section boundaries recorded in the packet are A1 line 4, A2 line 919 and B1 line 1939; each word's exact PDF line is retained.
- Historical WordNet mapping remains unresolved and was not performed. The named-entity screen is not comprehensive.

## Review boundary

The ten canonical review tasks remain pending; the shortlist and canonical task file were not modified. Each packet record is `NOT_REVIEWED`, reviewer identity/signature are null, independent signoff is false and release approval is false. No audio, listening, physical iPhone review, hosting signoff, preservation receipt or deployment is claimed.

**No release promotion:** all 1,000 provisional entries remain on editorial hold; independent approval remains 0/1,000.
