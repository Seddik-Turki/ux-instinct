from review449 import *
from itertools import product
assert not (here/'events.jsonl').exists()
assert read(here/'ballots.json')==['Review','Revision']
rows=[grade(n,m) for n in cfg for m in modes if not (m=='chat' and cfg[n].get('blockedChat'))]
failures=read(here/'failures.json')
assert set(cfg).isdisjoint(failures) and len(cfg)+len(failures)==12
assert len(rows)==3*len(cfg)-sum(bool(c.get("blockedChat")) for c in cfg.values()) and all(rows)
for n,err in failures.items():
 assert all(v['errors']==[err] for v in read(here/'survey'/(n+'.json')).values())
d={}
for page,prefix,arm in [('Review','','control'),('Revision','old-','prior')]:
 records=json.JSONDecoder().raw_decode(get(here/(page+'.html')).split('const records=',1)[1])[0]
 assert len(records)==4
 checks=read(here/(prefix+'revision-checks.json'))
 assert sorted(map(tuple,checks))==sorted(product([390,1280],range(4),'AB'))
 pics=0
 for row in records:
  key=row['id'].removeprefix('undo449-')
  for i,v in enumerate([arm,'nudge']):
   f=out/(key+'-'+v+'.html')
   assert render449.app(f)==row['apps'][i]
   batch=gallery_pair(f,page)
   assert len(batch)==len(row['samples'][i])==(171 if page=="Revision" else 140)
   for k,(img,label) in batch.items():
    assert label==row['tests'][i][k]
    assert base64.b64decode(row['samples'][i][k])==(img.read_bytes() if img else b""" """.strip())
    pics+=int(img is not None)
 d[page]=dict(sha=sha((here/(page+'.html')).read_bytes()),screens=16,images=2*pics)
print(d)
(here/'verified.json').write_text(json.dumps(d,indent=2))

