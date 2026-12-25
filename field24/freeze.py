from pathlib import Path as P
import hashlib,json,zipfile,runpy,datetime
assert not P('frozen.json').exists()
orig=runpy.run_path('../atlas-trial/release/package/route.py')
new=runpy.run_path('release/package/route.py')
for q in json.loads(P('release/requests.json').read_text(encoding='utf8')).values():
 ids,body=new['select'](q)
 assert set(orig['select'](q)[0])<=set(ids) and len(ids)<=4 and len(body)<=1450
files=[p for p in P('release').rglob('*') if p.is_file() and '__pycache__' not in p.parts]
path=P('UX-Instinct-v2.4.zip')
with zipfile.ZipFile(path,'x',zipfile.ZIP_DEFLATED) as z:
 for p in files:z.write(p,p.relative_to('release'))
with zipfile.ZipFile(path) as z:
 assert not z.testzip() and all(z.read(p.relative_to('release').as_posix())==p.read_bytes() for p in files)
hashes={p.as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in files+[path]}
P('frozen.json').write_text(json.dumps(dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),files=hashes),indent=2))
print(hashes[path.name],len(files))
