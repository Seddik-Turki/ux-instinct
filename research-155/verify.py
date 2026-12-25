from pathlib import Path
import json,hashlib
for version in [154,156]:
 for group in ['transfer','reserve']:
  d=json.loads(Path(f'{group}-{version}.json').read_text())
  p=Path(f'../research-{version}/release/package/route.py')
  assert hashlib.sha256(p.read_bytes()).hexdigest()==d['router']
  rows=d['rows']
  assert len(rows)==32
  for flag in [False,True]:
   subset=[x for x in rows if x['standalone']==flag]
   positive=sum(x['active'] and x['want'] for x in subset)
   negative=sum(not x['active'] and not x['want'] for x in subset)
   print(version,group,flag,positive,negative,sum(x['focus'] for x in subset))
   assert negative==8
   assert positive=={(154,'transfer'):2,(154,'reserve'):1,(156,'transfer'):8,(156,'reserve'):5}[version,group]
