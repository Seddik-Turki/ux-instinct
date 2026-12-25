from overlap import *
dest=work.parent/'research-105'/'outputs'
def buttons(p):
 return p.locator('button:visible,summary:visible,[role=button]:visible').evaluate_all("es=>es.map(e=>[e.id,e.className,e.textContent.trim().slice(0,48),e.disabled])")
with sync_playwright() as pw:
 browser=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if not name.endswith(sys.argv[1]):continue
  t.cfg=cfg[name]
  f=item(name)
  verify(f)
  with application(browser,f,1280) as (tab,errors):
   p=t.start(tab)
   r=dict(errors=errors)
   r['before']=buttons(p)
   t.prepend(p,'note',a+' ')
   t.prepend(p,'msg',b)
   t.wait(p,1600)
   r['text']=snap(p)
   btn=p.locator('button:visible').filter(has_text=re.compile('version|history',re.I)).first
   if btn.count():
    btn.click()
    t.wait(p,520)
    r['after']=buttons(p)
    r['visible']=p.locator('body').inner_text()[-230:]
   (dest/(name+'.ui')).write_text(json.dumps(r))
 browser.close()
