from pathlib import Path
from playwright.sync_api import sync_playwright
def test_report(b,root,w):
 p=b.new_page(offline=True,viewport=dict(width=w,height=900))
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.set_default_timeout(3000)
 p.goto((root/'Results.html').as_uri())
 count=p.locator('#app option').count()
 for i in range(count):
  p.select_option('#app',str(i))
  for name,x in [('mobile',390),('wide',1280)]:
   p.click('#'+name)
   p.wait_for_function("x=>Array.from(document.images).every(im=>im.complete&&im.naturalWidth===x)",arg=x)
   p.select_option('#base','control')
   p.wait_for_function("()=>document.images[0].complete&&document.images[0].naturalWidth>0")
   p.locator('#slider').press('Home')
   assert p.locator('#slider').input_value()=='0'
   p.locator('#slider').press('End')
   assert p.locator('#slider').input_value()=='100'
   assert p.locator('#rows tr').count()>=8
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
   p.check('#diff')
   assert p.evaluate("Array.from(document.querySelectorAll('#rows tr')).every(tr=>tr.cells[1].innerText!==tr.cells[2].innerText)")
   p.uncheck('#diff')
 assert not errors,errors
 p.close()
 return count
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for w in (390,1280):print(w,test_report(b,Path(__file__).resolve().parent,w))
  b.close()

