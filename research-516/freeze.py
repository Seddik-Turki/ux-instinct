from pathlib import Path
import json,subprocess,sys,zipfile,hashlib
assert not Path('freeze.json').exists()
base=Path('../research-509')
for k in ('study.py','host.py','launch.py'):
 s=(base/k).read_text(encoding='utf8')
 if k=='launch.py':s=s.replace('[509]','[516]')
 if k=='host.py':s=s.replace('research-508/UX-Instinct-v2.18.32','research-513/UX-Instinct-v2.18.33').replace('83a5383eb8bb83bf1d58f25a3be9356c3f2989e0bf664588b4ef3e3e801fbcc9','6cc95e5d25d81bf5f98183015f226d90c6014d0d254829cd1c3e98e27954e1f9')
 Path(k).write_text(s,encoding='utf8')
for i,v,dest,file,expected in [(508,32,'prior','prior','83a5383eb8bb83bf1d58f25a3be9356c3f2989e0bf664588b4ef3e3e801fbcc9'),(513,33,'fix','revised','6cc95e5d25d81bf5f98183015f226d90c6014d0d254829cd1c3e98e27954e1f9')]:
 p=Path(dest);p.mkdir(exist_ok=True)
 src=Path(f'../research-{i}/UX-Instinct-v2.18.{v}-candidate.zip')
 assert hashlib.sha256(src.read_bytes()).hexdigest()==expected
 with zipfile.ZipFile(src) as z:
  for k in ['route.py','library.json']:(p/k).write_bytes(z.read('package/'+k))
 raw=subprocess.check_output([sys.executable,str(p/'route.py'),'hook-inline'],input=json.dumps(dict(prompt=Path('brief.txt').read_text().strip())),encoding='utf8')
 hint=json.loads(raw)['hookSpecificOutput']['additionalContext']
 Path(file+'.txt').write_text(hint,encoding='utf8')
a,b=[Path(k+'.txt').read_text(encoding='utf8') for k in ('prior','revised')]
assert a!=b and 'caret and Send visible' in b and len(b)<=1450
from study import sign
manifest=sign()
assert len(manifest['plan'])==12 and not list(Path('outputs').glob('*'))
Path('freeze.json').write_text(json.dumps(manifest,indent=2))
print(len(manifest['plan']),len(a),len(b))
