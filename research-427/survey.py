from common import *
dest=root/'survey';dest.mkdir(exist_ok=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])
 for f in sorted(out.glob('*.html')):
  n=f.stem
  if not f.with_suffix('.json').exists() or (dest/(n+'.json')).exists():continue
  meta=matches(f)
  print(n,flush=True)
  fields={}
  for w in [1280,390,680]:
   with application(b,f,w) as (tab,errors):
    p=tab();p.wait_for_timeout(1100)
    p.screenshot(path=dest/(n+'.'+str(w)+'.jpg'),quality=83,timeout=18000)
    row=fields[w]={'errors':errors,'overflow':p.evaluate('document.documentElement.scrollWidth-innerWidth'),'frames':[]}
    for frame in p.frames:
     row['frames'].append(frame.evaluate("""()=>[document.title,[...document.querySelectorAll('canvas,svg[viewBox]:not(button *),input,textarea,button,iframe,[role=button],[contenteditable]')].filter(e=>e.getClientRects().length).map(e=>[e.tagName,e.id,e.className,e.title,e.placeholder,e.getAttribute('aria-label'),e.innerText?.slice(0,22)])]"""))
  (dest/(n+'.json')).write_text(json.dumps(fields))
 b.close()

