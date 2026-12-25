from comparison import *
from itertools import product
assert not (lab/'events.jsonl').exists()
assert read(lab/'ballots.json')==['Review','Revision']
d={}
for page,prefix,arm in [('Review','','control'),('Revision','old-','prior')]:
 records=json.JSONDecoder().raw_decode(get(lab/(page+'.html')).split('const records=',1)[1])[0]
 assert len(records)==4
 checks=read(lab/(prefix+'revision-checks.json'))
 assert sorted(map(tuple,checks))==sorted(product([390,1280],range(4),'AB'))
 pics=0
 for row in records:
  key=row['id'].removeprefix('undo462-')
  for i,v in enumerate([arm,'nudge']):
   f=out/(key+'-'+v+'.html')
   assert render449.app(f)==row['apps'][i]
   batch=gallery_pair(f,page)
   assert len(batch)==len(row['samples'][i])==62
   for k,(img,label) in batch.items():
    assert label==row['tests'][i][k]
    assert base64.b64decode(row['samples'][i][k])==(img.read_bytes() if img else b'')
    pics+=int(img is not None)
 d[page]=dict(sha=sha((lab/(page+'.html')).read_bytes()),screens=16,images=pics)
print(d)
(lab/'verified.json').write_text(json.dumps(d,indent=2))






