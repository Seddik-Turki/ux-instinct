from playwright.sync_api import sync_playwright
from pathlib import Path
import json
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport=dict(width=1280,height=860))
 results=[]
 p.set_default_timeout(6500)
 assert p.goto('http://127.0.0.1:48731/353/Review').ok
 for i,l in enumerate('AB'):
  p.click('#solo'+l)
  fixed=p.evaluate('sides[index]')==i
  with p.context.expect_page() as e:p.get_by_role('button',name='Open '+l+' in a new tab').click()
  q=e.value
  q.wait_for_load_state()
  assert q.evaluate('window.opener===null')
  z=q.locator('iframe').first.content_frame
  box=z.frame_locator('#chat-frame')
  t=box.locator('input')
  t.fill('Test 836')
  box.locator('button').click()
  q.wait_for_timeout(690)
  log=z.locator('#chat-log')
  assert log.inner_text().count('Test 836')==int(fixed)
  assert (t.input_value()=='')==fixed
  t.fill('Test 109')
  t.press('Enter')
  q.wait_for_timeout(690)
  assert log.inner_text().count('Test 109')==1 and not t.input_value()
  results.append(l)
  q.close()
 b.close()
 Path('live.json').write_text(json.dumps(results))
