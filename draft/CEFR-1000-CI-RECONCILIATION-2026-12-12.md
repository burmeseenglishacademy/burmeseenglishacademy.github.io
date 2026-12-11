# Staging CI reconciliation — 2026-12-12

Observed run 48776714342, job 149954359710 (A2 adversarial): 1627 tests, 39 failures, 5 errors. https://github.com/burmeseenglishacademy/burmeseenglishacademy.github.io/actions/runs/48776714342/job/149954359710

Job inventory: A1/A2/B1/B2 provisional structural success; C1 failure; all five adversarial jobs failure; source-bound register failure; corruption/release-refusal success; desktop/mobile Chromium and WebKit success (not physical iPhone).

Concrete repair queue from actual traceback:
- tests/test_cefr1000_b1_notice_basic.py line 4 imports missing scripts/qa/audit_cefr1000_b1_notice_basic.py. Locate original implementation in history or verify relocated module before changing import; do not skip test.
- B2 publisher conflict tests lines 107 and 246 and C1 publisher conflict test line 93 encounter KeyError packet_path in author_side_evidence_updates. Audit each record against its original packet and historical commit; reconcile schema without dropping records or silently accepting missing links.
- A1 pronoun/determiner audit line 110 rejects changed task blob. Multiple other historical packet tests expect b69eb17ce4bef363c774024439c2e2f928e68500 but observe f396e46d70259859c8ca28a4409ccea6340bc761. Retrieve both historical blobs and compare per-entry fields; preserve original pins and validate historical snapshots separately from current task integrity. Do not blindly re-pin.
- A1 common verb source dates, family source URLs and school/education source fields differ. Reconcile against actual dated evidence, preserving old observations; no fabricated dates.

Last verified inventory (prior run, not freshly recounted here): A1 200/0, A2 200/0, B1 200/0, B2 200/0, C1 200/0 written/independently approved. Total 1000/0. This report is author-side diagnostic work, not independent review. No validator repair or new test pass claimed. Audio generation/listening, physical iPhone, hosting and production gates remain unverified. Release denied; protect existing 54 lessons, IELTS bank and production audio. No production change authorised by this report.
