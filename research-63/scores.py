from buildreview import *
import csv,collections
records=[]
for f in sorted((root/'valid').glob('*.json')):
 m=read(f)
 assert m['prompt']==read(root/'exclusions.json')['expected']
 assert hashlib.sha256(f.with_suffix('.html').read_bytes()).hexdigest()==m['output']
 results=read(f.with_suffix('.results'))
 keys=read(f.with_suffix('.keys'))
 overlap=read(f.with_suffix('.overlap'))
 checks={}
 for w in ['390','1280']:
  d=results[w]
  for r in [*d.values(),keys[w],overlap]:
   assert not r.get('errors') and not r.get('review') and not r.get('unclear'),(f,w,r)
  dr,k,dl=d['draft'],d['keyboard'],d['delivery']
  assert k['enter']==keys[w]['plain'],f
  tests=dict(rooms=dr['switch'] and dr['separate'],drafts=dr['both'],queued=dl['queued'],once=dl['once'],otherDraft=dl['draft'],newLine=k['newLine'],enter=k['enter'],composition=keys[w]['ime0'] and keys[w]['ime1'])
  for key,v in tests.items():checks[key]=checks.get(key,True) and v
 row=dict(arm=m['arm'],model=m['model'],skillReadAttempt=any(x['skill'] for x in m['traces']),checksAttempt=any(x['checks'] for x in m['traces']),commandSuccess=any(x['exit']==0 for x in m['traces']),**checks,twoTabs=overlap['both'])
 records.append(row)
 print(f.stem,[(k,v) for k,v in row.items() if k not in ['model','arm','commandSuccess','skillReadAttempt','checksAttempt'] and not v])
assert len(records)==10
with (root/'results.csv').open('w',newline='',encoding='utf8') as fd:
 wr=csv.DictWriter(fd,fieldnames=list(records[0]))
 wr.writeheader()
 wr.writerows(records)
for a in ['control','portable','guide','inline','atomic']:
 sub=[x for x in records if x['arm']==a]
 print(a,[sum(x[key] for x in sub) for key in records[0] if key not in ['arm','model']])
