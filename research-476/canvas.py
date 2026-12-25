from publish import *
results=[]
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])
 for width in [1280,390]:
  p=b.new_page(viewport=dict(width=width,height=860));p.set_default_timeout(20000)
  errors=[];p.on('pageerror',lambda e:errors.append(str(e)[:180]))
  assert p.goto('http://127.0.0.1:48731/476/Review').ok
  for i,side in enumerate('AB'):
   p.click('#solo'+side);p.wait_for_timeout(850)
   frame=p.locator('#panels iframe').nth(i)
   name,=[k for k in ['original','rebind'] if render449.app(lab/k/src.name).replace('__SAVED__','[]',1)==frame.get_attribute('srcdoc')]
   z=frame.element_handle().content_frame()
   p.get_by_role('button',name='Full screen '+side,exact=True).click()
   p.wait_for_function('!!document.fullscreenElement')
   assert z.evaluate('[innerWidth,innerHeight]')==p.evaluate('[innerWidth,innerHeight]')
   p.wait_for_timeout(1150);t=show(z,n,'chat');p.wait_for_timeout(1500);print(width,name,z.locator('iframe').evaluate_all('els=>els.map(e=>[e.title,e.hidden,e.clientWidth])'),errors,flush=True);p.screenshot(path='verify-'+str(width)+'.jpg');t.click(timeout=4000);p.keyboard.insert_text(chat.first);p.wait_for_timeout(660)
   locate(z,n,'send').click();p.wait_for_timeout(720)
   assert val(t)=='' and locate(z,n,'log').inner_text().count(chat.first)==1
   t.click();p.keyboard.insert_text(chat.second);p.wait_for_timeout(630)
   for key in ['Control+z','Control+z','Control+Shift+z']:
    p.keyboard.press(key);p.wait_for_timeout(550)
   draft=val(t);print(name,width,draft,flush=True)
   assert draft==(chat.second if name=='rebind' else chat.first*2)
   p.evaluate('document.exitFullscreen()');p.wait_for_timeout(550);assert val(t)==draft
   with p.context.expect_page() as ev:p.get_by_role('button',name='Open '+side+' in a new tab').click()
   q=ev.value;q.wait_for_timeout(1100)
   assert q.evaluate('window.opener===null')
   assert val(show(q.locator('iframe').element_handle().content_frame(),n,'chat'))==''
   q.close();p.click('#compareSize');p.click('#look'+side)
   for k,(img,caption) in samples(name).items():
    p.select_option('#lookWidth',k);p.evaluate("document.getElementById('photo').decode()")
    assert base64.b64decode(p.locator('#photo').get_attribute('src').split(',')[1])==img.read_bytes()
    assert p.locator('#reading').text_content()==caption
   p.keyboard.press('Escape')
   assert not p.locator('#result').inner_text().strip()
   results.append([width,side,name])
  assert not errors,errors
  p.close()
(lab/'qa.json').write_text(json.dumps(results))


