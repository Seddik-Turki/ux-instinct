from pathlib import Path
import sys
base=Path('../research-139').resolve()
sys.path.insert(0,str(base))
from workflow import *
exec(get(base/'chat_history.py').split('with sync_playwright()')[0])
exec(get(base/'interrupt.py').split('with sync_playwright()')[0])
name='show1-astra-nudge'
rows={}
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for label,f in [('original',out/(name+'.html')),('repair',Path('Glasshouse-repair.html').resolve())]:
  row=rows[label]={}
  for mode in ['keys','browser','interrupt','sequential']:
   with application(b,f,1280) as (tab,errors):
    r=row[mode]=dict(errors=errors)
    if mode=='interrupt':trial(tab,name,r)
    elif mode=='sequential':
     scope={}
     exec(get(base/'sequential.py').split('with sync_playwright()')[0],scope)
     scope['trial'](tab,name,r)
    else:check(tab,name,mode,r)
    Path('comparison.json').write_text(json.dumps(rows,indent=2))
    print(label,mode,r['pass'],r.get('redo'),errors,flush=True)
 b.close()
