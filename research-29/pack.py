from pathlib import Path
import json,hashlib,zipfile,tempfile,re
from validate import test,sync_playwright
from report_check import test_report
root=Path(__file__).resolve().parent
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
for name,digest in json.loads((root/'freeze.json').read_text())['files'].items():assert sha(root/name)==digest
pairs=[p for p in (root/'pilot').glob('*-control.html') if p.with_name(p.name.replace('control.html','skill.html')).exists()]
files=['audit.json','fullscreen.json','Review.html','Results.html','protocol.md','conventions.md','supplement.md','README.md','matrix.csv','drift.json','briefs.json','UX-Instinct-v2.10.6.zip','freeze.json','checked.json','cost.json']
for f in sorted((root/'pilot').glob('*.html')):
 if f.stem.endswith('-skill') and not f.with_name(f.name.replace('skill.html','control.html')).exists():continue
 meta=json.loads(f.with_suffix('.json').read_text())
 assert meta['output']==sha(f)
 for width in (390,1280):
  files.append('pilot/'+f.stem+str(width)+'.png')
 files.append('pilot/'+f.stem+'.json')
 if meta['arm']!='draft':
  app=f.stem.split('-')[0]
  for suffix in ['checks','supplement']+(['overlap'] if app=='folio' else []):
   name=f.stem+'-'+suffix+'.json'
   assert len(json.loads((root/name).read_text()))==2,name
   files.append(name)
assert len([n for n in files if n.endswith('.png')])==6+4*len(pairs)
target=root/'UX-Instinct-Round-29.zip'
with tempfile.TemporaryDirectory() as tmp:
 d=Path(tmp)
 with zipfile.ZipFile(d/target.name,'w',compression=8) as z:
  for name in files:
   if name.endswith(('.md','.json','.html','.csv')):
    assert not re.search(rb'[A-Z]:[\\/]+Users|/home/|/Users/',(root/name).read_bytes(),re.I),name
   z.write(root/name,name)
 with zipfile.ZipFile(d/target.name) as z:
  assert not z.testzip()
  z.extractall(d)
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for w in [390,1280]:
   assert len(test(b,w,(d/'Review.html').as_uri()))==len(pairs)
   assert test_report(b,d,w)==len(pairs)
   print('verified',w,flush=True)
  b.close()
 target.write_bytes((d/target.name).read_bytes())
print(len(files),target.stat().st_size,sha(target))

