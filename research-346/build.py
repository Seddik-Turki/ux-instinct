from pathlib import Path
import hashlib,zipfile
base=Path('../research-344')
src=next(base.glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='197ece78c9353efbc134fc12ee401705c56738ffd7c42020121122f959405b75'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.85 candidate',b'2.17.86 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[k].decode()
 import re
 a=Path('../research-344/rotation.py.txt').read_text()
 assert s.count(a)==1
 s=s.replace(a,Path('rotation.py.txt').read_text())
 data[k]=s.encode()
data['test_rotation.py']=Path('rotation.tests').read_bytes()
for f in base.glob('*.py'):
 if f.name not in ['generate.py','build.py','revise.py','prepare.py']:
  Path(f.name).write_text(f.read_text(encoding='utf8').replace('344','346').replace('342','344'),encoding='utf8')
dest=Path('UX-Instinct-v2.17.86-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
