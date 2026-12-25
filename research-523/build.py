import hashlib,zipfile
from pathlib import Path
src=Path('../research-522/UX-Instinct-v2.18.35-candidate.zip')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='df0216e6417168e965cbda75bc6f67714f0bb787a71dd37986d37df612db8bea'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ('README.md','INSTALL.md'):data[k]=data[k].replace(b'2.18.35 candidate',b'2.18.36 candidate')
for k in ('README.md','INSTALL.md'):
 data[k]=data[k].replace(b'## Messaging recovery candidate',b"""## Visual review for conversations and narrow screens

This revision adds a check for blank SVG icons and floating controls that obscure other actions. For the [portable skill](ux-instinct/SKILL.md), keep the scripts and references folders beside SKILL.md. See [visual review](ux-instinct/references/visual-review.md) for optional browser checks. No script runs automatically. The separate inline router and project hook deliver the same instructions as 2.18.35. Keep any diagnostic code outside the app.

## Messaging recovery candidate""",1)
k='ux-instinct/SKILL.md'
assert b'Look for clipped controls' in data[k]
data[k]=data[k].replace(b'Look for clipped controls',b'Check icon-only buttons at phone size. Scroll past floating actions and try the controls underneath. For suspect overlaps or blank symbols, see [visual checks](references/visual-review.md). Look for clipped controls')
k='ux-instinct/references/visual-review.md'
data[k]=data[k].replace(b'# Visual review evidence',b'# Visual review evidence\n\n'+Path('visual.md').read_bytes())
data['ux-instinct/scripts/visual-probe.js']=Path('visual-probe.js').read_bytes()
dest=Path('UX-Instinct-v2.18.36-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
 with zipfile.ZipFile(src) as prior:
  print([k for k in z.namelist() if k not in prior.namelist() or prior.read(k)!=z.read(k)])
print(hashlib.sha256(dest.read_bytes()).hexdigest())

