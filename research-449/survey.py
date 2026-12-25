from common import *
dest=root/'survey';dest.mkdir(exist_ok=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])
 for f in sorted(out.glob('*.html')):
  n=f.stem
  if sys.argv[1:] and n not in sys.argv[1:]:continue
  if not f.with_suffix('.json').exists() or (dest/(n+'.json')).exists():continue
  meta=matches(f)
  try:extra.wrap(get(f))
  except AssertionError:print(n,'review markup',flush=True);continue
  print(n,flush=True)
  fields={}
  for w in [1280,390,680]:
   with application(b,f,w) as (tab,errors):
    p=tab();p.wait_for_timeout(1100)
    p.screenshot(path=dest/(n+'.'+str(w)+'.jpg'),quality=83,timeout=18000)
    row=fields[w]={'image':sha((dest/(n+'.'+str(w)+'.jpg')).read_bytes()),'legibility':[frame.evaluate(get(root/'legibility.js')) for frame in p.frames],'errors':errors,'overflow':p.evaluate('document.documentElement.scrollWidth-innerWidth'),'frames':[]}
    row['duplicateIDs']=[frame.evaluate("""()=>{const byId=new Map;for(const e of document.querySelectorAll('[id]')){if(!e.id)continue;if(!byId.has(e.id))byId.set(e.id,[]);byId.get(e.id).push(e.localName)}return [...byId].filter(([k,v])=>v.length>1)}""") for frame in p.frames]
    if w==1280:
     row['controls']=p.evaluate("""()=>Array.from(document.querySelectorAll('input,button,select,textarea,iframe,[role=slider],[role=log],.messages,.thread,canvas')).map(e=>[e.tagName,e.id,e.className,e.title||e.getAttribute('aria-label')||e.textContent.trim().slice(0,24),e.type,e.getClientRects().length]).filter(r=>r[3]||r[1]||r[0]==='IFRAME')""")
    for frame in p.frames:
     row['frames'].append(frame.evaluate("""()=>[document.title,[...document.querySelectorAll('canvas,svg[viewBox]:not(button *),input,textarea,button,iframe,[role=button],[contenteditable]')].filter(e=>e.getClientRects().length).map(e=>[e.tagName,e.id,e.className,e.title,e.placeholder,e.getAttribute('aria-label'),e.innerText?.slice(0,22)])]"""))
  (dest/(n+'.json')).write_text(json.dumps(fields))
 b.close()


