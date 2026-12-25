from test import *
def trial(p,name,r):
 p.wait_for_timeout(680)
 c=p.locator('canvas:visible').first
 c.scroll_into_view_if_needed()
 p.wait_for_timeout(280)
 r['start']=a=coords(p,name)
 point=r['point']=settings(name).get('phone') or locate(p)
 assert point
 x,y=point[:2]
 box=c.bounding_box()
 dx=30 if x<box['x']+box['width']*.65 else -30
 dy=13 if y<box['y']+box['height']*.6 else -13
 p.evaluate("""()=>{window.test177=[];for(let k of ['pointerdown','pointercancel','pointerup'])document.addEventListener(k,e=>test177.push([e.type,e.pointerType,e.isTrusted,e.target.tagName]),true)}""")
 session=p.context.new_cdp_session(p)
 def event(kind,x=0,y=0):
  points=[] if kind in ['End','Cancel'] else [dict(x=x,y=y,radiusX=2,radiusY=2,id=1)]
  session.send('Input.dispatchTouchEvent',dict(type='touch'+kind,touchPoints=points))
 def move():
  event('Start',x,y)
  for i in range(1,9):
   event('Move',round(x+dx*i/8),round(y+dy*i/8))
   p.wait_for_timeout(30)
 move()
 r['preview']=v=coords(p,name)
 event('Cancel')
 p.wait_for_timeout(340)
 r['cancel']=d=coords(p,name)
 r['events']=p.evaluate('test177')
 r['trusted']=any(k=='pointercancel' and t=='touch' and ok for k,t,ok,_ in r['events'])
 r['picked']=change(a,v,1)
 r['restored']=r['trusted'] and r['picked'] and d==a
 if d!=a:
  point=locate(p)
  if point:x,y=point[:2]
 move()
 r['again']=coords(p,name)
 event('End')
 r['release']=e=coords(p,name)
 r['commit']=change(d,e,1)
 r['undo']=u=press(p,name,'Control+z')
 r['redo']=g=press(p,name,'Control+Shift+z')
 p.wait_for_timeout(430)
 r['settled']=coords(p,name)
 r['allEvents']=p.evaluate('test177')
 r['pass']=r['restored'] and r['commit'] and u==a and g==e==r['settled']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('show*.html')):
  if len(sys.argv)>1 and sys.argv[1] not in f.stem:continue
  dest=f.with_suffix('.touch')
  if dest.exists() or not f.with_suffix('.390').exists():continue
  matches(f)
  with application(b,f,390) as (tab,errors):
   r=dict(source=sha(f.read_bytes()),errors=errors)
   try:trial(tab(),f.stem,r)
   except Exception as ex:r['issue']=repr(ex)[:160]
   dest.write_text(json.dumps(r))
   print(f.stem,[r.get(k) for k in ['picked','trusted','restored','commit','pass','issue']],flush=True)
 b.close()
