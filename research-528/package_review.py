from pathlib import Path
import hashlib,zipfile
src=Path('../research-526/UX-Instinct-v2.18.38-candidate.zip')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='514ba0e74baf1cb96ac8877615fe6873020d8dd9fd3bfc8d46eeb5fa4761adc5'
dest=Path('UX-Instinct-v2.18.39-candidate.zip')
with zipfile.ZipFile(src) as a,zipfile.ZipFile(dest,'w') as z:
 for k in a.namelist():
  v=a.read(k)
  if k=='ux-instinct/references/visual-review.md':v+=b'\n'+Path('guidance.md').read_bytes()
  elif k in ['README.md','INSTALL.md']:v=v.replace(b'2.18.38 candidate',b'2.18.39 candidate').replace(b'## Narrow screens',b'## Visual review\n\nThe optional reference includes label contrast, layout breakpoints and preserving emphasis. The automatic prompt remains unchanged.\n\n## Narrow screens',1)
  z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(src) as a,zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 assert sorted(k for k in a.namelist() if a.read(k)!=z.read(k))==['INSTALL.md','README.md','ux-instinct/references/visual-review.md']
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
