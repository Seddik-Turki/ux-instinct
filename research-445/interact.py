from startup import *
def controls(p,name):
 if name=='wings':return p.locator('#draft'),p.locator('#chat-input'),p.locator('button[type=submit]'),p.locator('#messages')
 return p.frame_locator('iframe[title$="Client proposal"]').locator('textarea'),p.frame_locator('iframe[title$="Installer chat draft"]').locator('textarea'),p.locator('#sun-send'),p.locator('#sun-messages')
def pose(p,name):
 if name=='wings':return [int(p.locator('#'+k+'-number').input_value()) for k in ['left','right']]
 return [float(p.locator('#sun-pick-'+k).get_attribute('aria-valuenow')) for k in 'ab']
def test(b,name):
 path=base/name/'test.json'
 if path.exists():return
 f=base/name/'scoped.html'
 with application(b,f,1280) as (tab,errors):
  p=tab();p.wait_for_timeout(900)
  r=dict(source=sha(f.read_bytes()),start=pose(p,name))
  grip=[356,426,19,0] if name=='wings' else [501,403,0,-14]
  gesture(p,grip);p.wait_for_timeout(640)
  r['moved']=pose(p,name)
  doc,chat,send,log=controls(p,name)
  doc.click();doc.press('Control+Home');p.keyboard.insert_text('Sample 77. ');p.wait_for_timeout(600)
  chat.click();p.keyboard.insert_text('Test 38');p.wait_for_timeout(430);send.click();p.wait_for_timeout(730)
  r.update(wrote=val(doc).startswith('Sample 77.'),sent=log.text_content().count('Test 38'),empty=val(chat)=='')
  p.close();p=tab();p.wait_for_timeout(860)
  doc,chat,send,log=controls(p,name)
  r.update(reopened=pose(p,name),kept=val(doc).startswith('Sample 77.'),copies=log.text_content().count('Test 38'),errors=errors)
  print(name,r,flush=True)
  path.write_text(json.dumps(r))
if __name__=='__main__':
 with browser() as b:
  for name in examples:test(b,name)
