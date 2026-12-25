from pathlib import Path
import sys,os
lab=Path.cwd()
src=lab.parent/'research-284'
sys.path.insert(0,str(src))
os.chdir(src)
from legibility import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('show*.html')):
  for w,h in [(844,390),(568,320),(1024,480),(390,640)]:
   dest=lab/(f.stem+'.'+str(w)+'.json')
   if dest.exists():continue
   with application(b,f,w) as (tab,errors):
    p=tab()
    p.set_default_timeout(4500)
    p.set_viewport_size(dict(width=w,height=h))
    p.add_init_script(probe)
    p.reload(timeout=17000)
    p.wait_for_timeout(1000)
    r=dict(source=matches(f)['output'],errors=errors,width=w,height=h)
    try:
     c=p.locator('canvas:visible').first
     c.evaluate("c=>c.scrollIntoView({block:'center',inline:'center',behavior:'instant'})")
     p.wait_for_timeout(390)
     r.update(p.evaluate(scan))
     r.update(p.evaluate(check))
     r.update(p.evaluate('currentLabels()'))
     r['canvasBox']=c.bounding_box()
     r['blue']=locate(p)
     p.screenshot(path=dest.with_suffix('.jpg'),quality=88)
     if r['blue']:
      x,y=r['blue'][:2]
      r['target']=p.evaluate('([x,y])=>document.elementFromPoint(x,y)?.tagName',[x,y])
      r['before']=coords(p,f.stem)
      p.mouse.click(x,y)
      r['picked']=coords(p,f.stem)
      r['after']=press(p,f.stem,'ArrowRight')
      r['nudged']=r['before']==r['picked'] and change(r['picked'],r['after'],1)
    except Exception as e:r['issue']=repr(e)[:165]
    dest.write_text(json.dumps(r))
    print(f.stem,w,r.get('nudged'),r.get('target'),r.get('issue'),flush=True)
 b.close()
