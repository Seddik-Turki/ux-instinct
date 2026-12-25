from probe import *
import diagnose as dx
previous=root.parent/'research-408'
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for base in [root,previous]:
  for f in sorted((base/'outputs').glob('*.html')):
   n=f.stem
   if base==previous and n.endswith('control'):continue
   if base==root and n.endswith('astra-nudge'):continue
   dx.n=n
   cfg[n]=read(base/'selectors.json')[n]
   dx.diag=(root/'smoke'/base.name);dx.diag.mkdir(exist_ok=True,parents=True)
   if not (dx.diag/(n+'.json')).exists():dx.smoke(b,f,n)
