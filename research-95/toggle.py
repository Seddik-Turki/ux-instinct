import trials as t
from common import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for stem,t.cfg in read(root/'selectors.json').items():
  f=out/(stem+'.html')
  dest=f.with_suffix('.toggle')
  if dest.exists():continue
  with application(b,f,1280) as (tab,errors):
   p=t.start(tab)
   e=t.elem(p,'toggle')
   e.evaluate("""x=>{window.toggles=[]; for(let name of ['click','input','change'])x.addEventListener(name,()=>toggles.push([name,x.checked,x.getAttribute('aria-checked'),x.innerText]),true)}""")
   r={}
   for i in range(2):
    if i:e.press('Space')
    else:e.click()
    p.wait_for_timeout(550)
    r[str(i)]=p.evaluate("""()=>({toggles:toggles.splice(0),label:document.body.innerText.match(/\\b(?:Online|Offline)\\b/ig)?.slice(0,2)})""")
   dest.write_text(json.dumps(r))
   print(stem,r,flush=True)
 b.close()

