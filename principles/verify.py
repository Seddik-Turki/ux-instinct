from pathlib import Path as P
import json,runpy,re,zipfile
old=P('../instinct2/release')
new=P('release')
a,b=[runpy.run_path(str(d/'package/route.py'))['select'] for d in (old,new)]
prompts=json.loads((old/'requests.json').read_text())
cases=dict(re.findall(r'## (\w+)\s+~~~\n(.*?)\n~~~',P('../instinct2/briefs.md').read_text(encoding='utf8'),re.S))
print(len(prompts),len(cases))
for group in [prompts,cases]:
 for key,q in group.items():
  prior=a(q)[0]
  ids,body=b(q)
  if ids!=prior:print(key,prior,ids)
  assert set(prior)<=set(ids) and len(ids)<=4 and len(body)<=1450
files={p.relative_to(new).as_posix():p for p in new.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc'}
path='UX-Instinct-v2.2-candidate.zip'
with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
 for name,p in files.items():z.write(p,name)
with zipfile.ZipFile(path) as z:
 assert z.testzip() is None and set(z.namelist())==set(files)
 for name,p in files.items():assert z.read(name)==p.read_bytes()
 print(len(files),'verified')
