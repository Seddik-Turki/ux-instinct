from pathlib import Path
import hashlib,zipfile
prev=Path('../research-440')
archive=next(prev.glob('UX-*.zip'))
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='2afa36271c3ce91c272aed5c2699b04ceb408835ec352933a35ec3e37d5c6a8e'
with zipfile.ZipFile(archive) as z:data={k:z.read(k) for k in z.namelist()}
src=prev/'candidate/route.py'
s=src.read_text(encoding='utf8')
anchor='def guidance(msg,inline=False,script=None):'
assert s.count(anchor)==1
s=s.replace(anchor,Path('camera.py').read_text(encoding='utf8')+chr(10)+anchor)
a=' cue=compose_guidance(msg,inline,script)'
assert s.count(a)==1
s=s.replace(a,a+chr(10)+' if inline and cue:cue=initial_camera(msg,cue)')
Path('candidate/route.py').write_text(s,encoding='utf8')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 assert data[k].decode()==src.read_text(encoding='utf8')
 data[k]=s.encode()
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.18.15 candidate',b'2.18.16 candidate')
data['ux-instinct/references/commands.md']+=b'\n\n'+Path('changes.md').read_bytes()
data['test_camera.py']=Path('test_camera.py').read_bytes()
dest=Path('UX-Instinct-v2.18.16-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
