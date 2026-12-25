from common import *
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
 return d[k+3]>=180&&d[k+2]>94&&d[k+2]>d[k]+57&&d[k+2]>d[k+1]+32;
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
  if(d[k+3]<180||d[k+2]<=94||d[k+2]<=d[k]+57||d[k+2]<=d[k+1]+32)continue;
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
labels=['staircase','column','bench']
def settings(name):
 path=root/'adapters.json'
 return read(path).get(name,{}) if path.exists() else {}
def coords(p,name):
 p.wait_for_timeout(165)
 cfg=settings(name)
 if 'inputs' not in cfg:
  pos=p.locator('input[aria-label*="position" i]:visible')
  if pos.count()==6:cfg['inputs']='input[aria-label*="position" i]:visible'
  elif p.locator('input[type=number]:visible').count()==6:cfg['inputs']='input[type=number]:visible'
 if 'inputs' in cfg:
  values=p.locator(cfg['inputs']).evaluate_all("es=>es.map(e=>Number(e.value))")
  assert len(values)==6
  return [values[i:i+2] for i in [0,2,4]]
 text=p.locator('body').inner_text().lower().replace('−','-')
 result=[]
 for word in cfg.get('names',labels):
  blocks=[text[m.end():].split('\n\n')[0][:120] for m in re.finditer(r'\b'+word+r'\b',text)]
  if 'rows' in cfg:blocks=[p.locator(cfg['rows']).filter(has_text=re.compile(word,re.I)).first.inner_text().lower().replace('−','-')]
  candidates=[]
  for t in blocks:
   if 'rows' in cfg:t=t.split(word,1)[-1]
   sub=re.split(r'\b(?:staircase|column|bench)\b',t)[0]
   axes=re.findall(r'\b[xz]\s*[:=]?\s*([-+]?\d+(?:\.\d+)?)',sub)
   nums=re.findall(r'[-+]?\d+(?:\.\d+)?',sub)
   if len(axes)>=2:
    candidates=[axes[:2]]
    break
   if len(nums)>=2 and '×' not in sub and not re.search(r'\d\s*x\s*\d',sub):candidates.append(nums[:2])
  assert candidates,(word,blocks[:2])
  result.append([float(v) for v in candidates[0]])
 return result
def change(a,b,j):return [i for i in range(3) if a[i]!=b[i]]==[j]
