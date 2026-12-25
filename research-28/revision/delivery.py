"""Separate delivery timing from recovery. No retries during this check."""
from gallery import root,out,wrap,json
from playwright.sync_api import sync_playwright
import time
results={}
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted([*out.glob('chat-*.html'),*root.parent.glob('pilot/chat-*-skill.html')]):
  page=b.new_page(offline=True,viewport={'width':1280,'height':860})
  page.set_default_timeout(2500)
  page.goto((root/'harness.html').as_uri())
  page.set_content('<iframe width="1240" height="800" sandbox="allow-scripts allow-forms"></iframe>')
  page.locator('iframe').evaluate('(el,s)=>{el.srcdoc=s}',wrap(f.read_text(encoding='utf8')))
  frame=page.frame_locator('iframe')
  loc=frame.locator
  connect=loc('#connection')
  if connect.get_attribute('aria-checked')=='true':connect.click()
  loc('#draft').fill('Receipt probe')
  loc('#draft').press('Enter')
  assert 'Receipt probe' in loc('#outbox').inner_text()
  loc('#channels button').nth(1).click()
  loc('#draft').fill('Keep draft')
  connect.click()
  start=time.monotonic()
  key=str(f.relative_to(root.parent).as_posix())
  observations=results[key]={}
  for ms in [1320,5000]:
   page.wait_for_timeout(max(0,ms-(time.monotonic()-start)*1000))
   pending='Receipt probe' in loc('#outbox').inner_text()
   observations[str(ms)]=dict(pending=pending,retry=loc('#outbox button').filter(has_text='Retry').count()>0,draft=loc('#draft').input_value()=='Keep draft',wrong_room='Receipt probe' in loc('#messages').inner_text())
   if not pending:break
  loc('#channels button').first.click()
  observations['copies']=loc('#messages').inner_text().count('Receipt probe')
  print(key,observations,flush=True)
  page.close()
 b.close()
(root/'delivery.json').write_text(json.dumps(results,indent=2))
