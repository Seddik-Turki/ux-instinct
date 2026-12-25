from pathlib import Path
import hashlib,zipfile
prev=Path('../research-465')
archive=next(prev.glob('UX-*.zip'))
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='7fa1fc0dd2e7fe5676db240147c457672447ee2053ff73f5f5a8424fcb41e6ac'
with zipfile.ZipFile(archive) as z:data={k:z.read(k) for k in z.namelist()}
src=prev/'candidate/route.py'
s=src.read_text(encoding='utf8')
anchor=' return cue'+chr(10)+chr(10)+'def compose_guidance(msg,inline=False,script=None):'
assert s.count(anchor)==1
s=s.replace(anchor,Path('checks.py').read_text(encoding='utf8')+chr(10)+anchor)
Path('candidate/library.json').write_bytes(data['package/library.json'])
Path('candidate/route.py').write_text(s,encoding='utf8')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 assert data[k].decode()==src.read_text(encoding='utf8')
 data[k]=s.encode()
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.18.22 candidate',b'2.18.23 candidate')
data['ux-instinct/references/commands.md']+=b'\n\n'+Path('changes.md').read_bytes()
assert 'test_modifier.py' not in data
data['test_modifier.py']=Path('test_modifier.py').read_bytes()
dest=Path('UX-Instinct-v2.18.23-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())








