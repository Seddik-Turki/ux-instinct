from common import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport=dict(width=1280,height=860))
 p.goto('http://127.0.0.1:48731/186/Review')
 p.select_option('#trial','3')
 p.click('#design button:last-child')
 p.wait_for_timeout(1200)
 for i in range(2):
  f=p.locator('#panels>section>iframe').nth(i).content_frame
  print(f.locator('html').evaluate("""e=>[innerWidth,e.scrollWidth,[...document.querySelectorAll('body *')].filter(n=>n.getBoundingClientRect().right>innerWidth+1).slice(0,6).map(x=>[x.tagName,x.id,x.className,x.getBoundingClientRect().right])]"""))
 b.close()
