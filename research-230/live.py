from playwright.sync_api import sync_playwright
from pathlib import Path
import json
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for width in [1280,390]:
  p=b.new_page(viewport=dict(width=width,height=860))
  p.set_default_timeout(12500)
  assert p.goto('http://127.0.0.1:48731/230/Review').ok
  for i in range(3):
   p.select_option('#trial',str(i))
   p.click('summary')
   for j,side in enumerate('AB'):
    p.click('#solo'+side)
    p.wait_for_timeout(760)
    fixed=p.evaluate('sides[index]')==j
    fr=p.locator('#panels>section>iframe').nth(j).content_frame
    r=dict(width=width,i=i,j=j,fixed=fixed)
    try:
     if i==0:
      fr.locator('#offlineBtn').click()
      t=fr.locator('#chatInput')
      t.fill('Signal 419')
      fr.locator('#sendBtn').click()
      p.keyboard.type('Next paragraph',delay=32)
      r['match']=t.input_value()==('Next paragraph' if fixed else '') and fr.locator('#messages').inner_text().count('Signal 419')==1
     if i==1:
      t=fr.locator('#chat-text')
      t.fill('Private 903')
      p.locator('[data-reopen='+side+']').click()
      p.wait_for_timeout(1500)
      r['draft']=t.input_value()
      r['match']=r['draft']==('Private 903' if fixed else '') and 'Private 903' not in fr.locator('#chat-log').inner_text()
     if i==2:
      fr.locator('#editBrief').click()
      p.wait_for_timeout(530)
      r['match']=(bool(fr.locator('#chatLog').inner_text().strip())==fixed and (fr.locator('textarea:visible').count()>1)==fixed)
    except Exception as e:r['issue']=repr(e)[:160]
    rows.append(r)
    Path('live.json').write_text(json.dumps(rows))
    print(r,flush=True)
    p.click('#both')
  p.close()
 b.close()
assert len(rows)==12 and all(r.get('match') for r in rows)
