from pathlib import Path
import csv,json,hashlib
rows=[]
for n in [226,232]:
 for file in sorted(Path(str(n)).glob('*.json')):
  r=json.loads(file.read_text())
  f=Path('../research-'+str(n)+'/outputs/'+file.stem+'.html')
  assert r['source']==hashlib.sha256(f.read_bytes()).hexdigest() and not r['errors'] and 'issue' not in r
  row=dict(study=n,build=file.stem,version='2.17.51' if n==232 else '2.17.50' if file.stem.endswith('nudge') else 'none')
  row.update({k:v for k,v in r.items() if type(v)==bool})
  for tag in ['draftStyle','messageStyle']:
   for key in ['direction','bidi','dir']:row[tag+key]=r[tag][key]
  rows.append(row)
assert len(rows)==10
with open('results.csv','w',newline='') as stream:
 w=csv.DictWriter(stream,fieldnames=rows[0])
 w.writeheader()
 w.writerows(rows)
for key in rows[0]:
 if type(rows[0][key])==bool:print(key,sum(t[key] for t in rows))
