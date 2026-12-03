import json, pathlib
ROOT=pathlib.Path(__file__).resolve().parents[2]
def audit():
 p=json.loads((ROOT/'draft/CEFR-1000-EVIDENCE-2026-12-03-C1-COMMON-WORD-EXACT-SENSE-TRIAGE.json').read_text(encoding='utf-8'))
 s=json.loads((ROOT/'draft/CEFR-1000-PROVISIONAL-SHORTLIST.json').read_text(encoding='utf-8'))
 t=json.loads((ROOT/'draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json').read_text(encoding='utf-8'))
 assert p['status']=='AUTHOR_SIDE_RESEARCH_LEADS_ONLY_NOT_INDEPENDENT_VERIFICATION'
 assert p['frozen_inputs']['shortlist_blob_sha']=='475e68ae17ab97bd937e73e5ce4794e0dcd76551'
 assert p['frozen_inputs']['review_tasks_blob_sha']=='b69eb17ce4bef363c774024439c2e2f928e68500'
 assert len(p['records'])==4
 se={x['word']:x for x in s['entries']}; te={x['task_id']:x for x in t['tasks']}
 for r in p['records']:
  assert se[r['headword']]['level']=='C1' and se[r['headword']]['editorial_hold'] is True and se[r['headword']]['release_approved'] is False
  q=te[r['task_id']]; assert q['approval'] is False and q['review_status']=='PENDING_INDEPENDENT_REVIEW' and q['reviewer_identity'] is None
  assert all(x['independent_review'] is False for x in r['source_observations'])
 assert p['counts']['independent_approvals']==0
 print('PASS: four source records remain bound to frozen C1 shortlist and pending review tasks; no approval promotion.')
if __name__=='__main__': audit()
