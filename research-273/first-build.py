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
 ('  const x=p[0],y=p[1]-12;\n  if(y<9||y>H-25)return;',"""  const x=p[0];
  if(x<21||x>W-21)return;
  // Stay on the same vertical line as the exhibit. Keep the inventory available
  // when a clear direct association is impossible.
  const y=[0,6,12,18,24,30,36].map(d=>p[1]-12-d).find(v=>
    v>=15 && v<=H-25 && !occupied.some(([l,t,r,b])=>
     x+20>l && x-20<r && v+13>t && v-13<b));
  if(y===undefined)return;
  occupied.push([x-18,y-11,x+18,y+11]);"""),
 ('  order.forEach(i=>drawMarker(exhibits[i],i));',"""  const occupied=exhibits.map((e,i)=>{
    const [x,y]=project(e.x,0,e.z),r=e.radius*scale;
    return [x-r,y-scale*[2.65,3.26,2.87][i]*cp,x+r,y+r*sp];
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

