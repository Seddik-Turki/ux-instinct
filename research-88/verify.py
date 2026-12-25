from study import *
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in (390,1280):
  p=b.new_page(offline=True,viewport=dict(width=w,height=850))
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto((root/'Results.html').as_uri())
  count=p.locator('#pick option').count()
  for i in range(count):
   p.select_option('#pick',index=i)
   for layout in ['mobile','img']:
    p.select_option('#layout',layout)
    assert p.locator('article').count()==3
    p.wait_for_function("()=>[...document.images].every(im=>im.complete&&im.naturalWidth>0)",timeout=3500)
    assert p.eval_on_selector_all('img','els=>els.map(x=>x.naturalWidth)')==[390 if layout=='mobile' else 1280]*3
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors,errors
  print(w,count,'trios checked')
  p.close()
 b.close()

