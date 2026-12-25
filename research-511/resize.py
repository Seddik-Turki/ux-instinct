from pathlib import Path
import os,sys,json
home=Path(__file__).resolve().parent
from patches import patch
study='504';base=home.parent/('research-'+study)
sys.path.insert(0,str(base));os.chdir(base)
from check import *
dest=home/'frames';dest.mkdir(exist_ok=True)
sample='Front entrance\nCheck the rail\nBring two stands\nBefore noon'
viewports={'start':(390,844),'short':(390,430),'wide':(680,360),'return':(390,844)}
measure="""e=>{
 let box=e.getBoundingClientRect(),points=[];
 for(let [x,y] of [[.5,.5],[.25,.25],[.25,.75],[.75,.25],[.75,.75]]){
  const hit=document.elementFromPoint(box.left+box.width*x,box.top+box.height*y);
  points.push(!!hit&&e.contains(hit))
 }
 let top=Math.max(0,box.top),bottom=Math.min(innerHeight,box.bottom)
 for(let p=e.parentElement;p;p=p.parentElement){
  if(getComputedStyle(p).overflowY!=='visible'){
   let b=p.getBoundingClientRect();top=Math.max(top,b.top);bottom=Math.min(bottom,b.bottom)
  }
 }
 return {box:[box.x,box.y,box.width,box.height].map(Math.round),pixels:Math.round(Math.max(0,bottom-top)),points,focus:e===document.activeElement}
}"""
with browser() as b:
 for n in cfg:
  if not n.endswith('sol-nudge'):continue
  f=out/(n+'.html');path=dest/(study+'-'+n+'.json')
  fresh=dest/f.name
  fresh.write_bytes(patch(n,get(f)).encode())
  info=dict(output=sha(fresh.read_bytes()),parent=matches(f)['output']);info.update(app=matches(f)['app'],prompt=matches(f)['prompt']);fresh.with_suffix('.json').write_text(json.dumps(info));f=fresh
  if path.exists():continue
  with application(b,f,390) as (tab,errors):
   p=tab();p.set_default_timeout(8000);p.set_viewport_size(dict(width=390,height=844));p.wait_for_timeout(1100)
   r=dict(app=n,study=study,errors=errors,source=info['output'])
   insert(p,n,'chat',sample)
   for stage,(w,h) in viewports.items():
    if stage!='start':p.set_viewport_size(dict(width=w,height=h))
    p.wait_for_timeout(830)
    t=locate(p,n,'chat');btn=locate(p,n,'send')
    snap={k:locate(p,n,k).evaluate(measure) for k in ['send','chat','log']}
    snap.update(image=sha(p.screenshot(path=path.with_suffix('.'+stage+'.jpg'),quality=86)),draft=val(t)==sample,enabled=btn.is_enabled(),overflow=p.evaluate('document.documentElement.scrollWidth-innerWidth'))
    r[stage]=snap
   p.close()
   path.write_text(json.dumps(r));print(n,flush=True)
