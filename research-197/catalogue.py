from exercise import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 f=out/'show2-sol-control.html'
 with application(b,f,640) as (tab,errors):
  p=tab()
  for key,text in [('home','Aggregating anemone'),('other','Moonflower')]:
   interact(p,key,f.stem)
   t=p.get_by_text(text,exact=True).first
   t.evaluate("e=>e.scrollIntoView({block:'center'})")
   p.wait_for_timeout(600)
   t.locator('../../..').screenshot(path=str(root/(key+'.jpg')))
 b.close()
