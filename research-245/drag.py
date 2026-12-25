import sys,json
from pathlib import Path
lab=Path.cwd()
n=int(sys.argv[1])
sys.path.insert(0,str(lab.parent/f'research-{n}'))
from test import *
folder=lab/str(n)
folder.mkdir(exist_ok=True)
def trial(p,f,r,mode):
 name=f.stem
 p.set_default_timeout(7000)
 p.wait_for_timeout(850)
 def snap(label):
  r[label]=coords(p,name)
  if label in ['preview','resized','tiny']:
   p.screenshot(path=folder/(name+'.'+mode+label+'.jpg'),quality=82)
 snap('start')
 x,y=(settings(name).get('point') or locate(p))[:2]
 r['point']=[x,y]
 p.evaluate("""()=>{window.diagnostic=[];for(const type of ['pointerdown','pointermove','pointerup','lostpointercapture','pointercancel','resize'])window.addEventListener(type,e=>diagnostic.push([type,e.isTrusted,e.target.tagName,e.clientX,e.clientY,e.buttons]),true)}""")
 p.mouse.move(x,y)
 p.mouse.down()
 p.mouse.move(x+45,y+21,steps=11)
 snap('preview')
 width,height=p.viewport_size.values()
 r['widths']=[width,width-240 if mode=='narrow' else width]
 if mode=='narrow':p.set_viewport_size(dict(width=width-240,height=height))
 p.wait_for_timeout(540)
 snap('resized')
 p.mouse.move(x+47,y+21)
 snap('tiny')
 p.mouse.up()
 snap('release')
 r['events']=p.evaluate('diagnostic')
 r['trusted']=any(t=='pointermove' and ok and buttons==1 and abs(px-(x+47))<1 and abs(py-(y+21))<1 for t,ok,tag,px,py,buttons in r['events'])
 r['picked']=change(r['start'],r['preview'],1)
 r['undo']=press(p,name,'Control+z')
 r['redo']=press(p,name,'Control+Shift+z')
 r['history']=r['undo']==r['start'] and r['redo']==r['release'] and change(r['start'],r['release'],1)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('show*.html')):
  if len(sys.argv)>2 and sys.argv[2] not in f.stem:continue
  for mode in ['fixed','narrow']:
   dest=folder/(f.stem+'.'+mode)
   if dest.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(source=matches(f)['output'],errors=errors)
    try:trial(tab(),f,r,mode)
    except Exception as ex:r['issue']=repr(ex)[:190]
    dest.write_text(json.dumps(r))
    print(n,f.stem,mode,r.get('picked'),r.get('trusted'),r.get('issue'),flush=True)
 b.close()
