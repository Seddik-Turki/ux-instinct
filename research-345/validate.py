from fix import *
import rotate
from check import angles
rotate.out=here
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(here.glob('show2-sol*.html')):
  c=cfg[f.stem]
  c['pivot']=[459,507] if f.stem.endswith('control') else [456,510]
  for mode in ['turn','cancel','resize']:
   dest=f.with_suffix('.'+mode)
   if dest.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(source=read(f.with_suffix('.json'))['output'],errors=errors)
    run(tab,f,r,mode)
    dest.write_text(json.dumps(r))
    print(f.stem,mode,[(k,angles(f,r[k])) for k in ['top','turn','drop','undo','redo'] if k in r],errors,flush=True)
 b.close()
