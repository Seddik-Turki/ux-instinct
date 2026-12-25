import sys,math
from pathlib import Path
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-310'))
from test import *
def trial(p,f,r,mode):
 n=f.stem
 source=lab.parent/'research-320'/('310' if n.endswith('nudge') else '307')
 match=read(Path(str(source)+'-'+n+'.1.json'))
 assert match['source']==r['source']
 p.wait_for_timeout(900)
 p.set_default_timeout(5000)
 def snap(label):
  q=coords(p,n)
  r[label]=dict(coords=q,size=p.viewport_size,canvas=p.locator('canvas:visible').first.bounding_box())
  if label in ['orbit','held','window','tiny','drop','undo']:
   p.screenshot(path=lab/(n+'.'+mode+'.'+label+'.jpg'),quality=82)
  return q
 before=snap('before')
 patch=locate(p)
 x,y,dx,dy=match['gesture']
 p.mouse.move(x,y)
 p.mouse.down()
 p.mouse.move(x+dx,y+dy,steps=14)
 p.mouse.up()
 p.wait_for_timeout(670)
 point=locate(p)
 start=snap('orbit')
 r['turned']=start==before and math.dist(point[:2],patch[:2])>=5
 r['point']=point
 p.evaluate("""()=>{window.transcript=[];for(let k of ['pointermove','pointerdown','pointercancel','lostpointercapture','pointerup','resize'])window.addEventListener(k,e=>transcript.push([k,e.isTrusted,e.clientX,e.clientY,e.buttons]),true)}""")
 x,y=point[:2]
 p.mouse.move(x,y)
 p.mouse.down()
 p.mouse.move(x-65,y+15,steps=10)
 held=snap('held')
 if mode=='resize':p.set_viewport_size(dict(width=1120,height=p.viewport_size['height']))
 p.wait_for_timeout(650)
 mid=snap('window')
 p.mouse.move(x-63,y+15)
 tiny=snap('tiny')
 p.mouse.up()
 p.wait_for_timeout(410)
 drop=snap('drop')
 r['events']=p.evaluate('transcript')
 p.keyboard.press('Control+z')
 undo=snap('undo')
 p.keyboard.press('Control+Shift+z')
 redo=snap('redo')
 p.reload(timeout=16000)
 p.wait_for_timeout(850)
 fresh=snap('fresh')
 r['drag']=change(start,held,1)
 r['jump']=math.dist(held[1],tiny[1])
 r['cancelled']=start==mid
 r['landed']=change(start,drop,1) and tiny==drop
 r['history']=r['landed'] and undo==start and redo==drop
 r['persisted']=r['landed'] and fresh==drop
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('show*.html')):
  for mode in ['same','resize']:
   dest=lab/(f.stem+'.'+mode+'.json')
   if dest.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(name=f.stem,mode=mode,source=matches(f)['output'],errors=errors)
    try:trial(tab(),f,r,mode)
    except Exception as e:r['issue']=repr(e)[:200]
    dest.write_text(json.dumps(r))
    print(f.stem,mode,*[r.get(k) for k in ['turned','drag','jump','history','persisted','issue']],flush=True)
 b.close()
