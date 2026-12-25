from pathlib import Path
import json,subprocess,sys,zipfile,hashlib
assert not Path('freeze.json').exists()
base=Path('../research-504')
for k in ('study.py','host.py','launch.py'):
 s=(base/k).read_text(encoding='utf8')
 if k=='launch.py':s=s.replace('[504]','[509]')
 if k=='host.py':s=s.replace('research-503/UX-Instinct-v2.18.31','research-508/UX-Instinct-v2.18.32').replace('5b7d69f2c1692a5d45bd5b19c468590bd72cc62f4df36cfe09c7540f3babed05','83a5383eb8bb83bf1d58f25a3be9356c3f2989e0bf664588b4ef3e3e801fbcc9')
 Path(k).write_text(s,encoding='utf8')
for i,v,dest,file in [(503,31,'prior','prior'),(508,32,'fix','revised')]:
 p=Path(dest);p.mkdir(exist_ok=True)
 with zipfile.ZipFile(f'../research-{i}/UX-Instinct-v2.18.{v}-candidate.zip') as z:
  for k in ['route.py','library.json']:(p/k).write_bytes(z.read('package/'+k))
 raw=subprocess.check_output([sys.executable,str(p/'route.py'),'hook-inline'],input=json.dumps(dict(prompt=Path('brief.txt').read_text().strip())),encoding='utf8')
 hint=json.loads(raw)['hookSpecificOutput']['additionalContext']
 Path(file+'.txt').write_text(hint,encoding='utf8')
a,b=[Path(k+'.txt').read_text(encoding='utf8') for k in ('prior','revised')]
assert b.startswith(a) and b[len(a):].startswith(' Compare the same phone view') and len(b)<=1450
from study import sign
manifest=sign()
Path('freeze.json').write_text(json.dumps(manifest,indent=2))
print(len(manifest['plan']),len(a),len(b),len(list(Path('outputs').glob('*'))))
