from paired import *
prepare()
url='http://127.0.0.1:48731/439/Review'
results=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for width in [390,1280]:
  p=b.new_page(viewport=dict(width=width,height=870))
  p.set_default_timeout(10000)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:160]))
  assert p.goto(url).ok
  sides=[]
  for j,c in enumerate('AB'):
   p.click('#solo'+c);p.wait_for_timeout(620)
   f=p.locator('#panels iframe').nth(j)
   z=f.element_handle().content_frame()
   key,=[key for key in cases if render437.app(use(key)).replace('__SAVED__','[]',1)==f.get_attribute('srcdoc')]
   sides.append(key)
   t=show(z,name,'chat')
   t.click();p.keyboard.insert_text('Sample 76')
   p.get_by_role('button',name='Full screen '+c,exact=True).click()
   p.wait_for_function('!!document.fullscreenElement')
   assert val(t)=='Sample 76'
   locate(z,name,'send').click()
   p.wait_for_timeout(780)
   assert locate(z,name,'log').text_content().count('Sample 76')==int(key=='button')
   if key=='initial':
    assert val(t)=='Sample 76'
    t.press('Enter');p.wait_for_timeout(620)
   assert val(t)=='' and locate(z,name,'log').text_content().count('Sample 76')==1
   p.evaluate('document.exitFullscreen()')
   p.wait_for_timeout(410)
   with p.context.expect_page() as event:p.get_by_role('button',name='Open '+c+' in a new tab').click()
   q=event.value;q.wait_for_timeout(810)
   assert q.evaluate('window.opener===null && document.body.children.length===1')
   w=q.locator('iframe').element_handle().content_frame()
   assert val(show(w,name,'chat'))=='' and 'Sample 76' not in locate(w,name,'log').text_content()
   q.close()
   p.click('#compareSize');p.click('#look'+c)
   for m in send_paths.method_labels:
    _,replay=send_paths.checked_send(use(key),m)
    for k,(img,caption) in replay.items():
     p.select_option('#lookWidth',k)
     assert p.locator('#reading').text_content()==caption
     if img:
      p.evaluate("document.getElementById('photo').decode()")
      assert base64.b64decode(p.locator('#photo').get_attribute('src').split(',')[1])==img.read_bytes()
     else:assert p.locator('#photo').is_hidden()
     assert p.locator('#look').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
   p.keyboard.press('Escape')
   assert not p.locator('#result').inner_text().strip()
   results.append([width,c,16]);print(results[-1],flush=True)
  assert not errors and sorted(sides)==sorted(cases),errors
  p.close()
 b.close()
(base/'qa.json').write_text(json.dumps(results))
