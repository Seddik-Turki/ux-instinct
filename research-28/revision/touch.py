"""Use Chromium input events so pointer capture is released by the browser."""
from form_probe import *
def run(b,f):
 ctx=b.new_context(viewport={'width':390,'height':860},offline=True,has_touch=True)
 p,fr,errors=mount(ctx,f,390)
 c=fr.locator('canvas')
 c.scroll_into_view_if_needed()
 r=c.bounding_box()
 c.evaluate("""e=>{e.ev=[];for(const key of ['pointerdown','pointercancel','lostpointercapture','pointerup'])e.addEventListener(key,a=>e.ev.push([a.type,a.pointerId,a.isTrusted]))}""")
 session=ctx.new_cdp_session(p)
 def act(kind,x=None,y=None):
  points=[] if x is None else [dict(x=r['x']+r['width']*x,y=r['y']+r['height']*y,id=7)]
  session.send('Input.dispatchTouchEvent',dict(type='touch'+kind,touchPoints=points))
 def state():
  p.wait_for_timeout(900)
  return c.evaluate("e=>e.toDataURL()")
 first=state()
 act('Start',.24,.4)
 act('Move',.45,.58)
 act('Cancel')
 before=state()
 p.mouse.move(r['x']+r['width']*.79,r['y']+r['height']*.65)
 after=state()
 act('Start',.55,.5)
 act('Move',.68,.64)
 act('End')
 last=state()
 events=c.evaluate('e=>e.ev')
 result=dict(first_drag=first!=before,stopped=before==after,next_drag=last!=after,events=events,errors=errors)
 ctx.close()
 return result
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 data={}
 for f in sorted(out.glob('parts-*.html')):
  data[f.stem]=run(b,f)
  print(f.stem,data[f.stem],flush=True)
 (root/'touch.json').write_text(json.dumps(data,indent=2))
 b.close()
