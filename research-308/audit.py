from pathlib import Path
import json,csv,hashlib
source=Path('../research-303/outputs')
rows=[]
for lab,n in [('.',32),('cancel',16),('after_send',8)]:
 files=sorted(Path(lab).glob('show*.json'))
 assert len(files)==n
 for p in files:
  x=json.loads(p.read_text())
  assert x['source']==hashlib.sha256((source/(x['name']+'.html')).read_bytes()).hexdigest()
  assert not x.get('issue') and not x.get('errors')
  if lab=='cancel':assert x['setup']
  if lab=='.' and not x['choice']:assert x.get('excluded') and x['name'].endswith('control')
  rows.append(dict(test=lab,name=x['name'],field=x.get('k','chat'),variant=x.get('variant',x.get('mode','cancel')),eligible=x.get('choice',True),ok=x.get('ok',x.get('both',False) and x.get('preferred',False)),immediate=x.get('committed',{}).get('b'),reopen=x.get('final',{}).get('b'),otherInComposer=x.get('otherInComposer'),revived=x.get('revived')))
for lab in ['.','cancel','after_send']:
 for arm in ['control','nudge']:
  g=[r for r in rows if r['test']==lab and r['name'].endswith(arm) and r['eligible']]
  print(lab,arm,len(g),sum(x['ok'] for x in g))
with open('results.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
