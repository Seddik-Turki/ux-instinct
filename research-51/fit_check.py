"""Resolve missing measurements for immediate-mode or redraw-on-demand renderers."""
from burr import *
import sys
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for stem in sys.argv[1:]:
  f=out/(stem+'.html')
  d=root/(stem+'-actions.json')
  v=json.loads(d.read_text())
  old=root/('before-fit-'+d.name)
  if not old.exists():old.write_bytes(d.read_bytes())
  with application(b,f,1280) as (tab,errors):
   r={'errors':errors}
   resize(tab,r,1280)
   print(stem,r,flush=True)
   if 'success' not in v['1280']['resize'] and 'success' in r and not errors:
    v['1280']['resize']=r
    tmp=d.with_suffix('.tmp')
    tmp.write_text(json.dumps(v,indent=2))
    tmp.replace(d)
 b.close()
