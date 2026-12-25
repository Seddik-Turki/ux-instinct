from pathlib import Path
import sys,json
sys.path.insert(0,str(Path('../research-145').resolve()))
from common import *
pairs=[(n,'../research-145/outputs/'+n+'.html') for n in ['show2-astra-nudge']]
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name,original in pairs:
  for w in [1280,1280]:
   hashes=[]
   for f in [Path(original),Path(name+'.html')]:
    with application(b,f,w) as (tab,errors):
     p=tab()
     p.wait_for_timeout(940)
     hashes.append(sha(p.screenshot(path=name+str(len(rows))+str(len(hashes))+".png",animations='disabled',caret='hide')))
     assert not errors,errors
   rows.append(dict(name=name,w=w,hashes=hashes,identical=hashes[0]==hashes[1]))
   print(name,w,hashes[0]==hashes[1],flush=True)
 b.close()
Path('repeat.json').write_text(json.dumps(rows,indent=2))


