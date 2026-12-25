from playwright.sync_api import sync_playwright
import json
from pathlib import Path
checks=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in (1280,390):
  p=b.new_page(viewport=dict(width=w,height=860))
  p.set_default_timeout(7000)
  assert p.goto('http://127.0.0.1:48731/233/Review').ok
  p.click('summary')
  for j,label in enumerate('AB'):
   p.click('#solo'+label)
   p.wait_for_timeout(950)
   fixed=p.evaluate('sides[index]')==j
   fr=p.locator('#panels>section>iframe').nth(j).content_frame
   n=fr.locator('#projects button').count()
   r=dict(width=w,fixed=fixed,projects=n,match=n==(3 if fixed else 0))
   if fixed:
    field=fr.locator('iframe[title*="message to"]:visible').first.content_frame.locator('textarea:visible')
    field.click()
    p.keyboard.insert_text('Marker 419')
    fr.locator('#projects button').nth(1).click()
    p.wait_for_timeout(500)
    r['other']=field.input_value()
    fr.locator('#projects button').nth(0).click()
    p.wait_for_timeout(500)
    field.click()
    r['back']=field.input_value()
    p.keyboard.press('Control+z')
    r['undo']=field.input_value()
    r['match'] &= [r['other'],r['back'],r['undo']]==['','Marker 419','']
   print(r,flush=True)
   checks.append(r)
   Path('live.json').write_text(json.dumps(checks))
   p.click('#both')
  p.close()
 b.close()
assert len(checks)==4 and all(r['match'] for r in checks)
