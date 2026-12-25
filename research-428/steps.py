from review428 import *
from identify import identify
url='http://127.0.0.1:48731/428/Review'
results=[]
revision='Revision' in sys.argv
if revision:url=url.replace('/Review','/Revision')
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])
 for width in [390,1280]:
  p=b.new_page(viewport={'width':width,'height':860})
  p.set_default_timeout(30000)
  errors=[]
  p.on('pageerror',lambda e:errors.append(e.stack[:380]))
  assert p.goto(url).ok
  for i in range(4):
   p.select_option('#trial',str(i));p.wait_for_timeout(380)
   for j,label in enumerate('AB'):
    p.click('#solo'+label);f=identify(p)
    p.click('#compareSize')
    p.click('#look'+label)
    p.select_option('#testGroup',label='Send from another tab')
    assert p.locator('#lookWidth').input_value()=='draft.first'
    p.click('#earlier')
    assert p.locator('#lookWidth').input_value()=='mixed.thread'
    for k,(img,reading) in pair(f).items():
     p.select_option('#lookWidth',k)
     if not img:
      assert p.locator('#photo').is_hidden() and p.locator('#reading').text_content()==reading and ' '.join(p.locator('#reading').inner_text().split())==' '.join(reading.split())
      continue
     p.evaluate("document.getElementById('photo').decode()")
     assert base64.b64decode(p.locator('#photo').get_attribute('src').split(',')[1])==img.read_bytes()
     assert p.locator('#reading').text_content()==reading and ' '.join(p.locator('#reading').inner_text().split())==' '.join(reading.split())
     assert p.locator('#look').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
    p.keyboard.press('Escape')
    assert not p.locator('#result').inner_text().strip()
    results.append([width,i,label])
   failures=read(root/'failures.json')
   for err in errors:
    with open('events.jsonl','a') as h:h.write(json.dumps([width,i,err])+chr(10))
   errors.clear()
   print(width,i,flush=True)
  p.close()
 b.close()
Path(('old-' if revision else '')+'revision-checks.json').write_text(json.dumps(results))








