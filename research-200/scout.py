from common import *
def scout(b,f):
 for w in [1280,390]:
  dest=f.with_suffix('.'+str(w))
  if dest.exists():continue
  with application(b,f,w) as (tab,errors):
   p=tab()
   p.wait_for_timeout(800)
   d=dict(source=matches(f)['output'],text=p.locator('body').inner_text(),errors=errors)
   d['controls']=p.locator('button:visible,input:visible,textarea:visible,iframe:visible,[contenteditable]:visible,[tabindex]:visible,[role=tab]:visible,[role=button]:visible,select:visible').evaluate_all("es=>es.map(e=>[e.tagName,e.id,e.className,e.getAttribute('aria-label')||e.title,(e.innerText||e.value||'').slice(0,33)])")
   p.screenshot(path=f.with_suffix('.'+str(w)+'.jpg'),quality=88)
   dest.write_text(json.dumps(d))
   print(f.stem,w,len(d['controls']),errors,flush=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for _ in range(590):
  fs=list(out.glob('show*.json'))
  for f in fs:
   if f.with_suffix('.html').exists():scout(b,f.with_suffix('.html'))
  if len(fs)==8:break
  time.sleep(4)
 b.close()
for t in ['layout','sweep','costs']:
 subprocess.run([sys.executable,t+'.py'],check=True)
