from pathlib import Path
import hashlib,zipfile
prev=Path('../research-431')
archive=next(prev.glob('UX-*.zip'))
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='7a320858c4778bcf513fcc9bee39d544ecbc9ca9c91f8672c1a54baa617aa466'
with zipfile.ZipFile(archive) as z:data={k:z.read(k) for k in z.namelist()}
src=prev/'candidate/route.py'
s=src.read_text(encoding='utf8')
old=' Across tabs sync by project, field and part key. Undo one edit without reverting another. Reopen both.'
new=' Sync tabs by project, field and part key. Local Undo only. Preserve remote edits or stop. Reopen both.'
assert len(old)==len(new) and s.count(old)==1
s=s.replace(old,new)
Path('candidate/route.py').write_text(s,encoding='utf8')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 assert data[k].decode()==src.read_text(encoding='utf8')
 data[k]=s.encode()
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.18.13 candidate',b'2.18.14 candidate')
data['ux-instinct/references/commands.md']+=b'\n\n'+Path('changes.md').read_bytes()

data['test_ownership.py']=Path('test_ownership.py').read_bytes()
dest=Path('UX-Instinct-v2.18.14-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())




