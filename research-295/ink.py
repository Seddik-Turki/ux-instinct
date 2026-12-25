from common import *
from PIL import Image,ImageChops
import io
f=out/'show2-sol-control.html'
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in [390,320,600,768,1280]:
  with application(b,f,w) as (tab,errors):
   p=tab()
   p.wait_for_timeout(700)
   assert p.locator('.cover-title em').count()==3
   for i in range(3):
    t=p.locator('.cover-title').nth(i)
    t.scroll_into_view_if_needed()
    p.wait_for_timeout(320)
    # Keep typesetting and transforms identical, measure only paint changes.
    def shot(a,c):
     t.evaluate("""(t,[a,c])=>{t.style.visibility=a;t.querySelector("em").style.visibility=c}""",[a,c])
     return Image.open(io.BytesIO(p.screenshot(animations='disabled'))).convert('RGB')
    off=shot('hidden','hidden')
    top=shot('visible','hidden')
    bottom=shot('hidden','visible')
    orig=shot('visible','visible')
    def mask(im):
     return ImageChops.difference(off,im).convert('L').point(lambda v:255 if v>=32 else 0)
    a,c=map(mask,[top,bottom])
    overlap=ImageChops.darker(a,c).histogram()[255]
    rows.append(dict(width=w,cover=i,first=a.histogram()[255],second=c.histogram()[255],intersection=overlap,source=matches(f)['output']))
    assert not errors
   print(w,[(r['first'],r['second'],r['intersection']) for r in rows[-3:]],flush=True)
 b.close()
Path('ink.json').write_text(json.dumps(rows,indent=2))
