from pathlib import Path
import csv,json,hashlib,statistics
read=lambda f:json.loads(f.read_text())
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
folder=lambda n:Path('../research-'+str(n))
assert read(folder(270)/'freeze.json')['prompts']==read(folder(275)/'freeze.json')['prompts']
rows=[]
for rev,arm in [(270,'control'),(270,'nudge'),(275,'nudge')]:
 lab=folder(rev)
 for item in csv.DictReader((lab/'summary.csv').open()):
  if item['arm']!=arm:continue
  name=item['name']
  f=lab/'outputs'/(name+'.html')
  if arm=='control':assert sha(f)==sha(folder(275)/'outputs'/f.name)
  meta=read(f.with_suffix('.json'))
  assert sha(f)==meta['output']
  r=read(Path(str(rev),name+'.json'))
  h=read(Path(str(rev),name+'.hold'))
  assert h['source']==r['source']==meta['output'] and r['valid'] and not r['errors'] and not h['errors']
  assert r['returned']==r['saved'] if r['ok'] else True
  assert meta['hint']==((lab/'revised.txt').read_text().strip() if arm=='nudge' else '')
  row=dict(version=rev if arm=='nudge' else 0,model=meta['model'],run=name[4],hash=sha(f))
  row.update({k:int(v) for k,v in item.items() if k not in ['name','arm']})
  row.update(hold=int(h['ok']),persistent=int(r['persistent']),recover=int(r['ok']),unfinished=int(r['leak']))
  rows.append(row)
assert len(rows)==len({r['hash'] for r in rows})==12
with open('paired.csv','w',newline='') as fp:
 w=csv.DictWriter(fp,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
for k in list(rows[0])[4:]:
 print(k,*[sum(r[k] for r in rows if r['version']==v) for v in (0,270,275)])
