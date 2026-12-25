from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-284'))
from test import *
sizes=[(568,320),(667,375),(720,360),(844,390),(915,412),(1024,480),(390,640)]
measure="""c=>{
const b=c.getBoundingClientRect(),w=Math.floor(b.width),h=Math.floor(b.height);
const copy=document.createElement('canvas');copy.width=w;copy.height=h;
const x=copy.getContext('2d');
x.drawImage(c,0,0,w,h);
const d=x.getImageData(0,0,w,h).data,pts=[],rows=[new Int32Array(w+1),new Int32Array(w+1)];
let open=0,inside=0,best=0,blocked={},sx=0,sy=0;
let main=[],seen=new Uint8Array(w*h);
function blue(i){
 const k=i*4;
 return d[k+3]>=180&&d[k+2]>145&&d[k+2]>d[k]+39&&d[k+2]>d[k+1]+18;
}
for(let index=0;index<w*h;index++){
 if(seen[index]||!blue(index))continue;
 const queue=[index];seen[index]=1;
 for(let m=0;m<queue.length;m++){
  const v=queue[m];
  for(const z of [v-w,v+w,v-1,v+1]){
   if(z<0||z>=w*h||seen[z]||Math.abs(z%w-v%w)>1||!blue(z))continue;
   seen[z]=1;queue.push(z);
  }
 }
 if(queue.length>main.length)main=queue;
}
seen.fill(0);for(let z of main)seen[z]=1;
for(let j=0;j<h;j++){
 let row=rows[j%2],prev=rows[1-j%2];row.fill(0);
 for(let i=0;i<w;i++){
  if(!seen[j*w+i])continue;const k=(j*w+i)*4;
  if(d[k+3]<180||d[k+2]<=145||d[k+2]<=d[k]+39||d[k+2]<=d[k+1]+18)continue;
  let u=Math.floor(b.left+i+.5),v=Math.floor(b.top+j+.5);
  sx+=u;sy+=v;
  let a=null;
  if(u>=0&&v>=0&&u<innerWidth&&v<innerHeight){
   inside++;a=document.elementFromPoint(u,v);
   if(a===c){
    open++;row[i+1]=1+Math.min(row[i],prev[i],prev[i+1]);best=Math.max(best,row[i+1])
   }else{const tag=a?.closest('button,[role=button],nav')?.tagName||a?.tagName||'none';blocked[tag]=(blocked[tag]||0)+1}
  }
  pts.push([u,v,a===c])
 }
}
const total=pts.length;
let center=null,min=Infinity;
for(let point of pts){
 const dist=(point[0]-sx/total)**2+(point[1]-sy/total)**2;
 if(dist<min){min=dist;center=point}
}
return {total,inside,open,best,blocked,center,w,h}
}"""
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('show*.html')):
  for w,h in sizes:
   dest=lab/'connected'/(f.stem+'.'+str(w)+'.json')
   if dest.exists():continue
   with application(b,f,w) as (tab,errors):
    p=tab()
    p.set_default_timeout(4800)
    p.set_viewport_size(dict(width=w,height=h))
    p.wait_for_timeout(950)
    r=dict(source=matches(f)['output'],errors=errors,width=w,height=h)
    try:
     c=p.locator('canvas:visible').first
     c.evaluate("c=>c.scrollIntoView({block:'center',inline:'center',behavior:'instant'})")
     p.wait_for_timeout(460)
     s=r['mask']=c.evaluate(measure)
     p.screenshot(path=dest.with_suffix('.jpg'),quality=90)
     if s['center'] and s['center'][2]:
      r['before']=coords(p,f.stem)
      p.mouse.click(*s['center'][:2])
      r['picked']=coords(p,f.stem)
      r['after']=press(p,f.stem,'ArrowRight')
      r['moved']=r['before']==r['picked'] and change(r['picked'],r['after'],1)
    except Exception as e:r['issue']=repr(e)[:170]
    dest.write_text(json.dumps(r))
    print(f.stem,w,r.get('mask',{}).get('best'),r.get('moved'),r.get('issue'),flush=True)
 b.close()
