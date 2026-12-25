from review import *
verify()
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport=dict(width=1280,height=860))
 p.set_default_timeout(6500)
 assert p.goto('http://127.0.0.1:48731/367/Review').ok
 evidence=[]
 for j,side in enumerate('AB'):
  p.click('#solo'+side)
  tag='fix' if p.evaluate('sides[index]')==j else 'raw'
  p.click('#compareSize');p.click('#look'+side)
  for k in stages:
   p.select_option('#lookWidth',k)
   p.evaluate("document.getElementById('photo').decode()")
   assert base64.b64decode(p.locator('#photo').get_attribute('src').split(',')[1])==Path(tag+'.'+k+'.jpg').read_bytes()
  p.keyboard.press('Escape')
  with p.context.expect_page() as e:p.get_by_role('button',name='Open '+side+' in a new tab').click()
  q=e.value;q.wait_for_load_state()
  q.wait_for_timeout(650)
  assert q.evaluate('window.opener===null && document.body.children.length===1')
  q.set_viewport_size(dict(width=1280,height=860))
  z=q.locator('iframe').first.element_handle().content_frame()
  assert z.evaluate('[innerWidth,innerHeight]')==[1280,860]
  tr=probe(z,q.mouse,43,-26)
  print(side,tr,flush=True)
  assert tr==read(Path(tag+'.json'))['tests'][0]['angles']
  evidence.append([side,tr]);q.close()
 Path('live.json').write_text(json.dumps(evidence))
 b.close()
