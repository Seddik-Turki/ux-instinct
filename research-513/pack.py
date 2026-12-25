from pathlib import Path
import hashlib,zipfile
sha=lambda b:hashlib.sha256(b).hexdigest()
src=Path('../research-508/UX-Instinct-v2.18.32-candidate.zip')
assert sha(src.read_bytes())=='83a5383eb8bb83bf1d58f25a3be9356c3f2989e0bf664588b4ef3e3e801fbcc9'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[k].decode()
 old='Compare the same phone view before and after typing several lines. Keep messages readable and the main action prominent. Reuse controls for shortcuts.'
 assert s.count(old)==1
 s=s.replace(old,'Compare the same phone view after typing several lines and reducing height. Keep messages, caret and Send visible. Reuse controls for shortcuts.')
 pos=s.index('\n return cue',s.index('Compare the same phone view'))
 s=s[:pos]+Path('hint.txt').read_text().rstrip()+s[pos:]
 data[k]=s.encode()
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.18.32 candidate',b'2.18.33 candidate')
k='ux-instinct/references/visual-review.md'
data[k]=data[k].replace(b'# Visual review evidence',b'# Visual review evidence\n\n'+Path('checks.md').read_bytes())
data['test_sight.py']=Path('test_sight.py').read_bytes()
for preview in [True,False]:
 dest=Path('UX-Instinct-v2.18.33-'+('preview' if preview else 'candidate')+'.zip')
 with zipfile.ZipFile(dest,'w') as z:
  for k,v in sorted(data.items()):
   if preview:
    if k=='README.md':v=Path('README.md').read_bytes()
    elif not (k.startswith(('package/','ux-instinct/')) or k in ['install.py','SOURCES.md']):continue
   z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
 with zipfile.ZipFile(dest) as z:
  assert not z.testzip()
  if not preview:z.extractall('release')
 print(dest,sha(dest.read_bytes()))
