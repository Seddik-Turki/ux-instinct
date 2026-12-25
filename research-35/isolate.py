"""Supplement. Identify the part by the change produced when it is hidden."""
from viewer import *
def check(tab,w):
 p=tab()
 c=p.locator('canvas').first
 p.locator('input[type=range]').first.press('End')
 p.wait_for_timeout(500)
 out={}
 for part in ['hammer','spring']:
  if part=='spring':
   p.set_viewport_size(dict(width=920 if w==390 else 520,height=840))
   p.wait_for_timeout(450)
  def dial():p.locator('#rows button').filter(has_text=re.compile('dial',re.I)).first.click()
  dial()
  def toggle():
   p.get_by_role('button',name=re.compile('(Show|Hide|Reveal) .*'+part,re.I)).first.click()
   c.scroll_into_view_if_needed()
   p.wait_for_timeout(260)
  toggle()
  c.evaluate("e=>{e.__excluded=e.getContext('2d').getImageData(0,0,e.width,e.height).data}")
  toggle()
  pts=c.evaluate("""(c,part)=>{
  const w=c.width,h=c.height,d=c.getContext('2d').getImageData(0,0,w,h).data,z=c.__excluded;
  const ok=(x,y)=>{let i=(y*w+x)*4,r=d[i],g=d[i+1],b=d[i+2];
   return Math.max(Math.abs(r-z[i]),Math.abs(g-z[i+1]),Math.abs(b-z[i+2]))>40&&
   (part==='spring'?g>1.7*r&&b>1.6*r&&g>72:r>1.8*g&&r>1.6*b&&r>78)};
  let points=[];
  for(let y=1;y<h-1;y++)for(let x=1;x<w-1;x++)
   if(ok(x,y)&&ok(x-1,y)&&ok(x+1,y)&&ok(x,y-1)&&ok(x,y+1))points.push([x,y]);
  return points.length?[.1,.3,.5,.7,.9].map(t=>points[Math.floor(points.length*t)]):[]
  }""",part)
  hits=[]
  for x,y in pts:
   dial()
   c.scroll_into_view_if_needed()
   b=c.bounding_box()
   p.touchscreen.tap(b['x']+x+.5,b['y']+y+.5)
   p.wait_for_timeout(220)
   hits.append(p.locator('#name').inner_text().strip().lower())
  out[part]=dict(pixels=pts,selected=hits,correct=sum(part in x for x in hits))
 return out
if __name__=='__main__':
 results={}
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for w in [390,1280]:
   with application(b,out/'escapement-manual-mask.html',w) as (tab,errors):
    results[w]=check(tab,w)
    print(w,results[w],errors,flush=True)
    assert not errors
  b.close()
 (root/'isolate.json').write_text(json.dumps(results,indent=2))
