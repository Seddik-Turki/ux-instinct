from pathlib import Path
import hashlib,zipfile
prev=Path('../research-426')
archive=next(prev.glob('UX-*.zip'))
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='82bce0d60994a33dd00c44c88659dd957231e11df74b754d31a65d53f084cb23'
with zipfile.ZipFile(archive) as z:data={k:z.read(k) for k in z.namelist()}
src=prev/'candidate/route.py'
s=src.read_text(encoding='utf8')
pos=s.index('def angular_checks(')
s=s[:pos]+Path('tabs.py.txt').read_text(encoding='utf8')+'\n'+s[pos:]
p=s.index('   if len(cue)<=LIMIT:return cue',s.index('if scene_text_restore(msg)'))
s=s[:p]+"   if len(cue)<=LIMIT:return independent_edits(msg,cue)\n"+s[p+len('   if len(cue)<=LIMIT:return cue\n'):]
Path('candidate/route.py').write_text(s,encoding='utf8')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 assert data[k].decode()==src.read_text(encoding='utf8')
 data[k]=s.encode()
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.18.12 candidate',b'2.18.13 candidate')
data['ux-instinct/references/commands.md']+=b'\n\n'+Path('tabs.md').read_bytes()
data['ux-instinct/SKILL.md']=data['ux-instinct/SKILL.md'].replace(b'[fine rotation,',b'[two-tab edits, fine rotation,')
data['test_tabs.py']=Path('test_tabs.py').read_bytes()
dest=Path('UX-Instinct-v2.18.13-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())



