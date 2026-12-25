from test import *
def persist(p,name,r):
 p.set_default_timeout(5000)
 p.wait_for_timeout(900)
 pick(p,name,'piano')
 a=r['start']=coords(p,name)
 m=r['move']=press(p,name,'ArrowRight')
 u=r['undo']=press(p,name,'Control+z')
 v=r['redo']=press(p,name,'Control+Shift+z')
 p.wait_for_timeout(820)
 x,y,*_=settings(name).get('point') or locate(p)
 p.mouse.move(x,y)
 p.mouse.down()
 p.mouse.move(x+45,y+21,steps=11)
 p.wait_for_timeout(470)
 d=r['preview']=coords(p,name)
 r['picked']=change(v,d,1)
 p.wait_for_timeout(810)
 p.keyboard.press('Escape')
 r['cancel']=coords(p,name)
 p.mouse.up()
 r['release']=coords(p,name)
 p.wait_for_timeout(820)
 p.reload()
 p.wait_for_timeout(920)
 r['opened']=coords(p,name)
 r['rollback']=r['picked'] and v==r['cancel']==r['release']
 r['retained']=change(a,m,1) and v==m==r['opened']
 r['pass']=r['retained'] and r['rollback'] and u==a
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('show*.html')):
  dst=f.with_suffix('.persist')
  if dst.exists() or sys.argv[1] not in f.stem:continue
  matches(f)
  with application(b,f,1280) as (tab,errors):
   r=dict(source=sha(f.read_bytes()),errors=errors)
   try:persist(tab(),f.stem,r)
   except Exception as exc:r['issue']=repr(exc)[:220]
   dst.write_text(json.dumps(r))
   print(f.stem,r.get('picked'),r.get('rollback'),r.get('retained'),r.get('pass'),r.get('issue'),flush=True)
 b.close()
