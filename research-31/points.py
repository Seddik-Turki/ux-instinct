from hit import *
def center(c,want):
 return c.evaluate("""e=>{
 const w=e.width,h=e.height,d=e.getContext('2d').getImageData(0,0,w,h).data;
 const red=(x,y)=>{if(x<0||x>=w||y<0||y>=h)return false;const i=(y*w+x)*4;
 return d[i+3]>175&&d[i]>d[i+1]*1.68&&d[i]>d[i+2]*1.6&&d[i]>68};
 let all=[],sx=0,sy=0;
 for(let y=0;y<h;y++)for(let x=0;x<w;x++)if(red(x,y)){all.push([x,y]);sx+=x;sy+=y}
 if(!all.length)return null;
 sx/=all.length;sy/=all.length;
 const dist=([x,y])=>(sx-x)**2+(sy-y)**2;
 const [x,y]=all.reduce((a,b)=>dist(a)<dist(b)?a:b),box=e.getBoundingClientRect();
 const mask=[[0,0],[-6,0],[6,0],[0,-6],[0,6],[-10,0],[10,0],[0,-10],[0,10]].map(([dx,dy])=>red(Math.round(x+dx*w/box.width),Math.round(y+dy*h/box.height)));
 return {u:(x+.5)/w,v:(y+.5)/h,area:Math.round(all.length*box.width*box.height/(w*h)),mask}
 }""")
measure.__globals__['target']=center
if __name__=='__main__':
 results={}
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in [out/'axis-sol-control.html',out/'axis-sol-skill.html',root31/'pilot/axis-sol-skill.html']:
   if not f.exists():continue
   label=f.parent.parent.name+'-'+f.stem
   results[label]={}
   for w in [390,1280]:
    with application(b,f,w) as (tab,errors):
     m=measure(tab,w)
     m['errors']=errors
     if m.get('visible'):
      m['red_misses']=sum(r and i!=3 for r,i in zip(m['red']['mask'],m['selected']))
      m['outside_hits']=sum(not r and i==3 for r,i in zip(m['red']['mask'],m['selected']))
     results[label][w]=m
     print(label,w,m.get('battery_hits'),m.get('red',{}).get('area'),m.get('red_misses'),m.get('outside_hits'),flush=True)
  b.close()
 (root31/'points.json').write_text(json.dumps(results,indent=2))
