from pathlib import Path
import hashlib,zipfile
base=Path('../research-340')
src=next(base.glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='7a29417136df814efb90de663e94afd69563c1691eea9fc116b97ead1d2da435'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.83 candidate',b'2.17.84 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[k].decode()
 a='def _guidance(msg,inline=False,script=None):'
 assert s.count(a)==1
 s=s.replace(a,Path('rotation.py.txt').read_text(encoding='utf8')+a)
 a="  if scene and 'manipulation' in matched and matched & {'chat','outbox'}"
 assert s.count(a)==1
 s=s.replace(a,"  if scene and angular_edit(' '.join(msg.lower().split())):\n   cue=angular_checks(matched,detail)\n   if len(cue)<=LIMIT:return cue\n"+a)
 data[k]=s.encode()
data['test_rotation.py']=Path('rotation.tests').read_bytes()
for f in base.glob('*.py'):
 if f.name not in ['generate.py','build.py']:
  Path(f.name).write_text(f.read_text(encoding='utf8').replace('340','342').replace('339','340'),encoding='utf8')
dest=Path('UX-Instinct-v2.17.84-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
