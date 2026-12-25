from pathlib import Path
import json,csv,hashlib,zipfile
data=[]
for key in ['astra','sol','rollback']:
 f=Path('rollback.html') if key=='rollback' else Path(f'../research-67/revision/stage-{key}-guided.html')
 for mode in ['escape','loss','cancel','blur','commit']:
  for width in (390,1280):
   row=json.loads(Path(f'{key}-{mode}-{width}.json').read_text())
   assert row['sha']==hashlib.sha256(f.read_bytes()).hexdigest()
   assert (row['key'],row['mode'],row['width'])==(key,mode,width)
   if mode=='loss':assert row['loss'] and row['captured']
   data.append(row)
Path('traces.json').write_text(json.dumps(data,indent=1))
for r in data:r.pop('frames')
with open('checks.csv','w',newline='') as c:
 w=csv.DictWriter(c,fieldnames=data[0]);w.writeheader();w.writerows(data)
for k in ['sol','astra','rollback']:
 print(k,[(a,sum(r[a] for r in data if r['key']==k)) for a in ['stopped','pose','redo','undo','others']])
with zipfile.ZipFile('Block-74.zip','w',zipfile.ZIP_DEFLATED) as z:
 for name in ['Review.html','README.md','checks.csv','traces.json','protocol.md','candidate.md','patch.py','probe.py','gallery.py','qa.py','bundle.py']:z.write(name)
with zipfile.ZipFile('Block-74.zip') as z:assert z.testzip() is None and all(Path(k).read_bytes()==z.read(k) for k in z.namelist())
