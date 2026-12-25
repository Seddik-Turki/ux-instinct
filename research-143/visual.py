from pathlib import Path
import sys,json
sys.path.insert(0,str(Path('../research-142').resolve()))
from common import *
pairs=[('repair','../research-139/outputs/show1-astra-nudge.html'),('origin','../research-142/outputs/show2-sol-nudge.html'),('button','../research-142/outputs/show1-sol-nudge.html')]
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name,original in pairs:
  for w in [390,1280]:
   hashes=[]
   for f in [Path(original),Path('Glasshouse-'+name+'.html')]:
    with application(b,f,w) as (tab,errors):
     p=tab()
     p.wait_for_timeout(940)
     hashes.append(sha(p.screenshot(animations='disabled',caret='hide')))
     assert not errors,errors
   rows.append(dict(name=name,w=w,hashes=hashes,identical=hashes[0]==hashes[1]))
   print(name,w,hashes[0]==hashes[1],flush=True)
 b.close()
Path('visual.json').write_text(json.dumps(rows,indent=2))
