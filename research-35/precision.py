from viewer import *
from pathlib import Path
def probe(tab,w):
 p=tab()
 c=p.locator('canvas').first
 p.locator('input[type=range]').first.press('End')
 p.wait_for_timeout(650)
 p.evaluate("""()=>{document.addEventListener('pointerup',e=>{const c=e.target;if(c.tagName!=='CANVAS')return;
 const b=c.getBoundingClientRect(),x=Math.floor((e.clientX-b.left)*c.width/b.width),y=Math.floor((e.clientY-b.top)*c.height/b.height);
 window.observed=Array.from(c.getContext('2d').getImageData(x,y,1,1).data).slice(0,3)},true)}""")
 result={}
 for key,label in [('red','hammer'),('teal','spring')]:
  if key=='teal':
   p.set_viewport_size(dict(width=920 if w==390 else 520,height=840))
   p.wait_for_timeout(480)
  dial=p.locator('#rows button').filter(has_text=re.compile('dial',re.I)).first
  dial.click()
  c.scroll_into_view_if_needed()
  p.wait_for_timeout(230)
  pt=sample(c,key)
  if not pt:continue
  x,y=pt['x'],pt['y']
  rows=[]
  for dx,dy in [(0,0),(-6,0),(6,0),(0,-6),(0,6),(-10,0),(10,0),(0,-10),(0,10)]:
   dial.click()
   c.scroll_into_view_if_needed()
   p.wait_for_timeout(100)
   p.evaluate("window.observed=null")
   p.touchscreen.tap(x+dx,y+dy)
   p.wait_for_timeout(140)
   rgb=p.evaluate('window.observed')
   if rgb is None:continue
   r,g,b=rgb
   valid=(r>g*1.8 and r>b*1.6 and r>78) if key=='red' else (g>r*1.4 and b>r*1.2 and g>70)
   selected=p.locator('#name').inner_text().strip().lower()
   rows.append(dict(point=[dx,dy],rgb=rgb,eligible=valid,hit=label in selected,selected=selected))
  result[key]=rows
  print(w,key,[(s['point'],s['rgb'],s['selected']) for s in rows if s['eligible']],flush=True)
 return result
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  results={}
  for w in [390,1280]:
   with application(b,out/'escapement-manual-mask.html',w) as (tab,errors):
    results[w]=probe(tab,w)
    assert not errors
  b.close()
 (root/'precision.json').write_text(json.dumps(results,indent=2))
