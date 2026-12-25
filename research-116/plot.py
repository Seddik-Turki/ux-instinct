from pathlib import Path
import json,html
p=Path('Arrows.html')
s="""<!DOCTYPE html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>How straight is Up?</title>
<style>body{max-width:900px;margin:5vh auto;padding:0 5vw;background:#f7f7f3;color:#152b2c;font:17px/1.5 system-ui}h1{font-size:clamp(34px,6vw,60px);letter-spacing:-.035em;line-height:1.1;margin:.4em 0}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(330px,100%),1fr));gap:18px}article{background:white;border:1px solid #dce4dc;padding:18px 22px;border-radius:14px}h2{margin:0;font-size:19px}svg{width:100%;max-height:240px}b{font-size:14px;letter-spacing:.05em}small{display:block;color:#425855}footer{padding:20px 0}p{max-width:68ch}button{font:inherit;border-radius:8px;padding:7px 16px;background:white;border:1px solid #adc0bb;cursor:pointer}button[aria-pressed=true]{background:#193e38;color:white}</style>
<b>UX INSTINCT &nbsp;/&nbsp; KEYBOARD STUDY</b><h1>How straight is Up?</h1><p>Each line shows where a blue object moved after four presses of ↑ in perspective view. A vertical line means the object stayed in the same screen column.</p>
<p><button aria-pressed=true>Equal rise</button> <button aria-pressed=false>Actual pixels</button></p><main>"""
for n,name in [(113,'Soundcheck'),(114,'Bayline')]:
 for arm,title,color in [('control','Without skill','#b44826'),('nudge','With skill','#007568')]:
  files=sorted(Path('.').glob(str(n)+'*-'+arm+'.direction'))
  assert len(files)==4
  lines=''
  vals=[]
  for f in files:
   d=json.loads(f.read_text())
   x,y=d['Left']['xy'][:2]
   a,b=d['Up']['xy'][:2]
   dx=a-x
   dy=y-b
   assert dy>0
   vals.append(abs(dx)/dy)
   lines+=f'<g data-x="{dx}" data-y="{dy}"><path stroke="{color}" stroke-opacity=".58" stroke-width="3"/><circle fill="{color}" r="4"/><title>Sideways {dx} px, up {dy} px</title></g>'
  s+=f'<article><small>{name} · 4 builds</small><h2>{title}</h2><svg viewBox="-160 -165 320 190" role="img" aria-label="Mean sideways drift {sum(vals)/4:.0%}"><path stroke="#d6dfdb" stroke-dasharray="4 5" d="M0 10V-155 M-150 0H150 M-150 -120H150"/>{lines}<circle r="5" fill="#18322d"/></svg><strong>{sum(vals)/4:.0%}</strong> mean sideways drift</article>'
s+="""</main><footer><small>Equal rise scales every movement to the same height. Actual pixels uses the same scale across builds. Hover over a line for the raw change. Identical paths overlap. Drift is horizontal movement divided by vertical movement, averaged across four builds. Positions use median blue pixels, which can shift with lighting or occlusion. These were exploratory tests on two briefs using Astra 6.3 and Sol 6.2. They do not measure design preference.</small></footer>
<script>let groups=[...document.querySelectorAll('g')],buttons=[...document.querySelectorAll('button')],scale=120/Math.max(...groups.map(g=>Math.max(+g.dataset.y,Math.abs(g.dataset.x))));function draw(i){buttons.forEach((b,j)=>b.setAttribute('aria-pressed',i==j));for(let g of groups){let k=i?scale:120/g.dataset.y,x=g.dataset.x*k,y=-g.dataset.y*k;g.querySelector('path').setAttribute('d','M0 0L'+x+' '+y);let c=g.querySelector('circle');c.setAttribute('cx',x);c.setAttribute('cy',y)}}buttons.forEach((b,i)=>b.onclick=()=>draw(i));draw(0)</script></html>"""
p.write_text(s,encoding='utf8')
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in [390,1280]:
  t=b.new_page(viewport=dict(width=w,height=900))
  t.goto(p.resolve().as_uri())
  assert t.locator('g path[d]').count()==16
  t.get_by_text('Actual pixels',exact=True).click()
  assert t.evaluate('document.documentElement.scrollWidth<=innerWidth')
  t.close()
 b.close()

