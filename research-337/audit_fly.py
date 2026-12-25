from pathlib import Path
import csv,statistics,json,hashlib
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
def check(n,arm):
 root=Path('../research-'+str(n))
 rows=[r for r in csv.DictReader((root/'measures.csv').open()) if r['build'].endswith(arm)]
 assert len(rows)==4
 frozen=json.loads((root/'freeze.json').read_text())
 for k,v in frozen['files'].items():assert sha(root/k)==v
 for r in rows:
  f=root/'outputs'/(r['build']+'.html')
  d=json.loads(f.with_suffix('.json').read_text())
  assert d['output']==sha(f) and d['arm']==arm and d['prompt']==frozen['prompts'][d['app']]
  assert d['hint']==('' if arm=='control' else (root/'revised.txt').read_text(encoding='utf8'))
  if n==337 and arm=='control':assert sha(f)==sha(Path('../research-335/outputs')/f.name)
  for ext in ['.same','.resize','.pick','.cancel','.trial','.offline']:
   x=json.loads(f.with_suffix(ext).read_text())
   assert x['source']==sha(f) and not x.get('issue') and not x['errors']
   if ext in ['.same','.resize']:assert x['turned'] and x['moved']
   if ext=='.cancel':assert x['moved']
 print(n,arm,{k:sum(r[k]=='True' for r in rows) for k in rows[0] if rows[0][k] in ['True','False']},[r['resize'] for r in rows],statistics.mean(int(r['output']) for r in rows))
for n in [335,337]:
 for arm in ['control','nudge']:check(n,arm)

