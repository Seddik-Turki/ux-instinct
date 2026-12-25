from pathlib import Path
import sys,base64
sys.path.insert(0,str(Path('../research-355').resolve()))
from workflow import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport=dict(width=1280,height=860))
 p.set_default_timeout(6400)
 assert p.goto('http://127.0.0.1:48731/360/Review').ok
 results=[]
 for i,l in enumerate('AB'):
  p.click('#solo'+l)
  fixed=p.evaluate('sides[index]')==i
  p.click('#compareSize')
  p.click('#look'+l)
  for k in ['lineBefore','lineReturn','lineFocus']:
   p.select_option('#lookWidth',k)
   p.evaluate("document.getElementById('photo').decode()")
   src=p.locator('#photo').get_attribute('src')
   assert base64.b64decode(src.split(',')[1])==Path(('guard' if fixed else 'raw')+'.'+k+'.jpg').read_bytes()
  p.click('#exitLook')
  with p.context.expect_page() as e:p.get_by_role('button',name='Open '+l+' in a new tab').click()
  q=e.value
  q.wait_for_load_state()
  q.wait_for_timeout(820)
  z=q.locator('iframe').first.content_frame
  t=z.frame_locator('iframe.prose-frame:visible').locator('#input')
  sc=z.frame_locator('iframe.prose-frame:visible').locator('#paper')
  t.click()
  t.press('Control+Home')
  q.keyboard.insert_text(' '.join('More paper for the press.' for i in range(260)))
  q.wait_for_timeout(600)
  t.press('Control+Home')
  for _ in range(38):t.press('ArrowDown')
  t.press('Home');t.press('Shift+End')
  q.wait_for_timeout(440)
  offset=sc.evaluate('e=>e.scrollTop')
  assert offset>100
  z.locator('#tab-city').click()
  q.wait_for_timeout(620)
  z.locator('#tab-river').click()
  q.wait_for_timeout(680)
  back=sc.evaluate('e=>e.scrollTop')
  results.append([l,offset,back])
  print(l,offset,back)
  assert (abs(offset-back)<35)==fixed
  q.close()
 Path('live.json').write_text(json.dumps(results))
 b.close()
