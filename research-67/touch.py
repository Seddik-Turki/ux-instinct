from motion import *
def pinch(tab,r):
 p=tab()
 session=p.context.new_cdp_session(p)
 def touch(kind,points):
  session.send('Input.dispatchTouchEvent',dict(type='touch'+kind,touchPoints=[dict(x=round(x),y=round(y),id=i+1) for i,(x,y) in enumerate(points)]))
  p.wait_for_timeout(80)
 click(p,'^Ruby$')
 start=frame(p)
 r['initial']=label(p)
 x,y=start['Ruby'][:2]
 touch('Start',[(x,y)])
 touch('Start',[(x,y),(x+100,y)])
 for i in range(1,6):touch('Move',[(x-i*4,y),(x+100+i*5,y)])
 p.wait_for_timeout(300)
 r['during']=label(p)
 after=frame(p)
 r['zoomRatio']=round(after['Ruby'][2]/start['Ruby'][2],2)
 r['zoomed']=r['zoomRatio']>1.25
 touch('End',[])
 p.wait_for_timeout(220)
 click(p,'Reset view')
 p.wait_for_timeout(520)
 click(p,'^Ruby$')
 r['reset']=label(p)
 r['fixed']=r['reset']==r['initial'] and math.hypot(*shift(start,frame(p),'Ruby'))<=2
 resetFrame=frame(p)
 x,y=resetFrame['Ruby'][:2]
 touch('Start',[(x,y)])
 for i in range(1,6):touch('Move',[(x+5*i,y+2*i)])
 touch('End',[])
 p.wait_for_timeout(220)
 offset=r['nextMove']=shift(resetFrame,frame(p),'Ruby')
 r['nextWorks']=math.dist(offset,[25,10])<=5 and 'ruby' in label(p).lower()
def run(folder,items):
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for key,m,a in items:
   f=folder/f"{key}-{m.split('-')[-1]}-{a}.html"
   dest=f.with_suffix('.touch')
   if dest.exists():continue
   deadline=time.monotonic()+430
   while not f.with_suffix('.json').exists():
    if time.monotonic()>deadline:raise TimeoutError
    time.sleep(3)
   if not f.exists():continue
   matches(f)
   with application(b,f,390) as (tab,errors):
    r=dict(errors=errors)
    try:pinch(tab,r)
    except Exception as e:r['review']=str(e)[:180]
    dest.write_text(json.dumps(r,indent=2))
    print(f.stem,r,flush=True)
  b.close()
if __name__=='__main__':run(out,plan)
