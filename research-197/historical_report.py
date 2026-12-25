from pathlib import Path
import json,hashlib,csv
root=Path('../research-195/outputs')
rows=[]
for f in sorted(root.glob('*.html')):
 for mode in ['chatkeys','prosekeys','chatbrowser','prosebrowser']:
  r=json.loads(Path('historical',f.stem+'.'+mode).read_text())
  assert r['source']==hashlib.sha256(f.read_bytes()).hexdigest() and not r.get('issue') and not r['errors'],(f,mode,r.get('issue'))
  rows.append(dict(name=f.stem,arm=f.stem.split('-')[-1],mode=mode,**{k:r[k] for k in ['pass','wrong','both','home','other','focus']}))
assert len(rows)==48
with open('return-history.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0])
 w.writeheader()
 w.writerows(rows)
for name in sorted(set(x['name'] for x in rows)):
 print(name, ''.join('+' if x['pass'] else '!' if x['wrong'] else '-' if x['both'] else 'x' for x in rows if x['name']==name))
