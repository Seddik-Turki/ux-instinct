from pathlib import Path
import zipfile,hashlib
prev=next(Path('../research-468').glob('UX-*.zip'))
digest=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert digest(prev)=='aa4606396a9e58117d40d58873a5098124f2560b5463bb47c2a9bc868403399f'
with zipfile.ZipFile(prev) as z:old={k:z.read(k) for k in z.namelist()}
data=old.copy()
for k in ['README.md','INSTALL.md']:
 data[k]=old[k].replace(b'2.18.23 candidate',b'2.18.24 candidate')
k='ux-instinct/references/commands.md'
a=b'Keep this behind the existing UI.'
assert data[k].count(a)==1
data[k]=data[k].replace(a,a+b'\n\n'+Path('changes.md').read_bytes().strip())
k='ux-instinct/references/continuity.md'
a=b'Repeat with the second tab idle. Skip clean fields on pagehide'
assert data[k].count(a)==1
data[k]=data[k].replace(a,b'Repeat with the second tab idle. Reverse the close order and check both fields again. If the surviving edit changes, inspect writes from the last tab to close. Skip clean fields on pagehide')
dest=Path('UX-Instinct-v2.18.24-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 changed={k for k in z.namelist() if z.read(k)!=old[k]}
 print(changed)
 assert changed=={'README.md','INSTALL.md','ux-instinct/references/commands.md','ux-instinct/references/continuity.md'}
 z.extractall('release')
print(digest(dest))
