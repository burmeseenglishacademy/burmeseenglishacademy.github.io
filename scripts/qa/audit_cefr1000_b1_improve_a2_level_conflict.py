import json, pathlib
ROOT=pathlib.Path(__file__).resolve().parents[2]
def audit():
 p=json.loads((ROOT/'draft/CEFR-1000-EVIDENCE-2026-12-03-B1-IMPROVE-A2-LEVEL-CONFLICT-TRIAGE.json').read_text(encoding='utf-8'))
 s=json.loads((ROOT/'draft/CEFR-1000-PROVISIONAL-SHORTLIST.json').read_text(encoding='utf-8'))
 t=json.loads((ROOT/'draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json').read_text(encoding='utf-8'))
 assert p['status']=='AUTHOR_SIDE_RESEARCH_LEADS_ONLY_NOT_INDEPENDENT_VERIFICATION'
 assert p['frozen_inputs']['shortlist_blob_sha']=='475e68ae17ab97bd937e73e5ce4794e0dcd76551'
 assert p['frozen_inputs']['review_tasks_blob_sha']=='b69eb17ce4bef363c774024439c2e2f928e68500'
 assert len(p['records'])==1 and p['counts']['independent_approvals']==0
 r=p['records'][0]; e=next(x for x in s['entries'] if x['word']=='improve' and x['level']=='B1' and x['part_of_speech']=='verb')
 q=next(x for x in t['tasks'] if x['task_id']=='CEFR1000-B1-0536')
 assert r['task_id']==q['task_id'] and r['shortlist_snapshot']['english_definition']==e['english_definition']
 assert e['editorial_hold'] is True and e['release_approved'] is False
 assert q['review_status']=='PENDING_INDEPENDENT_REVIEW' and q['approval'] is False and q['reviewer_identity'] is None
 assert {x['cefr_label'] for x in r['source_observations'] if x['publisher']=='Cambridge Dictionary' or x['publisher']=="Cambridge Learner's Dictionary"}=={'A2'}
 assert all(x['independent_review'] is False for x in r['source_observations'])
 assert r['no_claims']['wordnet_mapping'] is False and r['no_claims']['named_entity_screening_complete'] is False
 print('PASS: B1 improve packet bound to frozen inputs; A2 source conflict retained; all holds and pending review preserved.')
if __name__=='__main__': audit()
