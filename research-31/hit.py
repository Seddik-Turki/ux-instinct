"""Measure forgiving pick regions around the center of a visible projected battery."""
from pathlib import Path
import sys
root31=Path(__file__).resolve().parent
sys.path.insert(0,str(root31.parent/'research-29'))
from axis import target
from extra import application,out,sync_playwright,json
def measure(tab,w):
 p=tab()
 c=p.locator('canvas').first
 picks=p.locator('.pick')
 slide=p.locator('input[type=range]').first
 slide.press('End')
 p.wait_for_timeout(450)
 picks.nth(1).click()
 c.scroll_into_view_if_needed()
 p.wait_for_timeout(150)
 pt=target(c,'red')
 if not pt:return {'visible':False}
 box=c.bounding_box()
 x,y=box['x']+box['width']*pt['u'],box['y']+box['height']*pt['v']
 hits=[]
 for dx,dy in [(0,0),(-6,0),(6,0),(0,-6),(0,6),(-10,0),(10,0),(0,-10),(0,10)]:
  picks.nth(1).click()
  c.scroll_into_view_if_needed()
  p.touchscreen.tap(x+dx,y+dy)
  p.wait_for_timeout(85)
  hits.append(next((i for i in range(5) if picks.nth(i).get_attribute('aria-pressed')=='true'),-1))
 return dict(visible=True,canvas=[round(box['width']),round(box['height'])],screen=w,red=pt,selected=hits,battery_hits=hits.count(3))
if __name__=='__main__':
 results={}
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('axis-*.html')):
   results[f.stem]={}
   for w in (390,1280):
    with application(b,f,w) as (tab,errors):
     m=measure(tab,w)
     m['errors']=errors
     results[f.stem][w]=m
     print(f.stem,w,m.get('selected'),errors,flush=True)
  b.close()
 (root31/'target-size.json').write_text(json.dumps(results,indent=2))
