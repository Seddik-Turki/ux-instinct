from build import *
js="""window.runView=(angle,close)=>{
 yaw=angle;
 if(close){exhibits[1].x=exhibits[0].x+2.55;exhibits[1].z=exhibits[0].z;}
 draw();
 const mask=document.createElement("canvas");mask.width=W;mask.height=H;
 const m=mask.getContext("2d",{willReadFrequently:true});
 for(const h of window.parts)m.fill(h.p);
 const badges=window.badges.map(([id,x,y])=>{
 const pixels=m.getImageData(Math.round(x)-17,Math.round(y)-10,34,20).data;
 let covered=0;
 for(let i=3;i<pixels.length;i+=4)if(pixels[i]>120)covered++;
 return {id,x,y,covered,hit:hit(x,y)};
 });
 let conflicts=0;
 badges.forEach((a,i)=>badges.slice(i+1).forEach(b=>{if(Math.abs(a.x-b.x)<36&&Math.abs(a.y-b.y)<22)conflicts++}));
 return {badges,conflicts};
};
"""
results=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for stem in ['original','adjusted']:
  s=get(lab/(stem+'.html'))
  k='  for(const i of order){'
  p=s.index(k,s.index('const order=[0,1,2]'))
  t=s.index('  }',p)+3
  s=s[:t]+'\n window.parts=hitShapes.slice();window.badges=[];\n'+s[t:]
  s=s.replace('  const h=new Path2D();h.rect(x-18','  window.badges.push([i,x,y]);const h=new Path2D();h.rect(x-18')
  s=s.replace('function drawMarker(',js+'function drawMarker(')
  f=lab/('probe-'+stem+'.html')
  f.write_bytes(s.encode())
  f.with_suffix('.json').write_text(json.dumps(dict(output=sha(f.read_bytes()))))
  for w in [320,390,768,1280]:
   with application(b,f,w) as (tab,errors):
    p=tab()
    p.wait_for_timeout(800)
    for close in [False,True]:
     for i,angle in enumerate([.55,0,.8,1.57,2.5,3.14,4.71,5.5]):
      d=p.evaluate('([angle,close])=>window.runView(angle,close)',[angle,close])
      results.append(dict(version=stem,w=w,near=close,i=i,**d))
      if i in [0,3] and w==390:p.screenshot(path=lab/f'{stem}-{close}-{i}.jpg',quality=90)
    assert not errors,errors
  g=[r for r in results if r['version']==stem]
  print(stem,len(g),sum(len(r['badges']) for r in g),sum(r['conflicts'] for r in g),sum(b['covered']>=12 for r in g for b in r['badges']),sum(b['id']!=b['hit'] for r in g for b in r['badges']),flush=True)
 b.close()
(lab/'measurements.json').write_text(json.dumps(results))
