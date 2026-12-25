from later import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for k,m,arm in plan:
  f=out/f'{k}-{m.split("-")[-1]}-{arm}.html'
  deadline=time.monotonic()+400
  while not f.with_suffix('.json').exists():
   if time.monotonic()>deadline:raise TimeoutError
   time.sleep(2)
  matches(f)
  for w in (390,1280):
   with application(b,f,w) as (tab,errors):
    p=tab()
    p.wait_for_timeout(400)
    q=p.evaluate("""()=>[...document.querySelectorAll('button,textarea,nav,main,input,section,[role],[id]')].filter(x=>x.offsetWidth>0).map(x=>[x.localName,x.id,x.className,x.getAttribute('aria-label'),x.innerText?.slice(0,24)])""")
    status=dict(dom=q,errors=errors,overflow=p.evaluate('document.documentElement.scrollWidth>innerWidth'))
    f.with_suffix('.'+str(w)).write_text(json.dumps(status))
    p.screenshot(path=f.with_suffix('.'+str(w)+'.jpg'),quality=75)
    print(f.stem,w,status['overflow'],errors,flush=True)
 b.close()

