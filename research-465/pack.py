from pathlib import Path
import hashlib,zipfile
prev=Path('../research-461')
archive=next(prev.glob('UX-*.zip'))
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='11bd23c6c1e2280f4ee90395cda7e116bf025f249cd0ee244f87b9c3fe8c6eca'
with zipfile.ZipFile(archive) as z:data={k:z.read(k) for k in z.namelist()}
src=prev/'candidate/route.py'
s=src.read_text(encoding='utf8')
anchor=' return cue'+chr(10)+chr(10)+'def compose_guidance(msg,inline=False,script=None):'
assert s.count(anchor)==1
s=s.replace(anchor,Path('checks.py').read_text(encoding='utf8')+chr(10)+anchor)
s=s.replace('Resize mid-drag. Hold still','Resize mid-drag, then test page scroll separately. Hold still').replace('Resize mid-drag. Move 1 px. No jump.','Resize/scroll. Move 1 px. No jump.')
Path('candidate/library.json').write_bytes(data['package/library.json'])
Path('candidate/route.py').write_text(s,encoding='utf8')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 assert data[k].decode()==src.read_text(encoding='utf8')
 data[k]=s.encode()
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.18.21 candidate',b'2.18.22 candidate')
data['ux-instinct/references/commands.md']+=b'\n\n'+Path('changes.md').read_bytes()
assert 'test_scroll.py' not in data
data['test_scroll.py']=Path('test_scroll.py').read_bytes()
dest=Path('UX-Instinct-v2.18.22-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())







