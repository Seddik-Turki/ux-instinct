from common import *
from PIL import Image
import io
def locate(p):
 from component import measure
 c=p.locator('canvas:visible').first
 c.evaluate("c=>c.scrollIntoView({block:'center',behavior:'instant'})")
 p.wait_for_timeout(290)
 d=c.evaluate(measure)
 return [*d['center'][:2],d['total']] if d['center'] else None
def scout(p,f,w,errors):
 p.wait_for_timeout(820)
 d=dict(source=matches(f)['output'],text=p.locator('body').inner_text(),errors=errors,overflow=p.evaluate('document.documentElement.scrollWidth>innerWidth+1'))
 d['controls']=p.locator('button:visible,[role=button]:visible,input:visible,[contenteditable=true]:visible,select:visible,[tabindex]:visible').evaluate_all("es=>es.map(e=>[e.tagName,e.id,e.className,e.getAttribute('aria-label')||e.title,(e.innerText||e.value||'').slice(0,45)])")
 d['point']=locate(p) if p.locator('canvas:visible').count() else None
 p.screenshot(path=f.with_suffix('.'+str(w)+'.jpg'),quality=88)
 f.with_suffix('.'+str(w)).write_text(json.dumps(d))
 print(f.stem,w,d['point'],errors[:1],flush=True)
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in out.glob('show*.html'):
   if not f.with_suffix('.json').exists():continue
   matches(f)
   for w in [1280,390,320,600,768]:
    if f.with_suffix('.'+str(w)).exists():continue
    with application(b,f,w) as (tab,errors):scout(tab(),f,w,errors)
  b.close()
