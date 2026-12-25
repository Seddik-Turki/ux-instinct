from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport=dict(width=1280,height=920));p.set_default_timeout(6000)
 p.on('pageerror',lambda e:print(str(e)[:140]))
 r=p.goto('http://127.0.0.1:48731/507/Review')
 print(r.status)
 p.wait_for_timeout(650)
 for w in (1280,390):
  p.set_viewport_size(dict(width=w,height=920))
  p.wait_for_timeout(350)
  print(w,p.evaluate('document.documentElement.scrollWidth'),p.locator('#first img').count())
  p.screenshot(path=f'smoke{w}.jpg',quality=76)
 b.close()
