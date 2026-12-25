from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in [1280,390]:
  p=b.new_page(viewport=dict(width=w,height=800))
  p.goto('http://127.0.0.1:48731/89/Review')
  p.click('#design button:first-child')
  p.screenshot(path='private/check'+str(w)+'.png',clip=dict(x=0,y=0,width=w,height=280 if w>500 else 445))
  p.close()
 b.close()
