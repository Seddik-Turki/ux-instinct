from stage import *
from extra import run_suite
def touch(tab,r):
 p=tab()
 client=p.context.new_cdp_session(p)
 def act(kind,pts):
  client.send('Input.dispatchTouchEvent',dict(type='touch'+kind,touchPoints=[dict(x=a,y=b,id=i+1) for i,(a,b) in enumerate(pts)]))
  p.wait_for_timeout(75)
 c=p.locator('canvas').first
 c.evaluate("""c=>{window.events=[]; for(const name of ['pointercancel','lostpointercapture','pointerup','pointerdown']) c.addEventListener(name,e=>window.events.push([name,e.pointerId]),true)}""")
 x,y=red(p)
 r['start']=info(p)
 act('Start',[(x,y)])
 act('Move',[(x+22,y+3)])
 r['move']=info(p)
 act('Cancel',[])
 r['cancel']=info(p)
 p.mouse.move(x+58,y+20,steps=4)
 r['hover']=info(p)
 r['events']=p.evaluate('window.events')
 if r['move']==r['start'] or not any(e[0]=='pointercancel' for e in r['events']):r['unclear']='No confirmed touch cancellation after movement'
 else:r['stable']=r['hover']==r['cancel']
if __name__=='__main__':run_suite('stage',touch)
