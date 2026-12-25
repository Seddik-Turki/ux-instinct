from pathlib import Path
import sys
lab=Path.cwd()
if 'previous' in sys.argv:sys.path.insert(0,str(lab.parent/'research-213'))
from views import *
import math
def lum(rgb):
 c=[v/255 for v in rgb]
 return sum(a*(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x,a in zip(c,[.2126,.7152,.0722]))
probe="""()=>{
 const canvas=document.querySelector('canvas').getBoundingClientRect(),labels=[];
 const walker=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);
 for(let t;t=walker.nextNode();){
  const e=t.parentElement,s=getComputedStyle(e);
  if(!t.textContent.trim()||e.closest('style,script,textarea,svg,canvas,select')||!e.checkVisibility({opacityProperty:true,visibilityProperty:true}))continue;
  const r=document.createRange();r.selectNodeContents(t);
  const color=s.webkitTextFillColor;
  if(!color.startsWith('rgb('))continue;
  let translucent=false;
  for(let a=e;a;a=a.parentElement)if(+getComputedStyle(a).opacity!==1)translucent=true;
  if(translucent)continue;
  for(let b of r.getClientRects()){
   if(b.height<5||b.width<5||b.left<0||b.right>innerWidth||b.top<0||b.bottom>innerHeight)continue;
   if(b.right<=canvas.left||b.left>=canvas.right||b.bottom<=canvas.top||b.top>=canvas.bottom)continue;
   labels.push({label:t.textContent.trim().slice(0,72),color,rect:[Math.floor(b.left),Math.floor(b.top),Math.ceil(b.right),Math.ceil(b.bottom)]})
  }
 }
 return labels
}"""
def snap(p):
 return Image.open(io.BytesIO(p.screenshot())).convert('RGB')
def capture(p):
 rows=p.evaluate(probe)
 if not rows:return []
 a=snap(p)
 style=p.add_style_tag(content='*{-webkit-text-fill-color:transparent!important;text-shadow:none!important}')
 bg=snap(p)
 style.evaluate('e=>e.remove()')
 b=snap(p)
 for item in rows:
  rect=item['rect']
  if ImageChops.difference(a.crop(rect),b.crop(rect)).getbbox():
   item['unstable']=True
   continue
  fg=lum([int(i) for i in re.findall(r'\d+',item['color'])][:3])
  ratios=[]
  for y in range(rect[1],rect[3]):
   for x in range(rect[0],rect[2]):
    before=a.getpixel((x,y));under=bg.getpixel((x,y))
    if max(abs(i-j) for i,j in zip(before,under))<3:continue
    lo,hi=sorted([fg,lum(under)])
    ratios.append((hi+.05)/(lo+.05))
  if ratios:
   item.update(pixels=len(ratios),minimum=round(min(ratios),2),low=sum(q<4.5 for q in ratios))
 return rows
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('show*.html')):
  if len(sys.argv)>1 and sys.argv[1] not in f.stem:continue
  dst=lab/(f.stem+('.previous' if lab!=root else '.overlay'))
  if dst.exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(source=matches(f)['output'],errors=errors)
   try:
    p=tab()
    p.wait_for_timeout(1000)
    for angle in ['default',*views]:
     if angle!='default':camera(p,f.stem,angle)
     r[angle]=capture(p)
   except Exception as e:r['issue']=repr(e)[:135]
   dst.write_text(json.dumps(r))
   print(f.stem,r.get('issue'),[(v['label'],v['minimum'],v['low']) for v in r.get('default',[]) if v.get('low',0)>10],flush=True)
 b.close()
