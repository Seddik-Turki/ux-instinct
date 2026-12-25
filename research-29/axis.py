"""Exercise visible controls using projected color samples. No app-specific internal state."""
from real import *
import hashlib
def target(c,want):
 return c.evaluate("""(e,want)=>{
 const w=e.width,h=e.height,d=e.getContext('2d').getImageData(0,0,w,h).data;
 const is=i=>{let [r,g,b,a]=[d[i],d[i+1],d[i+2],d[i+3]];
 return a>175&&(want==='blue'?b>r*1.45&&b>g*1.17&&b>60:r>g*1.68&&r>b*1.6&&r>68)};
 let points=[],lo=w,hi=0,t=h,bot=0;
 for(let y=1;y<h-1;y++)for(let x=1;x<w-1;x++){
 let i=(y*w+x)*4;if(!is(i))continue;
 lo=Math.min(lo,x);hi=Math.max(hi,x);t=Math.min(t,y);bot=Math.max(bot,y);
 if(is(i+4)&&is(i-4)&&is(i+4*w)&&is(i-4*w))points.push([x,y])
 }
 if(!points.length)return null;
 let [x,y]=points[Math.floor(points.length*.48)];
 return {u:(x+.5)/w,v:(y+.5)/h,interior:points.length,margin:Math.min(lo,t,w-1-hi,h-1-bot)}
 }""",want)
def probe(tab,r):
 p=tab()
 c=p.locator('canvas').first
 l=p.locator
 pick=l('.pick')
 eyes=l('.eye')
 slide=l('input[type=range]').first
 def state():
  p.wait_for_timeout(150)
  return c.evaluate('e=>e.toDataURL()')
 def selected(i):
  return pick.nth(i).get_attribute('aria-pressed')=='true'
 def tap(name):
  point=target(c,name)
  if not point:return None
  c.scroll_into_view_if_needed()
  box=c.bounding_box()
  p.touchscreen.tap(box['x']+box['width']*point['u'],box['y']+box['height']*point['v'])
  p.wait_for_timeout(180)
  return True
 def point(x=.54,y=.54):
  c.scroll_into_view_if_needed()
  box=c.bounding_box()
  return box['x']+box['width']*x,box['y']+box['height']*y
 def orbit(outside=False):
  before=state()
  x,y=point()
  p.mouse.move(x,y)
  p.mouse.down()
  p.mouse.move(x+48,y+9,steps=6)
  if outside:p.mouse.move(x,3,steps=4)
  p.mouse.up()
  after=state()
  p.mouse.move(x+20,y-13,steps=5)
  return before!=after,after==state()
 r['parts']=pick.count()
 r['rendered']=bool(target(c,'blue'))
 assert r['parts']==5
 before=state()
 pick.nth(1).press('Enter')
 r['selection_visible']=before!=state()
 r['lens']=selected(1)
 r['tree_focus']=pick.nth(1).evaluate('e=>e===document.activeElement')
 slide.press('End')
 p.wait_for_timeout(290)
 r['exploded']=slide.input_value()==slide.get_attribute('max')
 r['kept_on_explode']=selected(1)
 r['orbit'],r['settled']=orbit()
 r['kept_on_drag']=selected(1)
 r['red']=target(c,'red')
 r['picked_battery']=selected(3) if tap('red') else None
 r['battery_detail']='battery' in l('#partName').inner_text().lower() if l('#partName').count() else None
 eyes.nth(3).click()
 p.wait_for_timeout(280)
 r['hidden']=not target(c,'red')
 slide.press('Home')
 p.wait_for_timeout(280)
 r['assembled']=slide.input_value()=='0'
 r['stays_hidden']=eyes.nth(3).get_attribute('aria-pressed')=='false'
 eyes.nth(3).click()
 p.set_viewport_size(dict(width=p.viewport_size['width']-25,height=800))
 p.wait_for_timeout(450)
 pick.nth(0).click()
 r['resized_lens']=selected(1) if tap('blue') else None
 r['outside_drag'],r['released']=orbit(True)
 # CDP emits a trusted touchcancel followed by a real mouse move without a button.
 x,y=point()
 client=p.context.new_cdp_session(p)
 for kind,pts in [('touchStart',[dict(x=x,y=y,id=1)]),('touchMove',[dict(x=x+25,y=y+12,id=1)]),('touchCancel',[])]:
  client.send('Input.dispatchTouchEvent',dict(type=kind,touchPoints=pts))
 p.wait_for_timeout(300)
 before=state()
 p.mouse.move(x-28,y+15,steps=6)
 r['cancel_settled']=state()==before
 client.detach()
if __name__=='__main__':run_suite('axis',probe)

