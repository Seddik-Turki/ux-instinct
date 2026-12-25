"""Supplemental CDP touch cancellation. Run on complete original Prism pages, unedited."""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'research-38'))
from prism import *
def exercise(tab,width):
 p=tab()
 c=p.locator('canvas').first
 explode(p)
 part(p,'holder').click()
 c.scroll_into_view_if_needed()
 b=c.bounding_box()
 x,y=b['x']+.45*b['width'],b['y']+.45*b['height']
 assert c.evaluate('(e,pt)=>e===document.elementFromPoint(...pt)',[x,y])
 session=p.context.new_cdp_session(p)
 p.evaluate('''()=>{window.logPointer=[];for(const k of ['pointerdown','pointercancel','pointerup','pointermove','lostpointercapture'])document.addEventListener(k,e=>logPointer.push(k+'-'+e.pointerType),true)}''')
 def dispatch(name,*pts):session.send('Input.dispatchTouchEvent',dict(type='touch'+name,touchPoints=[dict(x=a,y=b,id=i+1) for i,(a,b) in enumerate(pts)]))
 def view():
  p.wait_for_timeout(200)
  return c.evaluate('e=>e.toDataURL()')
 before=view()
 dispatch('Start',(x,y))
 dispatch('Move',(x+42,y+21))
 during=view()
 dispatch('Cancel')
 moved=view()
 r={'drag':during!=before,'rolled_back':moved==before,'cancel_seen':p.evaluate("logPointer.includes('pointercancel-touch')"),'selection':selected(p,'holder')}
 p.mouse.move(x-35,y-15)
 p.mouse.move(x+55,y+45,steps=4)
 hover=view()
 r['hover_stable']=moved==hover
 r['events']=p.evaluate('logPointer')
 c.focus()
 p.keyboard.press('ArrowRight')
 r['arrow']=view()!=hover
 r['selected_after_arrow']=selected(p,'holder')
 p.locator('#reset').click()
 p.wait_for_timeout(420)
 r['reset']=view()==before
 return r
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('prism-*.html')):
   dest=here/(f.stem+'-drag.json')
   if dest.exists() or not f.with_suffix('.json').exists():continue
   data={}
   for width in [390,1280]:
    with application(b,f,width) as (tab,errors):
     try:r=exercise(tab,width)
     except Exception as e:r=dict(unclear=str(e)[:100])
     r['errors']=errors
     data[width]=r
     print(f.stem,width,{k:v for k,v in r.items() if k!='events'},flush=True)
   dest.write_text(json.dumps(data,indent=2))
  b.close()
