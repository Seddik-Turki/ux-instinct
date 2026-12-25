from bilingual import *
from playwright.sync_api import sync_playwright
count=0
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in [390,1280]:
  p=b.new_page(viewport=dict(width=w,height=860))
  p.set_default_timeout(9200)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:120]))
  assert p.goto('http://127.0.0.1:48731/244/Review').ok
  for i in range(4):
   p.select_option('#trial',str(i))
   p.click('summary')
   order=p.evaluate('()=>[0,1].map(j=>records[index].id.split("-").slice(0,2).join("-")+"-"+records[index].id.split("-")[2+Number(j===sides[index])])')
   for j,name in enumerate(order):
    elem=p.locator('.shots figure').nth(j)
    for k,key in enumerate(['draft','sent']):
     path=lab/'language'/(name+'.'+key+'.png')
     if not path.exists():
      assert key=='sent' and elem.locator('img').count()==1 and 'Shift+Enter' in elem.inner_text()
      continue
     img=elem.locator('img').nth(k)
     assert base64.b64decode(img.get_attribute('src').split(',')[1])==path.read_bytes()
     img.click()
     assert p.locator('#bilingual dialog').is_visible()
     assert p.locator('#bilingual dialog img').get_attribute('src')==img.get_attribute('src')
     p.keyboard.press('Escape')
     assert not p.locator('#bilingual dialog').is_visible()
     count+=1
   assert not errors,errors
  p.close()
 b.close()
 Path('images.json').write_text(json.dumps(dict(count=count)))
 print(count)
