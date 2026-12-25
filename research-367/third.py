from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-365').resolve()))
from rotate import *
from check import angles
n='show1-astra-nudge'
f=out/(n+'.html')
def adjust(data):
 for old,new in [(b'g.accumulated=clamp(g.accumulated+delta/Math.max(S*g.radius,.25*S)/RAD,0,MAX);',b'g.accumulated+=delta/Math.max(S*g.radius,.25*S)/RAD;'),(b'g.accumulated=clamp(g.accumulated+delta,0,MAX);',b'g.accumulated+=delta;'),(b'angles[g.i]=g.accumulated;',b'angles[g.i]=clamp(g.accumulated,0,MAX);')]:
  assert data.count(old)==1
  data=data.replace(old,new)
 return data
def probe(p,mouse,dx,dy,tag=None):
 p.wait_for_timeout(820)
 def snap(k):
  p.wait_for_timeout(220)
  r[k]=[int(x.rstrip('°')) for x in p.locator('.door-card .card-value').all_inner_texts()]
  if tag:p.screenshot(path=tag+'.'+k+'.jpg',quality=85)
 r={}
 x,y=cfg[n]['orbitFrom']
 mouse.move(x,y);mouse.down();mouse.move(x+64,y-18,steps=15);mouse.up()
 p.wait_for_timeout(1000)
 x,y=220,471
 snap('start')
 mouse.move(x,y);mouse.down()
 mouse.move(x+dx,y+dy,steps=12)
 snap('away')
 mouse.move(x+dx-14,y+dy+22,steps=6)
 mouse.move(x,y,steps=12)
 snap('back');mouse.up();snap('drop')
 return r
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for tag in ['raw','fix']:
   target=Path('third-'+tag+'.html')
   assert f.exists()
   target.write_bytes(f.read_bytes() if tag=='raw' else adjust(f.read_bytes()))
   r=dict(source=matches(f)['output'],output=sha(target.read_bytes()),tests=[])
   dest=target.with_suffix('.json')
   dest.write_text(json.dumps(r))
   for i,(dx,dy) in enumerate([(43,-26),(32,-22),(51,-32),(-17,12),(-36,25)]):
    with application(b,target,1280) as (tab,errors):
     p=tab()
     t=probe(p,p.mouse,dx,dy,'third-'+tag if not i else None)
     print(tag,dx,dy,[z[0] for z in t.values()],errors,flush=True)
     r['tests'].append(dict(points=[dx,dy],angles=t,errors=errors))
     dest.write_text(json.dumps(r,indent=2))
  b.close()
