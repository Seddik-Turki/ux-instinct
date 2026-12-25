from playwright.sync_api import sync_playwright
from pathlib import Path
import re
root=Path(__file__).resolve().parent
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in (390,1280):
  p=b.new_page(offline=True,viewport={'width':w,'height':860})
  errs=[]
  p.on('pageerror',lambda e:errs.append(str(e)[:120]))
  p.set_default_timeout(4500)
  p.goto((root/'Resume.html').as_uri())
  for i in (0,1):
   p.select_option('#trial',str(i))
   for j,label in enumerate('AB'):
    p.click('#solo'+label)
    f=p.locator('iframe').nth(j).content_frame
    x=f.locator('textarea').last
    x.fill('Red triangles')
    x.press('Home')
    for _ in range(4):x.press('ArrowRight')
    x.evaluate("e=>e.dataset.old='1'")
    p.wait_for_timeout(1200)
    p.click('[data-reopen="'+label+'"]')
    f.locator('textarea:not([data-old])').last.wait_for()
    p.wait_for_timeout(350)
    assert x.input_value()=='Red triangles',(i,j,w)
    hit=f.get_by_role('button',name=re.compile('continue|resume',re.I)).first
    arm=p.evaluate("j=>j===sides[index]",j)
    if arm:
     hit.click()
     p.keyboard.insert_text('and blue ')
     assert x.input_value()=='Red and blue triangles',x.input_value()
  assert not errs,errs
  p.close()
  print('OK',w)
 b.close()
