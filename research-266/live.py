from playwright.sync_api import sync_playwright
from pathlib import Path
import json
checks=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in (1280,390):
  p=b.new_page(viewport=dict(width=w,height=920))
  p.set_default_timeout(8000)
  p.goto('http://127.0.0.1:48731/266/Review')
  adjusted=p.evaluate('sides[0]')
  for j,label in enumerate('AB'):
   p.click('#solo'+label)
   box=p.locator('#panels>section').nth(j)
   def tab(index):return box.locator('iframe').nth(index).content_frame
   def button(text):box.get_by_role('button',name=text,exact=True).click()
   def chat():return tab(0).locator('#chatInput')
   chat().wait_for(state='visible')
   assert chat().input_value()==''
   if w==390:
    tab(0).locator('#menuButton').click()
    tab(0).locator('#offlineSwitch').click()
    p.keyboard.press('Escape')
    p.wait_for_timeout(390)
   chat().fill('Signal 419')
   button('Open notes tab')
   note=tab(1).locator('#editor')
   note.wait_for(state='visible')
   assert tab(1).locator('#chatInput').count()==1
   button('Chat tab')
   tab(0).locator('#sendButton').click()
   chat().fill('Pine 826')
   button('Notes tab')
   note.click()
   p.keyboard.press('Control+Home')
   p.keyboard.insert_text('Pollen 864 ')
   p.wait_for_timeout(700)
   button('Reopen '+label)
   box.get_by_text('Reopened',exact=True).wait_for()
   chat().wait_for(state='visible')
   value=chat().input_value()
   log=tab(0).locator('#chatHistory').inner_text()
   row=(w,j,j==adjusted,value,log.count('Signal 419'),'Queued' in log)
   print(row,flush=True)
   assert value==('Pine 826' if j==adjusted else 'Signal 419')
   assert row[4]==int(j==adjusted)
   assert row[5]==(j==adjusted and w==390)
   assert 'Pine 826' not in log
   tab(0).locator('#notesTab').click()
   assert tab(0).locator('#editor').inner_text().startswith('Pollen 864')
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
   checks.append(row)
  p.close()
 b.close()
Path('live.json').write_text(json.dumps(checks))
