from common import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('show*.html')):
  if not f.with_suffix('.json').exists() or f.with_suffix('.dom').exists():continue
  matches(f)
  result={}
  for w in (1280,390):
   with application(b,f,w) as (tab,errors):
    p=tab()
    p.wait_for_timeout(640)
    p.screenshot(path=f.with_suffix('.'+str(w)+'.jpg'),quality=87)
    result[w]=dict(errors=errors,overflow=p.evaluate('document.documentElement.scrollWidth>innerWidth+1'),controls=p.evaluate("""()=>Array.from(document.querySelectorAll('button,textarea,input,[role=button],[role=tab],select,[contenteditable],iframe')).filter(x=>x.getClientRects().length).map(e=>[e.tagName,e.id,e.className,e.getAttribute('aria-label')||e.title||e.placeholder,(e.innerText||'').slice(0,45)])"""))
  f.with_suffix('.dom').write_text(json.dumps(result))
  print(f.stem,result[1280]['errors'],flush=True)
 b.close()


