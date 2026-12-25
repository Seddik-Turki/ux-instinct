from compare import *
results=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for width in [390,1280]:
  p=b.new_page(viewport={'width':width,'height':860})
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:100]))
  p.set_default_timeout(14000)
  assert p.goto('http://127.0.0.1:48731/443/Review').ok
  found=set()
  for i,side in enumerate('AB'):
   p.click('#solo'+side);p.wait_for_timeout(550)
   f=p.locator('#panels iframe').nth(i)
   z=f.element_handle().content_frame()
   case,=[k for k in cases if render442.app(base/k/'scene.html').replace('__SAVED__','[]',1)==f.get_attribute('srcdoc')]
   found.add(case)
   p.get_by_role('button',name='Full screen '+side,exact=True).click()
   p.wait_for_function('!!document.fullscreenElement')
   p.wait_for_timeout(680)
   assert z.evaluate('[innerWidth,innerHeight]')==p.evaluate('[innerWidth,innerHeight]')
   assert angles(z,name)==[26,41]
   z.locator('[data-part]').first.scroll_into_view_if_needed()
   hit=z.evaluate(get(base/'pick.js'))['b']
   x,y=hit['point'];gesture(p,[x,y,0,-12]);p.wait_for_timeout(510)
   current=angles(z,name)
   assert current[0]==26 and current[1]!=41,current
   p.evaluate('document.exitFullscreen()');p.wait_for_timeout(460)
   assert angles(z,name)==current
   with p.context.expect_page() as ev:p.get_by_role('button',name='Open '+side+' in a new tab').click()
   q=ev.value;q.wait_for_timeout(740)
   assert q.evaluate('window.opener===null && document.body.children.length===1')
   assert angles(q.locator('iframe').element_handle().content_frame(),name)==[26,41]
   q.close()
   p.click('#compareSize');p.click('#look'+side)
   for k,(img,caption) in pair(case).items():
    p.select_option('#lookWidth',k);p.evaluate("document.getElementById('photo').decode()")
    assert base64.b64decode(p.locator('#photo').get_attribute('src').split(',')[1])==img.read_bytes()
    assert p.locator('#reading').text_content()==caption
    assert p.locator('#look').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
   p.keyboard.press('Escape')
   assert not p.locator('#result').inner_text().strip()
   results.append([width,side,9]);print(results[-1],flush=True)
  assert found==set(cases) and not errors,errors
  p.close()
 b.close()
(base/'qa.json').write_text(json.dumps(results))
