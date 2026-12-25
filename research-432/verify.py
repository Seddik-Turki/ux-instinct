from aggregate import *
from itertools import product
assert len(rows)==12
assert not (root/'events.jsonl').exists()
assert read(root/'ballots.json')==['Review','Revision']
d={}
for page,prefix,arm in [('Review','','control'),('Revision','old-','prior')]:
 records=json.JSONDecoder().raw_decode(get(root/(page+'.html')).split('const records=',1)[1])[0]
 assert len(records)==4
 checks=read(root/(prefix+'revision-checks.json'))
 assert sorted(map(tuple,checks))==sorted(product([390,1280],range(4),'AB'))
 pics=0
 for row in records:
  key=row['id'].removeprefix('tabs432-')
  for i,v in enumerate([arm,'nudge']):
   f=out/(key+'-'+v+'.html')
   assert render432.app(f)==row['apps'][i]
   batch=pair(f)
   assert len(batch)==len(row['samples'][i])==57
   for k,(img,label) in batch.items():
    assert label==row['tests'][i][k]
    assert base64.b64decode(row['samples'][i][k])==(img.read_bytes() if img else b'')
    pics+=int(img is not None)
 d[page]=dict(sha=sha((root/(page+'.html')).read_bytes()),screens=16,positions=16*57,images=2*pics)
print(d)
(root/'verified.json').write_text(json.dumps(d,indent=2))
