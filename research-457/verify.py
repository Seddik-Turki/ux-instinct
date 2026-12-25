from publish457 import *
results=[]
with browser() as b:
 for width in [1280,390]:
  p=b.new_page(viewport=dict(width=width,height=860))
  p.set_default_timeout(18000);errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:140]))
  assert p.goto('http://127.0.0.1:48731/457/Review').ok
  for i,side in enumerate('AB'):
   p.click('#solo'+side);p.wait_for_timeout(700)
   frame=p.locator('#panels iframe').nth(i)
   case,=[k for k in cases if render449.app(version(k)).replace('__SAVED__','[]',1)==frame.get_attribute('srcdoc')]
   z=frame.element_handle().content_frame()
   show(z,stem,'chat').wait_for(state='visible')
   p.get_by_role('button',name='Full screen '+side,exact=True).click()
   p.wait_for_function('!!document.fullscreenElement')
   p.wait_for_timeout(550)
   assert z.evaluate('[innerWidth,innerHeight]')==p.evaluate('[innerWidth,innerHeight]')
   print(width,case,z.locator('body').inner_text()[:88],errors,flush=True)
   def typeDraft(value):
    t=show(z,stem,'chat')
    p.wait_for_timeout(720)
    print(z.locator('iframe').evaluate_all("els=>els.map(e=>[e.title,e.hidden])"),errors,flush=True)
    t.focus();p.keyboard.insert_text(value)
   typeDraft('Order 84')
   p.wait_for_timeout(800)
   p.evaluate('document.exitFullscreen()');p.wait_for_timeout(450)
   assert val(show(z,stem,'chat'))=='Order 84'
   with p.context.expect_page() as ev:p.get_by_role('button',name='Open '+side+' in a new tab').click()
   q=ev.value;q.wait_for_timeout(950)
   assert q.evaluate('window.opener===null && document.body.children.length===1')
   assert val(show(q.locator('iframe').element_handle().content_frame(),stem,'chat'))==''
   q.close()
   if width==1280:
    with p.context.expect_page() as ev:p.get_by_role('button',name='Link tab '+side,exact=True).click()
    q=ev.value;q.wait_for_timeout(1350)
    w=q.locator('iframe').first.element_handle().content_frame()
    assert val(show(w,stem,'chat'))=='Order 84'
    click(w,stem,'send')
    p.bring_to_front();p.wait_for_timeout(980)
    assert val(show(z,stem,'chat'))==''
    typeDraft('Next 95')
    for key in ['Control+z','Control+z','Control+Shift+z']:
     p.wait_for_timeout(590);p.keyboard.press(key)
    p.wait_for_timeout(650)
    actual=val(show(z,stem,'chat'))
    print(case,actual,flush=True)
    assert actual=='Next 95'
    q.close()
   p.click('#compareSize');p.click('#look'+side)
   for k,(img,caption) in pair(case).items():
    p.select_option('#lookWidth',k);p.evaluate("document.getElementById('photo').decode()")
    assert base64.b64decode(p.locator('#photo').get_attribute('src').split(',')[1])==img.read_bytes()
    assert p.locator('#reading').text_content()==caption
   p.locator('#look'+side).focus(); p.keyboard.press('ArrowUp');assert p.locator('#lookWidth').input_value()=='repeat2.redo'
   p.keyboard.press('ArrowRight' if side=='A' else 'ArrowLeft');assert p.locator('#look'+('B' if side=='A' else 'A')).evaluate('e=>document.activeElement===e')
   p.keyboard.press('Escape')
   assert not p.locator('#result').inner_text().strip()
   results.append([width,side,len(pair(case))])
  assert not errors,errors
  p.close()
(base/'qa.json').write_text(json.dumps(results))




