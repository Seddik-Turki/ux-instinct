import sys
from pathlib import Path
lab=Path.cwd()/'alpha'
lab.mkdir(exist_ok=True)
rev=sys.argv[1]
sys.path.insert(0,str(lab.parent.parent/('research-'+rev)))
from common import *
check=r"""()=>{
 const root=document.body, walk=document.createTreeWalker(root,NodeFilter.SHOW_TEXT),range=new Range(),alerts=[];
 for(let t;t=walk.nextNode();){
  const e=t.parentElement;
  if(!t.data.trim()||e.closest('svg,canvas,textarea,option,script,style')||!e.checkVisibility({opacityProperty:true,visibilityProperty:true}))continue;
  let total=0,block=0,culprits=new Set();
  for(let i=0;i<t.length;i++){
   if(!/[A-Za-z0-9]/.test(t.data[i]))continue;
   range.setStart(t,i);range.setEnd(t,i+1);
   const r=range.getBoundingClientRect(),x=(r.left+r.right)/2,y=(r.top+r.bottom)/2;
   if(r.width<1||r.height<4||x<0||y<0||x>=innerWidth||y>=innerHeight)continue;
   let clipped=false;
   for(let a=e;a;a=a.parentElement){
    const c=getComputedStyle(a),b=a.getBoundingClientRect();
    if((c.overflowX!='visible'&&(x<b.left||x>b.right))||(c.overflowY!='visible'&&(y<b.top||y>b.bottom))){clipped=true;break}
   }
   if(clipped)continue;
   total++;
   let top=document.elementFromPoint(x,y);
   if(!top||top.contains(e)||e.contains(top))continue;
   while(top&&!top.contains(e)){
    const c=getComputedStyle(top);
    if(c.opacity>0.7&&c.backgroundColor!=='rgba(0, 0, 0, 0)'&&(!c.backgroundColor.startsWith('rgba(')||parseFloat(c.backgroundColor.split(',').at(-1))>=.7)){
     block++;culprits.add(top.tagName+'.'+top.className);break
    }
    top=top.parentElement;
   }
  }
  if(block>=1)alerts.push({text:t.data.trim().slice(0,44),block,total,culprits:[...culprits]})
 }
 return alerts
}"""
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('*.html')):
  if not f.with_suffix('.json').exists() or (rev=='310' and 'control' in f.stem):continue
  dest=lab/(rev+'-'+f.stem+'.json')
  if dest.exists():continue
  r=dict(source=matches(f)['output'],cases=[])
  for w,h in [(568,320),(667,375),(720,360),(390,640),(1280,860)]:
   with application(b,f,w) as (tab,errors):
    p=tab()
    p.set_viewport_size(dict(width=w,height=h))
    p.wait_for_timeout(920)
    p.locator('canvas:visible').first.evaluate("c=>c.scrollIntoView({block:'center',behavior:'instant'})")
    p.wait_for_timeout(270)
    alerts=p.evaluate(check)
    if alerts:
     print(f.stem,w,alerts[:2],flush=True)
     p.screenshot(path=lab/(dest.stem+'.'+str(w)+'.jpg'),quality=93)
    r['cases'].append(dict(width=w,height=h,alerts=alerts,errors=errors))
  dest.write_text(json.dumps(r,indent=2))
 b.close()
