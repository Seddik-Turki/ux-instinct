from pathlib import Path
import hashlib,zipfile
sha=lambda b:hashlib.sha256(b).hexdigest()
src=Path('../research-503/UX-Instinct-v2.18.31-candidate.zip')
assert sha(src.read_bytes())=='5b7d69f2c1692a5d45bd5b19c468590bd72cc62f4df36cfe09c7540f3babed05'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[k].decode()
 pos=s.index('\n return cue',s.index("     history=' When clearing a confirmed send"))
 hint=""" 
 if inline and cue and 'Keep drafts per room' in cue:
  visual=' Compare the same phone view before and after typing several lines. Keep messages readable and the main action prominent. Reuse controls for shortcuts.'
  if len(cue+visual)<=LIMIT:cue+=visual"""
 data[k]=(s[:pos]+hint.rstrip()+s[pos:]).encode()
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.18.31 candidate',b'2.18.32 candidate')
k='ux-instinct/SKILL.md'
s=data[k].decode()
assert s.count('## Interaction pass')==1
data[k]=s.replace('## Interaction pass','If a change affects the resting layout or obscures content, consult the relevant [visual review checks](references/visual-review.md). Keep controls accessible. A keyboard shortcut can use the same action as its button.\n\n## Interaction pass').encode()
data['ux-instinct/references/visual-review.md']=Path('../research-507/sources.md').read_bytes()
data['test_visual.py']=Path('test_visual.py').read_bytes()
for preview in [True,False]:
 dest=Path('UX-Instinct-v2.18.32-'+('preview' if preview else 'candidate')+'.zip')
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
