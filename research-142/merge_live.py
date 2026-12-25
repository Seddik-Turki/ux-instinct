import json
from pathlib import Path
for page in ['Review','Revision']:
 p=Path('live'+page+'.json')
 rows=json.loads(p.read_text())
 assert len(rows)==16
 if not any(r.get('issue') for r in rows):continue
 old=Path('initial'+page+'.json')
 assert not old.exists()
 old.write_bytes(p.read_bytes())
 repeated=json.loads(Path('split'+page+'.json').read_text())
 for i,r in enumerate(rows):
  if not r.get('issue'):continue
  assert r['name']=='show1-sol-nudge' and 'get_attribute' in r['issue']
  new,=[x for x in repeated if x['name']==r['name'] and x['width']==r['width']]
  assert not new.get('issue')
  rows[i]=dict(new,repeated=True)
 assert all(r['fresh'] for r in rows)
 p.write_text(json.dumps(rows))
