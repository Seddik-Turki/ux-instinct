from pathlib import Path
import sys
lab=Path.cwd()
n=int(sys.argv[1])
sys.path.insert(0,str(lab.parent/f'research-{n}'))
from workflow import *
folder=lab/f'labels-{n}'
folder.mkdir(exist_ok=True)
check="""()=>{
 const hits=[], clips=[], boxes=[];
 for(const e of document.querySelectorAll('svg text')){
  if(!e.checkVisibility({opacityProperty:true,visibilityProperty:true})||!e.textContent.trim())continue;
  const s=e.ownerSVGElement,b=e.getBoundingClientRect(),v=s.getBoundingClientRect();
  if(b.width<1||b.height<1||v.width<1||v.height<1)continue;
  let visible=true;
  for(let a=e;a;a=a.parentElement){
   const c=getComputedStyle(a),r=a.getBoundingClientRect();
   if((c.overflowX!='visible'&&(b.left>=r.right||b.right<=r.left))||(c.overflowY!='visible'&&(b.top>=r.bottom||b.bottom<=r.top)))visible=false;
  }
  if(!visible)continue;
  const id=[...document.querySelectorAll('svg')].indexOf(s),i=[...s.querySelectorAll('text')].indexOf(e);
  if(getComputedStyle(s).overflow!='visible'&&(v.left-b.left>2||b.right-v.right>2||v.top-b.top>2||b.bottom-v.bottom>2))clips.push([id,i]);
  for(const z of boxes)if(z.id===id){
   const dx=Math.min(b.right,z.b.right)-Math.max(b.left,z.b.left),dy=Math.min(b.bottom,z.b.bottom)-Math.max(b.top,z.b.top);
   if(dx>1.6&&dy>Math.min(b.height,z.b.height)*.35)hits.push([id,z.i,i,Math.round(dx),Math.round(dy)]);
  }
  boxes.push({id,i,b});
 }
 return {hits,clips,count:boxes.length}
}"""
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in sorted(cfg):
  if n==280 and 'control' in name:continue
  f=out/(name+'.html')
  dest=folder/(name+'.json')
  if dest.exists() or not f.with_suffix('.peer').exists():continue
  with application(b,f,1280) as (tab,errors):
   p=start(tab,name)
   r=dict(source=matches(f)['output'],errors=errors,widths={})
   for w in [1280,768,600,390,320]:
    p.set_viewport_size(dict(width=w,height=860))
    p.wait_for_timeout(520)
    result=p.evaluate(check)
    r['widths'][w]=result
    if result['hits'] or result['clips']:
     p.screenshot(full_page=True,path=folder/(name+f'.{w}.jpg'),quality=90)
   dest.write_text(json.dumps(r))
   print(n,name,[(w,t['count'],len(t['hits']),len(t['clips'])) for w,t in r['widths'].items()],flush=True)
 b.close()
