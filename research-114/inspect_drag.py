from navigation import *
f=out/'stage2-astra-control.html'
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 with application(b,f,1280) as (tab,errors):
  p=setup(tab)
  move(p,*points(f))
  print(coordinates(p),p.locator('body').inner_text(),name_button(p).inner_text())
 b.close()
