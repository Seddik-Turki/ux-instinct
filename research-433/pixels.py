from make import *
from check import browser,application,gesture,grips
js="""()=>{
 const c=ctx.getImageData(0,0,canvas.width,canvas.height);
 let n=0,bad=0;
 for(let y=4;y<height-4;y+=4)for(let x=4;x<width-4;x+=4){
  const point=[x+.5,y+.5],direction=ray(point);
  let dist=Infinity,target=null;
  for(const f of drawn){
   if(!f.screen.every((a,i)=>{
    const b=f.screen[(i+1)%f.screen.length];
    return (b[0]-a[0])*(point[1]-a[1])-(b[1]-a[1])*(point[0]-a[0])<=0;
   }))continue;
   const t=dot(sub(f.points[0],camera.eye),f.normal)/dot(direction,f.normal);
   if(t>0&&t<dist){dist=t;target=f}
  }
  if(!target||target.part==null||!target.seam)continue;
  const s=target.screen,mid=s.reduce((u,v)=>add(u,v),[0,0]).map(v=>v/s.length);
  const inner=s.map(v=>add(mid,mul(sub(v,mid),.80)));
  if(!inner.every((a,i)=>{
    const b=inner[(i+1)%inner.length];
    return (b[0]-a[0])*(point[1]-a[1])-(b[1]-a[1])*(point[0]-a[0])<=0;
  }))continue;
  const rgb=target.color.match(/[0-9]+/g).map(Number);
  if(rgb.length!==3||pixelRatio!==1)throw Error('Unexpected color or scale');
  n++;
  if(rgb.some((v,i)=>Math.abs(v-c.data[(y*c.width+x)*4+i])>6))bad++;
 }
 return {n,bad};
}"""
with browser() as b:
 d={}
 for k in ['initial','split']:
  with application(b,here/'cases'/(k+'.html'),1280) as (tab,errors):
   p=tab();p.wait_for_timeout(800)
   d[k]=[p.evaluate(js)]
   for spec in [grips[name]['left'],grips[name]['right']]+[[145 if dx>0 else 710,352,dx,0] for dx in [130,125,125,-280,-100]]:
    gesture(p,spec);p.wait_for_timeout(390);d[k].append(p.evaluate(js))
   assert not errors,errors
   print(k,d[k],flush=True)
 assert [v['n'] for v in d['initial']]==[v['n'] for v in d['split']]
 Path('pixels.json').write_text(json.dumps(d))
