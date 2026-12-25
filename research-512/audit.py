from pathlib import Path
import sys,os,json
home=Path(__file__).resolve().parent
base=home.parent/'research-488'
sys.path.insert(0,str(base));os.chdir(base)
from check import *
dest=home/'frames';dest.mkdir(exist_ok=True)
js="""e=>{
let r=e.getBoundingClientRect()
return {focus:document.activeElement===e,rect:[r.x,r.y,r.width,r.height].map(Math.round),points:[.05,.25,.5,.75,.95].map(x=>e.contains(document.elementFromPoint(r.x+x*r.width,r.y+r.height/2))),ring:getComputedStyle(e).outline,shadow:getComputedStyle(e).boxShadow}
}"""
with browser() as b:
 for n in sorted(cfg):
  if n.endswith('nudge'):continue
  f=out/(n+'.html')
  for w,h in [(320,640),(680,360),(390,844),(1280,860)]:
   path=dest/f'{n}-{w}.json'
   if path.exists():continue
   with application(b,f,w) as (tab,errors):
    p=tab();p.set_default_timeout(2500);p.set_viewport_size(dict(width=w,height=h));p.wait_for_timeout(950)
    r=dict(app=n,w=w,h=h,errors=errors,source=matches(f)['output'],over=p.evaluate('document.documentElement.scrollWidth-innerWidth'))
    def shot(k):r[k]=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=88))
    shot('start')
    for i in range(1,46):
     p.keyboard.press('Tab')
     key=p.evaluate('sels=>sels.findIndex(s=>document.activeElement===document.querySelector(s))',[cfg[n]['left'],cfg[n]['right']])
     if key<0:continue
     k=['left','right'][key]
     if k in r:break
     p.wait_for_timeout(390)
     t=locate(p,n,k);a=angles(p,n)
     z=r[k]=dict(tabs=i,before=a,start=t.evaluate(js))
     p.keyboard.press('ArrowRight');p.wait_for_timeout(380)
     z.update(after=angles(p,n),end=t.evaluate(js))
     shot(k+'View')
     p.keyboard.press('ArrowLeft');p.wait_for_timeout(250)
     z.update(back=angles(p,n))
     if 'left' in r and 'right' in r:break
    path.write_text(json.dumps(r));print(n,w,list(r)[8:],flush=True);p.close()
