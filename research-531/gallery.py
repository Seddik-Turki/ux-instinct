from pathlib import Path
import base64,json
def enc(f):return 'data:image/jpeg;base64,'+base64.b64encode(f.read_bytes()).decode()
root=Path('../research-530/directed/selvedge')
keys=['sol-1-skill','astra-2-control','sol-2-control','astra-1-skill','sol-1-control','astra-1-control']
pairs=[]
for k in keys:
 p=Path('last' if k=='sol-1-control' else 'recheck',k+'.jpg')
 if not p.exists():p=Path('fix',k+'.jpg')
 r=json.loads(p.with_suffix('.json').read_text())
 assert r['focus'] and r['text'] and r['send']==[True,1] and r['overflow']==0
 print(k,r['390'],r['1280'])
 pairs.append([enc(root/('530-wardrobe-'+k+'-resize.2.jpg')),enc(p)])
Path('examples.html').write_text("""<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Selvedge · Rotation study</title>
<style>body{max-width:1390px;margin:4vw auto;background:#f9f6f1;color:#342125;font:16px/1.5 system-ui;padding:0 18px}h1{font:38px Georgia;margin:0}button{border:1px solid #775d61;color:inherit;padding:9px 16px;border-radius:6px;background:transparent;font:inherit;margin:0 6px 10px 0}button[aria-pressed=true]{background:#512837;color:white}main{display:grid;grid-template-columns:1fr 1fr;gap:18px}figure{margin:0}img{width:100%;box-shadow:0 3px 15px #2c1e211c}figcaption{margin:8px 0;font-weight:600}@media(max-width:1030px){main{grid-template-columns:1fr}body{max-width:680px}}</style>
<h1>After rotating the phone</h1><p>Look for the last line of the draft, Send and a message above it. Each pair shows one app before and after a local adjustment at 680 × 360.</p><nav aria-label="Example"></nav><main><figure><figcaption>Original</figcaption><img alt="Original landscape view"></figure><figure><figcaption>Local adjustment</figcaption><img alt="Adjusted landscape view"></figure></main><p>These screenshots are separate from the blind ballot. Neither model nor skill assignment is shown.</p>
<script>const pairs="""+json.dumps(pairs)+""";pairs.forEach((pair,i)=>{let b=document.createElement('button');b.textContent=i+1;b.onclick=()=>{document.querySelectorAll('button').forEach(t=>t.setAttribute('aria-pressed',t===b));document.querySelectorAll('img').forEach((im,j)=>im.src=pair[j])};document.querySelector('nav').append(b)});document.querySelector('button').click()</script></html>""",encoding='utf8')
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(offline=True)
 p.goto(Path('examples.html').resolve().as_uri())
 for w in [390,1440]:
  p.set_viewport_size(dict(width=w,height=880))
  for t in p.locator('button').all():
   t.click()
   assert p.evaluate("async()=>{await Promise.all([...document.images].map(i=>i.decode()));return [...document.images].every(i=>i.naturalWidth===680)&&document.documentElement.scrollWidth<=innerWidth}")
 b.close()

