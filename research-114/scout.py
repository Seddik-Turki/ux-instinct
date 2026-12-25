from common import *
def scout(tab,p,f,w,errors):
 p.wait_for_timeout(820)
 c=p.locator('canvas').first
 d=dict(box=c.bounding_box(),text=p.locator('body').inner_text(),buttons=p.locator('button').evaluate_all("bs=>bs.map(b=>[b.innerText,b.title,b.getAttribute('aria-label')])"),errors=errors,overflow=p.evaluate('document.documentElement.scrollWidth>innerWidth'))
 d['points']=c.evaluate("""e=>{
 const b=e.getBoundingClientRect(),x=document.createElement('canvas');x.width=b.width;x.height=b.height;
 const ctx=x.getContext('2d');ctx.drawImage(e,0,0,x.width,x.height);
 const data=ctx.getImageData(0,0,x.width,x.height).data;
 const groups=[[],[],[]];
 for(let i=0;i<data.length;i+=8){const r=data[i],g=data[i+1],a=data[i+2];let j=a>g+28&&a>r+46?0:r>g+52&&r>a+25&&Math.abs(g-a)<45?1:r>g+20&&g>a+47?2:-1;
 if(j>=0&&data[i+3]>140)groups[j].push([i/4%x.width,(i/4/x.width)|0])}
 return groups.map(G=>{if(!G.length)return null;const xs=G.map(o=>o[0]).sort((a,b)=>a-b),ys=G.map(o=>o[1]).sort((a,b)=>a-b);return [Math.round(b.x+xs[G.length>>1]),Math.round(b.y+ys[G.length>>1]),G.length]})}""")
 p.screenshot(path=f.with_suffix('.'+str(w)+'.jpg'),quality=80)
 f.with_suffix('.'+str(w)).write_text(json.dumps(d))
 print(f.stem,w,d['points'],errors,flush=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in out.glob('stage*.html'):
  if not f.with_suffix('.json').exists():continue
  matches(f)
  for w in [1280,390]:
   if f.with_suffix('.'+str(w)).exists():continue
   with application(b,f,w) as (tab,errors):scout(tab,tab(),f,w,errors)
 b.close()
