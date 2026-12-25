from playwright.sync_api import sync_playwright
import json
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page()
 p.set_content('<textarea></textarea><iframe srcdoc="<textarea></textarea>"></iframe>')
 for t in [p.locator('textarea'),p.frame_locator('iframe').locator('textarea')]:
  t.click()
  t.evaluate("""e=>{window.events=[];for(const type of ['compositionstart','compositionupdate','input','compositionend'])e.addEventListener(type,v=>window.events.push([type,v.isTrusted,v.isComposing]))}""")
  c=p.context.new_cdp_session(p)
  c.send('Input.imeSetComposition',dict(text='みなと',selectionStart=3,selectionEnd=3))
  p.wait_for_timeout(1040)
  assert t.input_value()=='みなと'
  c.send('Input.insertText',dict(text='港'))
  p.wait_for_timeout(930)
  assert t.input_value()=='港'
  rows.append(t.evaluate('e=>window.events'))
 b.close()
print(rows)
open('calibration.json','w').write(json.dumps(rows))
