from pathlib import Path
import sys
base=Path('../research-'+sys.argv[1]).resolve()
sys.path.insert(0,str(base))
from navigation import *
def test(tab,r):
 p=setup(tab)
 name_button(p).click()
 c=p.locator('canvas').first
 c.scroll_into_view_if_needed()
 def measure():
  v=coordinates(p)
  p.wait_for_timeout(180)
  return dict(pos=v,xy=c.evaluate(find)[0])
 a=r['start']=measure()
 for name in ['Right','Left','Up','Down']:
  for _ in range(4):p.keyboard.press('Arrow'+name)
  end=r[name]=measure()
  x,y=a['xy'][:2]
  dx=end['xy'][0]-x
  dy=end['xy'][1]-y
  target={'Right':dx,'Left':-dx,'Up':-dy,'Down':dy}[name]
  r[name+'OK']=isolated(a['pos'],end['pos']) and target>1
  r[name+'Drift']=round(abs(dy if name in ['Right','Left'] else dx)/target,2) if target>1 else None
  a=end
 r['returned']=r['start']['pos']==r['Down']['pos']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('*.html')):
  dst=Path(sys.argv[1]+'-'+f.stem+'.direction')
  if dst.exists() or not f.with_suffix('.json').exists():continue
  matches(f)
  with application(b,f,1280) as (tab,errors):
   r=dict(errors=errors)
   try:test(tab,r)
   except Exception as exc:r['issue']=repr(exc)[:160]
   dst.write_text(json.dumps(r))
   print(dst.name,r.get('RightDrift'),r.get('UpDrift'),r.get('returned'),r.get('issue'),flush=True)
 b.close()
