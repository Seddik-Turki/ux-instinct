from test import *
def trial(p,name,r):
 p.wait_for_timeout(700)
 c=p.locator('canvas:visible').first
 c.scroll_into_view_if_needed()
 p.wait_for_timeout(260)
 a=r['start']=coords(p,name)
 pt=settings(name).get('phone') or locate(p)
 x,y=pt[:2]
 b=c.bounding_box()
 dx=21 if x<b['x']+b['width']/2 else -21
 dy=9 if y<b['y']+b['height']/2 else -9
 p.evaluate("""()=>{window.events177=[];for(let t of ['pointerdown','pointerup','pointercancel','pointermove'])window.addEventListener(t,e=>{if(e.pointerType==='touch')events177.push([t,e.pointerId,e.isPrimary,e.isTrusted,e.target.tagName,e.clientX,e.clientY])},true)}""")
 cd=p.context.new_cdp_session(p)
 def touch(i,x,y):return dict(id=i,x=round(x),y=round(y),radiusX=2,radiusY=2)
 def send(k,*args):
  cd.send('Input.dispatchTouchEvent',dict(type='touch'+k,touchPoints=list(args)))
  p.wait_for_timeout(85)
 def primary(t):return touch(1,x+dx*t,y+dy*t)
 def second(t):return touch(2,x+3.5*dx,y+dy*(3-4*t))
 send('Start',primary(0))
 for j in range(1,5):send('Move',primary(j/4))
 h=r['held']=coords(p,name)
 send('Start',primary(1),second(0))
 r['landing']=coords(p,name)
 for j in range(1,5):send('Move',primary(1),second(j/4))
 r['other']=coords(p,name)
 for j in range(1,5):send('Move',primary(1+j/4),second(1))
 r['owner']=v=coords(p,name)
 send('End')
 r['end']=coords(p,name)
 r['undo']=press(p,name,'Control+z')
 r['redo']=press(p,name,'Control+Shift+z')
 events=r['events']=p.evaluate('events177')
 r['two']=any(t=='pointerdown' and not pri and trusted and tag=='CANVAS' for t,i,pri,trusted,tag,*_ in events)
 r['picked']=change(a,h,1)
 r['ignored']=r['picked'] and r['two'] and h==r['landing']==r['other']
 r['continued']=r['ignored'] and change(h,v,1) and v==r['end']
 r['pass']=r['continued'] and r['undo']==a and r['redo']==v
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('show*.html')):
  if len(sys.argv)>1 and sys.argv[1] not in f.stem:continue
  dest=f.with_suffix('.two')
  if dest.exists() or not f.with_suffix('.390').exists():continue
  matches(f)
  with application(b,f,390) as (tab,errors):
   r=dict(source=sha(f.read_bytes()),errors=errors)
   try:trial(tab(),f.stem,r)
   except Exception as ex:r['issue']=repr(ex)[:180]
   dest.write_text(json.dumps(r))
   print(f.stem,[r.get(k) for k in ['picked','two','ignored','continued','pass','issue']],flush=True)
 b.close()
