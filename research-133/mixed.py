import sys
from pathlib import Path
sys.path.insert(0,str(Path('../research-117').resolve()))
from navigation import *
def trial(tab,f,r,mode):
 p=setup(tab)
 x,y=points(f)
 a=r['start']=coordinates(p)
 p.evaluate("""()=>{window.events=[];for(let t of ['pointerdown','pointermove','gotpointercapture','lostpointercapture','pointerup','pointercancel'])addEventListener(t,e=>events.push([t,e.pointerType,e.pointerId,e.isTrusted,e.target.tagName]),true)}""")
 move(p,x,y,-38,15)
 b=r['held']=coordinates(p)
 c=p.context.new_cdp_session(p)
 def touch(k,X,Y):
  c.send('Input.dispatchTouchEvent',dict(type='touch'+k,touchPoints=[] if k in ('Cancel','End') else [dict(x=X,y=Y,id=7)]))
 touch('Start',x-38,y+15)
 for i in range(1,7):touch('Move',x-38+i*11,y+15-i*5)
 r['otherMove']=coordinates(p)
 touch(mode,x+28,y-15)
 r['otherEnded']=coordinates(p)
 p.mouse.move(x-63,y+26,steps=6)
 d=r['next']=coordinates(p)
 p.mouse.up()
 e=r['drop']=coordinates(p)
 r['undo']=key(p,'Control+z')
 r['redo']=key(p,'Control+Shift+z')
 ev=r['events']=p.evaluate('events')
 r['valid']=isolated(a,b) and all(any(k==kind and typ==t and trusted and el=='CANVAS' for k,typ,_,trusted,el in ev) for kind,t in [('pointerdown','mouse'),('pointerdown','touch'),('pointermove','touch'),('pointerup' if mode=='End' else 'pointercancel','touch'),('pointerup','mouse')])
 r['ignored']=r['valid'] and b==r['otherMove']==r['otherEnded']
 r['owner']=r['ignored'] and d!=b and isolated(a,d) and d==e
 r['history']=r['owner'] and r['undo']==a and r['redo']==e
 c.detach()
with sync_playwright() as pw:
 browser=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('stage*.html')):
  if 'prior' in f.stem:continue
  matches(f)
  for mode in ['End','Cancel']:
   path=Path(f.stem+'.'+mode+'.json')
   if path.exists():continue
   with application(browser,f,1280) as (tab,errors):
    r=dict(errors=errors,mode=mode,sha=sha(f.read_bytes()))
    try:trial(tab,f,r,mode)
    except Exception as e:r['issue']=repr(e)[:145]
    path.write_text(json.dumps(r))
    print(f.stem,mode,r.get('valid'),r.get('owner'),r.get('history'),r.get('issue'),flush=True)
 browser.close()
