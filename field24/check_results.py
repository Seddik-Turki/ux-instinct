from playwright.sync_api import sync_playwright
from pathlib import Path as P
import sys
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport={'width':1280,'height':850})
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.goto(P(sys.argv[1]).resolve().as_uri())
 print(p.locator('#stats').inner_text())
 if sys.argv[1]=='Review.html':assert p.locator('main>details').count()==48
 p.select_option('#app','Accord')
 p.select_option('#model','gpt-6.1-sol')
 p.select_option('#rep','1')
 assert p.locator('main>details').count()==1
 p.locator('main summary').first.click()
 assert p.locator('main h3').count()==5
 p.set_viewport_size({'width':375,'height':720})
 assert p.evaluate("document.documentElement.scrollWidth<=innerWidth")
 p.click('#reset');assert not errors,errors
 print('PASS')
 b.close()

