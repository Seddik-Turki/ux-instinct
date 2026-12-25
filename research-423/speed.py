from probe import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])
 with application(b,out/'show1-astra-nudge.html',1280) as (tab,errors):
  start=time.monotonic()
  p=tab()
  p.locator('#chatTab').click()
  p.screenshot(path='cpu.jpg',timeout=30000)
  print(time.monotonic()-start,errors)
 b.close()
