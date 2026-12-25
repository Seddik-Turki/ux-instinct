import sys
from pathlib import Path
sys.path.insert(0,str(Path('../research-117').resolve()))
from navigation import *
def trial(tab,r,mode):
 p=setup(tab)
 name_button(p).click(timeout=3500)
 p.evaluate("""()=>{window.events169=[];for(let t of ['blur','keydown','keyup'])addEventListener(t,e=>events169.push([t,e.key,e.repeat,e.isTrusted]))}""")
 a=r['start']=coordinates(p)
 for _ in range(5):p.keyboard.down('ArrowRight')
 p.wait_for_timeout(180)
 r['held']=h=coordinates(p)
 if mode=='return':
  p.evaluate("""()=>{let u=document.createElement('iframe');u.id='elsewhere';u.style='position:fixed;width:1px;height:1px;top:0;left:0';document.body.append(u);u.contentWindow.focus()}""")
  p.wait_for_timeout(300)
 p.keyboard.up('ArrowRight')
 if mode=='return':name_button(p).click(timeout=3600)
 p.wait_for_timeout(260)
 r['events']=events=p.evaluate("events169")
 if mode=='return':assert any(e[0]=='blur' and e[-1] for e in events) and not any(e[0]=='keyup' for e in events),events
 r['resume']=v=coordinates(p)
 r['tap']=t=key(p,'ArrowRight')
 r['afterTap']=p.evaluate('events169')
 assert any(e[:3]==['keydown','ArrowRight',False] for e in r['afterTap'][len(events):]),r['afterTap']
 r['undo']=u=key(p,'Control+z')
 r['back']=b=key(p,'Control+z')
 r['redo']=d=key(p,'Control+Shift+z')
 r['again']=g=key(p,'Control+Shift+z')
 r['moved']=isolated(a,h) and isolated(v,t)
 r['settled']=v in (a,h)
 r['separate']=r['moved'] and u==v
 r['cycle']=b==a and (d==v if v!=a else d==t) and g==t
 r['pass']=r['settled'] and r['separate'] and r['cycle']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('stage*.html')):
  matches(f)
  for mode in ['return']:
   dest=Path(f.stem+'.'+mode+'.json')
   if dest.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(errors=errors,source=sha(f.read_bytes()))
    try:trial(tab,r,mode)
    except Exception as e:r['issue']=repr(e)[:170]
    dest.write_text(json.dumps(r,indent=2))
    print(f.stem,mode,r.get('pass'),r.get('issue'),flush=True)
 b.close()
