from pathlib import Path
import zipfile,hashlib
src=next(Path('../research-228').glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='6ddf39e0cbb47da52db994929df6c046dc7b6454326e5ac0905a155a1f920373'
with zipfile.ZipFile(src) as z:data={n:z.read(n) for n in z.namelist()}
for n in ['README.md','INSTALL.md']:data[n]=data[n].replace(b'2.17.51 candidate',b'2.17.52 candidate')
for n in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[n].decode()
 at=s.index('def field_guidance(')
 s=s[:at]+Path('core.py').read_text()+'\n'+s[at:]
 mark="  candidate=body.replace('Switch mid-draft and return.'"
 assert s.count(mark)==1
 s=s.replace(mark,"""  if 'Both get one titled srcdoc iframe each per project.' in cue and 'both drafts selectable' in cue:
   compact=local_editors(cue)
   if len(compact)<=LIMIT:return compact
"""+mark)
 data[n]=s.encode()
if Path('test_pressure.py').exists():data['test_pressure.py']=Path('test_pressure.py').read_bytes()
dest='UX-Instinct-v2.17.52-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')

