from overlap import *
out=work/"outputs"
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in out.glob('*-recoverable.html'):
  verify(f)
  for w in (390,1280):
   path=f.with_suffix('.'+str(w))
   if path.exists():continue
   with application(b,f,w) as (tab,errors):
    p=tab()
    p.wait_for_timeout(850)
    d=p.evaluate("""()=>[...document.querySelectorAll('button,iframe,input,textarea,[role],nav,main,[id],.messages,.chat-log')].filter(e=>e.offsetWidth).map(e=>[e.localName,e.id,e.className,e.title||e.getAttribute('aria-label'),e.innerText?.slice(0,20)])""")
    status=dict(dom=d,errors=errors,overflow=p.evaluate('document.documentElement.scrollWidth>innerWidth'),frames=len(p.frames))
    p.screenshot(path=f.with_suffix('.'+str(w)+'.jpg'),quality=78)
    path.write_text(json.dumps(status))
    print(f.stem,w,status['overflow'],errors,status['frames'],flush=True)
 b.close()
