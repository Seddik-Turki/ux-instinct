from pathlib import Path
s=Path('compare.py').read_text(encoding='utf8')
s=s.replace("for model in models:","for model in models[1:]:").replace("'Review.html'","'mock.html'")
exec(s)
s=Path('mock.html').read_text(encoding='utf8')
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in [1280,390,320]:
  p=b.new_page(viewport=dict(width=w,height=860))
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.route('**/*',lambda r:r.fulfill(body=s,content_type='text/html'))
  p.goto('http://127.0.0.1/')
  p.add_script_tag(path='../review-hub/submit.js')
  p.wait_for_timeout(1500)
  print(w,errors,p.locator('.goFull').count(),p.evaluate('document.documentElement.scrollWidth'),flush=True)
  p.screenshot(path='demo'+str(w)+'.jpg',quality=81)
  p.close()
 b.close()
