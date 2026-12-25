from review434 import *
from itertools import product
assert not (here/'events.jsonl').exists()
assert read(here/'ballots.json')==['Review','Revision']
rows=[grade(n,m) for n in cfg for m in modes]
assert len(rows)==36 and all(r['eligible'] for r in rows)
d={}
for page,prefix,arm in [('Review','','control'),('Revision','old-','prior')]:
 records=json.JSONDecoder().raw_decode(get(here/(page+'.html')).split('const records=',1)[1])[0]
 assert len(records)==4
 checks=read(here/(prefix+'revision-checks.json'))
 assert sorted(map(tuple,checks))==sorted(product([390,1280],range(4),'AB'))
 pics=0
 for row in records:
  key=row['id'].removeprefix('undo434-')
  for i,v in enumerate([arm,'nudge']):
   f=out/(key+'-'+v+'.html')
   assert render434.app(f)==row['apps'][i]
   batch=pair(f)
   assert len(batch)==len(row['samples'][i])==48
   for k,(img,label) in batch.items():
    assert label==row['tests'][i][k]
    assert base64.b64decode(row['samples'][i][k])==img.read_bytes()
    pics+=1
 d[page]=dict(sha=sha((here/(page+'.html')).read_bytes()),screens=16,images=2*pics)
print(d)
(here/'verified.json').write_text(json.dumps(d,indent=2))
