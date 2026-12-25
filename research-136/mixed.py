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
 if mode!='plain':key(p,dict(right='ArrowRight',undo='Control+z',escape='Escape')[mode])
 else:p.wait_for_timeout(260)
 r['otherMove']=coordinates(p)
 p.mouse.move(x-63,y+26,steps=6)
 d=r['next']=coordinates(p)
 p.mouse.up()
 e=r['drop']=coordinates(p)
 r['undo']=key(p,'Control+z')
 r['redo']=key(p,'Control+Shift+z')
 ev=r['events']=p.evaluate('events')
 r['valid']=isolated(a,b) and any(v[0]=='pointerdown' and v[3] and v[4]=='CANVAS' for v in ev)
 r['ignored']=b==r['otherMove']
 r['cancelled']=a==r['otherMove']==d==e==r['undo']==r['redo']
 r['owner']=r['ignored'] and d!=b and isolated(a,d) and d==e
 r['history']=r['owner'] and r['undo']==a and r['redo']==e
 p.close()
with sync_playwright() as pw:
 browser=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('stage*.html')):
  if 'prior' in f.stem:continue
  matches(f)
  for mode in ['plain','right','undo','escape']:
   path=Path(f.stem+'.'+mode+'.json')
   if path.exists():continue
   with application(browser,f,1280) as (tab,errors):
    r=dict(errors=errors,mode=mode,sha=sha(f.read_bytes()))
    try:trial(tab,f,r,mode)
    except Exception as e:r['issue']=repr(e)[:145]
    path.write_text(json.dumps(r))
    print(f.stem,mode,r.get('valid'),r.get('owner'),r.get('history'),r.get('issue'),flush=True)
 browser.close()
