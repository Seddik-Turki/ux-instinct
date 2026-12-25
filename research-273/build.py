from pathlib import Path
import sys,json,hashlib
lab=Path.cwd()
src=lab.parent/'research-270'
sys.path.insert(0,str(src))
from common import *
f=src/'outputs/show1-astra-nudge.html'
assert matches(f)['output']=='1f43707ad6f447a722da22d735cd47668942c4053a0cf74c3923f969aca9d646'
raw=f.read_bytes().decode()
s=raw
for old,new in [
 ('function drawMarker(e,i){','function drawMarker(e,i,occupied){'),
 ('  const x=p[0],y=p[1]-12;\n  if(y<9||y>H-25)return;',"""  const options=[];
  for(const dx of [0,12,-12,24,-24,36,-36,48,-48,60,-60]){
    for(const dy of [0,6,12,18,24,30,36]){
      const x=p[0]+dx,y=p[1]-12-dy;
      if(x<21||x>W-21||y<18||y>H-25)continue;
      if(!occupied.some(([l,t,r,b])=>x+20>l&&x-20<r&&y+13>t&&y-13<b))
        options.push({x,y,cost:Math.hypot(dx,dy)+Math.abs(dx)*.25});
    }
  }
  if(!options.length)return;
  const {x,y,cost}=options.sort((a,b)=>a.cost-b.cost)[0];
  if(cost>14){
    ctx.save();
    ctx.strokeStyle="#587670";ctx.lineWidth=1;
    ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(p[0],p[1]);ctx.stroke();
    ctx.restore();
  }
  occupied.push([x-18,y-11,x+18,y+11]);"""),
 ('  order.forEach(i=>drawMarker(exhibits[i],i));',"""  const occupied=exhibits.map((e,i)=>{
    const [x,y]=project(e.x,0,e.z),r=e.radius*scale;
    return [x-r,y-scale*[3.05,3.26,2.87][i]*cp,x+r,y+r*sp];
  });
  if(gesture?.kind==="move"&&gesture.moved){
    const a=exhibits[gesture.i],p=project(a.x,0,a.z);
    const x=clamp(p[0],82,W-82),y=clamp(p[1]+scale*a.radius*sp+28,30,H-103);
    occupied.push([x-73,y-14,x+73,y+14]);
  }
  order.slice().sort((a,b)=>(b===selected)-(a===selected)).forEach(i=>drawMarker(exhibits[i],i,occupied));""")]:
 if "\r\n" in s:old,new=[v.replace("\n","\r\n") for v in [old,new]]
 assert s.count(old)==1,old
 s=s.replace(old,new)
for stem,html in [('original',raw),('adjusted',s)]:
 dest=lab/(stem+'.html')
 dest.write_bytes(html.encode())
 dest.with_suffix('.json').write_text(json.dumps(dict(output=sha(dest.read_bytes()))))

