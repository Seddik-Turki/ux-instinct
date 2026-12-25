from pathlib import Path
import hashlib,zipfile
path=Path('../research-524/UX-Instinct-v2.18.37-candidate.zip')
assert hashlib.sha256(path.read_bytes()).hexdigest()=='3ed22417a4012c7648499a367149cae8e068140c950355734d1e6de2393f26b3'
with zipfile.ZipFile(path) as z:files={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:
 files[k]=files[k].replace(b'2.18.37 candidate',b'2.18.38 candidate').replace(b'## Visual review for conversations',b'## Narrow screens\n\nThe portable visual checks now include clipped controls and partially visible keyboard focus. This is a separate diagnostic update. The inline prompts are unchanged from 2.18.37.\n\n## Visual review for conversations',1)
files['ux-instinct/scripts/visual-probe.js']=Path('visual-probe.js').read_bytes()
k='ux-instinct/references/visual-review.md'
files[k]=files[k].replace(b'# Visual review evidence',b'# Visual review evidence\n\n'+Path('text-checks.md').read_bytes()).replace(b'and controls whose center hits another control',b'and controls with an obstructed center, substantial ancestor clipping or focus partly outside a scrollable area').replace(b'partial coverage away from the center',b'some partial coverage away from the center and wholly offscreen elements')
dest=Path('UX-Instinct-v2.18.38-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(files.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z,zipfile.ZipFile(path) as a:
 assert not z.testzip()
 print([k for k in files if z.read(k)!=a.read(k)])
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
