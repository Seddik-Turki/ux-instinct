from pathlib import Path
import hashlib,zipfile
sha=lambda b:hashlib.sha256(b).hexdigest()
src=Path('../research-503/UX-Instinct-v2.18.31-candidate.zip')
assert sha(src.read_bytes())=='5b7d69f2c1692a5d45bd5b19c468590bd72cc62f4df36cfe09c7540f3babed05'
dest=Path('UX-Instinct-v2.18.31-preview.zip')
with zipfile.ZipFile(src) as z:
 data={k:z.read(k) for k in z.namelist() if k.startswith(('package/','ux-instinct/')) or k in ('install.py','SOURCES.md')}
assert all(not k.endswith('.pyc') for k in data)
for k in ('route.py','library.json'):assert data['package/'+k]==data['ux-instinct/scripts/'+k]
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(dict(data,**{'README.md':Path('README.md').read_bytes()}).items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 for k,v in data.items():assert z.read(k)==v
print(sha(dest.read_bytes()),len(data)+1,dest.stat().st_size)

