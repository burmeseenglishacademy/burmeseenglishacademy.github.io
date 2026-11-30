# C1 exact-sense, CEFR conflict and morphology triage — 2026-12-01

**Scope:** user-approved CEFR-1000 only; this is author-side research, not independent review, CEFR certification or release approval.  
**Branch:** `cefr-5000-bilingual-qa-staging`  
**Frozen shortlist blob:** `475e68ae17ab97bd937e73e5ce4794e0dcd76551`  
**Updated review-task blob:** `f8bb730fedb04b0611b312a1815fff224cda8bd1`  
**Observed:** 2026-12-01 (Asia/Singapore)

## Method and limits

Thirteen publisher source records were collected for five frozen C1 tasks. Two pages were directly inspected successfully: Oxford's Change, cause and effect topic list for **ameliorate** (lines 198–200), and Cambridge's English–Traditional Chinese entry for **stringency** (noun sense at lines 36–61; the C1 label appears at line 122). Most Cambridge and Oxford pages returned HTTP 403, or a fetch error, on direct open; those are recorded as search-indexed extracts only.

The evidence is deliberately part-of-speech and lexical-unit bound. In particular, C1 for the noun **stringency** is not evidence that the adjective **stringent** is C1; C1 for the adverb **ubiquitously** is not evidence that the adjective **ubiquitous** is C1. No derived-form level has been transferred.

## Findings

| Frozen task | Exact target | Publisher observation | Provisional disposition |
|---|---|---|---|
| CEFR1000-C1-0977 | conscientious — adjective | Cambridge C1; Oxford Personal qualities C1; Oxford definition describes careful and correct conduct | C1 alignment lead; English gloss should preserve both effort and care |
| CEFR1000-C1-0961 | scrutinize — verb | Cambridge English–Korean entry displays C1 for the careful-examination verb; Oxford confirms the same sense but no visible CEFR tag | C1 alignment lead; Oxford also notes British spelling **scrutinise** |
| CEFR1000-C1-0969 | ameliorate — verb | Oxford Change, cause and effect list directly displays C2 for the verb; Cambridge learner entry confirms the intended sense without a visible CEFR label | C1 challenged by exact-verb C2 publisher evidence |
| CEFR1000-C1-0962 | stringent — adjective | Oxford Permission and obligation list displays C2 for the adjective; Cambridge confirms the adjective sense without a visible CEFR label; Cambridge's related noun **stringency** is C1 | C1 challenged; do not transfer noun C1 to adjective |
| CEFR1000-C1-0964 | ubiquitous — adjective | Cambridge and Oxford confirm the adjective sense but no explicit level was observed; Cambridge C1 tag belongs to adverb **ubiquitously** | C1 unsupported by this evidence set; do not transfer adverb C1 to adjective |

## Exact-source notes

