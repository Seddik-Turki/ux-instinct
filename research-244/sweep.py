from common import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('*.html')):
  dest=f.with_suffix('.sweep')
  if dest.exists():continue
  with application(b,f,1280) as (tab,errors):
   p=tab()
   p.wait_for_timeout(800)
   rows=[]
   widths=sorted(set([320,360,375,390,414,600,601,607,608,620,640,641,768,769,900,1024,1280,*range(320,1025,16)]))
   for w in widths:
    p.set_viewport_size(dict(width=w,height=860))
    p.wait_for_timeout(70)
    over=p.evaluate("document.documentElement.scrollWidth-innerWidth")
    if over>1:
     p.wait_for_timeout(400)
     over=p.evaluate("document.documentElement.scrollWidth-innerWidth")
    rows.append([w,over])
   dest.write_text(json.dumps(dict(source=matches(f)['output'],errors=errors,rows=rows)))
   print(f.stem,[(w,g) for w,g in rows if g>1][:12],flush=True)
 b.close()
