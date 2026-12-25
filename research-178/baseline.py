from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-117').resolve()))
from navigation import *
s=get(Path('../research-177/test.py'))
exec(s[s.index('def control('):s.index('def coords(')]+s[s.index('def change('):s.index('def drag(')])
def settings(name):return {}
def coords(p,name):return coordinates(p)
def pick(p,name,k):
 if k=='piano':name_button(p).click(timeout=3800)
 elif k=='sofa':control(p,name,'workbench').click(timeout=3800)
 else:control(p,name,k).click(timeout=3800)
 p.wait_for_timeout(220)
original=control
def control(p,name,k):
 if k=='piano':return name_button(p)
 return original(p,name,k)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('stage*.html')):
  matches(f)
  for mode in ('switch','same'):
   dest=Path(f.stem+'.'+mode+'.json')
   if dest.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(errors=errors,source=sha(f.read_bytes()))
    try:play(setup(tab),f.stem,r,mode)
    except Exception as ex:r['issue']=repr(ex)[:185]
    dest.write_text(json.dumps(r))
    print(f.stem,mode,r.get('pass'),r.get('issue'),flush=True)
 b.close()
