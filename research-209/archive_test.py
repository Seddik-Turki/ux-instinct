from pathlib import Path
import sys
lab=Path.cwd()
study=sys.argv[1]
sys.path.insert(0,str(lab.parent/('research-'+study)))
from transfer import *
s=get(lab.parent/'research-206/sent.py')
exec(s.split('with sync_playwright()')[0])
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in sorted(cfg):
  f=out/(name+'.html')
  if not name.startswith('show') or not f.exists():continue
  for kind in ['keys','browser']:
   dst=lab/f'{study}-{name}.{kind}'
   if dst.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(source=matches(f)['output'],errors=errors,study=study,kind=kind,name=name,probe=sha(s.encode()))
    try:check(tab,name,r,kind)
    except Exception as exc:r['issue']=repr(exc)[:185]
    dst.write_text(json.dumps(r))
    print(study,name,kind,r.get('pass'),r.get('revived'),r.get('issue'),flush=True)
 b.close()
