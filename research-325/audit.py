from pathlib import Path
import json,hashlib,csv
read=lambda f:json.loads(Path(f).read_text())
rows=[]
for f in sorted(Path('.').glob('show*.json')):
 d=read(f)
 assert d['source']==hashlib.sha256((Path('../research-325/outputs')/(d['name']+'.html')).read_bytes()).hexdigest()
 assert not d.get('issue') and not d['errors']
 assert d['first'].startswith('Lime 618 ')
 rows.append(dict(name=d['name'],field=d['field'],arm=d['name'].split('-')[-1],shared=d['shared'],accepted=d.get('accepted'),visible=d.get('visible'),stable=d.get('stable'),durable=d.get('durable'),ok=d.get('ok',False)))
assert len(rows)==24
for arm in ['control','nudge']:
 for k in ['chat','note','saved']:
  g=[r for r in rows if r['arm']==arm and r['field']==k]
  print(arm,k,len(g),sum(r['shared'] for r in g),sum(r['ok'] for r in g))
for w in [390,1280]:
 for kind in ['','Note']:
  d=read('live'+kind+str(w)+'.json')
  assert len(d)==len(set(x['name'] for x in d))==8
  for x in d:
   ref=read(x['name']+('.note.json' if kind else '.chat.json'))
   if x.get('blurred'):
    assert kind=='Note' and x['name'] in ['show1-astra-nudge','show2-astra-nudge']
    other=read('outputs/'+x['name']+'.blurred')
    assert other['source']==ref['source'] and other['blurred'] and not other['errors']
    ref=other
   assert x['shared']==ref['shared']
   if x['shared']:
    for key in ['return','undo','redo']:assert x[key]==ref[key]
with open('results.csv','w',newline='') as h:
 writer=csv.DictWriter(h,fieldnames=rows[0]);writer.writeheader();writer.writerows(rows)
