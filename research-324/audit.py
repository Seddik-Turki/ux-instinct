from pathlib import Path
import json,csv
rows=[]
for f in sorted(Path('.').glob('show*.json')):
 d=json.loads(f.read_text())
 assert not d.get('issue') and not d['errors'],(f,d.get('issue'),d['errors'])
 if f.name.endswith('.tab.json'):
  assert d['separate']
  trials=d['steps']
  assert [x['width'] for x in trials]==[1280,390,1280]
  mode='tab'
 else:
  trials=[d['first'],d['again']]
  assert d['start']==trials[0]['before'] and trials[0]['returned']==trials[1]['before']
  mode='fullscreen'
 for i,s in enumerate(trials):
  a=s['before']
  b=s['after'] if mode=='tab' else s['moved']
  moved=[j for j in range(3) if a[j]!=b[j]]
  ok=s['picked']==a and moved==[1] and s.get('returned',b)==b
  assert s['ok']==ok,(f,i)
  rows.append(dict(name=d['name'],mode=mode,width=s.get('width',d.get('width')),step=i+1,ok=ok))
for mode in ['fullscreen','tab']:
 t=[x for x in rows if x['mode']==mode]
 print(mode,len(t),sum(x['ok'] for x in t))
assert len(rows)==56
with open('checks.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=list(rows[0]))
 w.writeheader()
 w.writerows(rows)
