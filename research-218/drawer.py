from test import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 f=out/'show2-astra-control.html'
 data=[]
 for w in [390,607,800]:
  with application(b,f,w) as (tab,errors):
   p=tab()
   p.wait_for_timeout(900)
   p.mouse.move(20,80)
   p.mouse.wheel(430,0)
   p.wait_for_timeout(650)
   data.append(p.evaluate("()=>[innerWidth,document.documentElement.scrollWidth,scrollX,getComputedStyle(document.body).overflowX,document.querySelector('aside').getBoundingClientRect().x]"))
 b.close()
 print(data)
 Path('drawer.json').write_text(json.dumps(data))
