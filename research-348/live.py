from playwright.sync_api import sync_playwright
from pathlib import Path
import json
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport=dict(width=1280,height=860))
 p.set_default_timeout(6000)
 assert p.goto('http://127.0.0.1:48731/348/Review').ok
 results=[]
 for i,l in enumerate('AB'):
  p.click('#solo'+l)
  fixed=p.evaluate('sides[index]')==i
  z=p.locator('#panels iframe').nth(i).content_frame
  z.locator('textarea#brief').fill('Amber 732')
  z.locator('#chatInput').fill('Juniper 248')
  p.wait_for_timeout(950)
  z.locator('body').evaluate("e=>e.dataset.mark='old'")
  p.click('[data-reopen="'+l+'"]')
  p.wait_for_timeout(920)
  assert not z.locator('body').get_attribute('data-mark')
  restored=z.locator('textarea#brief').input_value()=='Amber 732'
  assert z.locator('#chatInput').input_value()=='Juniper 248'
  button=z.locator('button#send')
  assert fixed==restored==button.is_enabled()
  if fixed:button.click()
  else:z.locator('#chatInput').press('Enter')
  p.wait_for_timeout(450)
  assert z.locator('#messages').inner_text().count('Juniper 248')==1
  results.append(l)
 b.close()
 Path('live.json').write_text(json.dumps(results))