- **conscientious:** Cambridge dictionary: https://dictionary.cambridge.org/dictionary/english/conscientious (C1 adjective, search extract `turn333159search0`; direct open `turn736653view0` returned 403). Oxford definition: https://www.oxfordlearnersdictionaries.com/definition/english/conscientious (search extract `turn333159search12`; direct open `turn736653view1` returned 403). Oxford Personal qualities list: https://www.oxfordlearnersdictionaries.com/topic/personal-qualities (C1 adjective, search extract `turn352419search1`; direct open `turn736653view2` returned 403). The frozen example is grammatical and fits the careful-inspector sense. Possible Myanmar wording, not approved: “အလုပ်ကို တာဝန်သိစွာ၊ ဂရုတစိုက်နှင့် မှန်ကန်စွာ လုပ်ဆောင်သော”.
- **scrutinize:** Cambridge English–Korean entry: https://dictionary.cambridge.org/us/dictionary/english-korean/scrutinize (C1 tag in indexed extract `turn535345search1`; direct open `turn736653view3` returned 403). Oxford entry: https://www.oxfordlearnersdictionaries.com/definition/english/scrutinize (same careful-examination verb sense, `turn535345search0`; direct open `turn736653view4` returned 403). The frozen example is grammatical and natural. Possible Myanmar wording, not approved: “အသေးစိတ်အချက်များကို သိရှိရန် သို့မဟုတ် ပြဿနာများကို ရှာဖွေရန် အလွန်ဂရုတစိုက် စစ်ဆေးသည်”.
- **ameliorate:** Oxford topic list: https://www.oxfordlearnersdictionaries.com/topic/change-cause-and-effect?sublist=cause_and_effect (directly opened as `turn453881view0`, lines 198–200: ameliorate verb C2). Cambridge Learner's Dictionary: https://dictionary.cambridge.org/us/dictionary/learner-english/ameliorate (sense confirmed, no CEFR label observed, `turn333159search18`; direct open `turn736653view5` returned 403). The frozen example “ameliorate flooding” is understandable; “ameliorate the effects of seasonal flooding” is more idiomatic. Possible Myanmar wording, not approved: “မကောင်းသော သို့မဟုတ် ခက်ခဲသော အခြေအနေတစ်ခုကို ပိုမိုကောင်းမွန်သက်သာလာအောင် ပြုပြင်ပေးသည်”.
- **stringent:** Oxford Permission and obligation list: https://www.oxfordlearnersdictionaries.com/topic/permission-and-obligation (C2 adjective in indexed extract `turn352419search2`; direct open `turn736653view6` returned 403). Cambridge adjective entry: https://dictionary.cambridge.org/dictionary/english/stringent (sense confirmed, no visible CEFR tag, `turn333159search7`; direct open `turn736653view7` returned 403). Cambridge related noun: https://dictionary.cambridge.org/dictionary/english-chinese-traditional/stringency (directly opened `turn356421view0`: noun sense lines 51–61 and C1 at line 122). That noun's C1 label is not transferable to the adjective. The frozen example “stringent hygiene rules” is idiomatic. Possible Myanmar wording, not approved: “စည်းကမ်း၊ စံနှုန်း သို့မဟုတ် သတ်မှတ်ချက်များကို အလွန်တင်းကျပ်စွာ ချမှတ်ထားသော”.
- **ubiquitous:** Cambridge Learner's Dictionary: https://dictionary.cambridge.org/us/dictionary/learner-english/ubiquitous (adjective sense, no visible CEFR label, `turn333159search16`; direct open returned fetch error `turn736653view8`). Oxford entry: https://www.oxfordlearnersdictionaries.com/definition/english/ubiquitous (adjective sense, no CEFR label observed, `turn333159search13`; direct open `turn736653view9` returned 403). Cambridge adverb: https://dictionary.cambridge.org/dictionary/english-chinese-simplified/ubiquitously (C1 belongs to the adverb, indexed extract `turn950751search1`; direct open returned fetch error). The frozen example is grammatical. Possible Myanmar wording, not approved: “နေရာအနှံ့အပြားတွင် တွေ့ရသော၊ နေရာတိုင်းနီးပါးတွင် ရှိနေသော”.

## English, Myanmar and example triage

The notes above are editorial suggestions only. They do not alter frozen shortlist text. Reviewers should independently assess definition scope, Myanmar fluency/register, collocation and example grammar. The clearest actionable example refinement is **ameliorate**: improving the *effects* of flooding is more idiomatic than saying a drainage system ameliorates flooding itself.

## WordNet, named entities and review

No WordNet version or synset was supplied for these rows. No CEFR level was derived from WordNet. These are ordinary lexical items in their frozen senses; the project-wide historical WordNet and named-entity/homonym audit remains open.

All five entries remain on editorial hold. All review dimensions remain pending, reviewer identity/signature remains unset, and approval remains false. This packet is **not independent signoff**.

**Release effect:** no shortlist changes, no review-status changes, no approval, no merge, no publication and no deployment. **STAGING ONLY.**
