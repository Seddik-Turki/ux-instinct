from pathlib import Path
import sys,re
base=Path.cwd()
sys.path.insert(0,str(Path('../research-370').resolve()))
from rotate import *
n='show2-astra-nudge'
src=out/(n+'.html')
meta=matches(src)
target=base/'clean.html'
def fix(raw):
 raw,count=re.subn(rb'(?<!map\()\bproject(?==\x27foldline|\+key|\.length|\))',b'storagePrefix',raw)
 assert count==7,count
 return raw
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  with application(b,src,1280) as (tab,errors):
   p=tab();p.wait_for_timeout(650)
   p.locator('button#viewPlan').click();p.wait_for_timeout(780)
   blocked=not p.frame_locator('#chatFrame').locator('input,textarea').count()
   print(blocked,errors,flush=True)
   assert blocked and errors==["Identifier 'project' has already been declared"]
   src.with_suffix('.startup').write_text(json.dumps(dict(source=meta['output'],errors=errors,blocked=blocked)))
  target.write_bytes(fix(src.read_bytes()))
  d=dict(source=meta['output'],output=sha(target.read_bytes()))
  target.with_suffix('.json').write_text(json.dumps(d))
  with application(b,target,1280) as (tab,errors):
   p=tab();p.wait_for_timeout(960)
   p.screenshot(path='initial.jpg')
   p.locator('button#viewPlan').click();p.wait_for_timeout(1000)
   p.screenshot(path='plan.jpg')
   print(p.locator('body').inner_text()[:230],errors)
   for frame in p.frames[1:]:print(frame.locator('textarea,input,button').evaluate_all('es=>es.map(e=>[e.tagName,e.id])'))
   d['errors']=errors
   target.with_suffix('.json').write_text(json.dumps(d))
  b.close()
