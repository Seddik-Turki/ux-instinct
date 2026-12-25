from comparison import *
results=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for width in [390,1280]:
  p=b.new_page(viewport={'width':width,'height':860})
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:100]))
  p.set_default_timeout(14000)
  assert p.goto('http://127.0.0.1:48731/447/Review').ok
  found=set()
  for i,side in enumerate('AB'):
   p.click('#solo'+side);p.wait_for_timeout(550)
   f=p.locator('#panels iframe').nth(i)
   z=f.element_handle().content_frame()
   case,=[k for k in cases if render442.app(base/name/(k+'.html')).replace('__SAVED__','[]',1)==f.get_attribute('srcdoc')]
   found.add(case)
   p.get_by_role('button',name='Full screen '+side,exact=True).click()
   p.wait_for_function('!!document.fullscreenElement')
   p.wait_for_timeout(680)
   assert z.evaluate('[innerWidth,innerHeight]')==p.evaluate('[innerWidth,innerHeight]')
   z.click('[data-tab=chat]');p.wait_for_timeout(400)
   t=z.locator('#messageInput')
   assert t.is_visible()==(case=='prefixed')
   p.evaluate('document.exitFullscreen()');p.wait_for_timeout(550)
   assert t.is_visible()==(case=='prefixed')
   with p.context.expect_page() as ev:p.get_by_role('button',name='Open '+side+' in a new tab').click()
   q=ev.value;q.wait_for_timeout(740)
   assert q.evaluate('window.opener===null && document.body.children.length===1')
   assert q.locator('iframe').element_handle().content_frame().locator('#editor').is_visible()
   q.close()
   p.click('#compareSize');p.click('#look'+side)
   for k,(img,caption) in pair(case).items():
    p.select_option('#lookWidth',k);p.evaluate("document.getElementById('photo').decode()")
    assert base64.b64decode(p.locator('#photo').get_attribute('src').split(',')[1])==img.read_bytes()
    assert p.locator('#reading').text_content()==caption
    assert p.locator('#look').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
   p.keyboard.press('Escape')
   assert not p.locator('#result').inner_text().strip()
   results.append([width,side,len(pair(case))]);print(results[-1],flush=True)
  assert found==set(cases) and not errors,errors
  p.close()
 b.close()
(base/'qa.json').write_text(json.dumps(results))
