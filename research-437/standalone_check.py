from review437 import *
import tempfile
controls()
with tempfile.TemporaryDirectory(dir=here) as tmp:
 import shutil
 folder=Path(tmp)
 for k in ['visual.html','visual.js']:shutil.copy(here/k,folder/k)
 render437.lab=folder
 row=dict(id='smoke',label='Test',model='test',apps=[render437.app(out/(k+'.html')) for k in ['show1-sol-nudge','show2-astra-nudge']],task='Test',tests=[{},{}],samples=[{},{}])
 render437.build([row])
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for width in [1280,390]:
   p=b.new_page(viewport={'width':width,'height':860},offline=True)
   p.set_default_timeout(7500)
   errors=[]
   p.on('pageerror',lambda e:errors.append(str(e)[:100]))
   p.goto((folder/'Review.html').as_uri())
   p.wait_for_timeout(850)
   assert p.locator('.goFull').count()==2,errors
   assert p.locator('.openAlone').all_text_contents()==['New tab','New tab']
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
   for i,k in enumerate('AB'):
    p.click('#solo'+k)
    fr=p.locator('#panels iframe').nth(i)
    z=fr.element_handle().content_frame()
    z.evaluate('window.testValue=46')
    p.get_by_role('button',name='Full screen '+k,exact=True).click()
    p.wait_for_function("!!document.fullscreenElement")
    p.wait_for_timeout(350)
    assert fr.evaluate('e=>e===document.fullscreenElement')
    assert z.evaluate('[innerWidth,innerHeight]')==p.evaluate('[innerWidth,innerHeight]')
    p.evaluate('document.exitFullscreen()')
    p.wait_for_timeout(380)
    assert z.evaluate('window.testValue===46')
    with p.context.expect_page() as event:p.get_by_role('button',name='Open '+k+' in a new tab').click()
    q=event.value
    q.wait_for_timeout(660)
    assert q.evaluate('window.opener===null && document.body.children.length===1')
    assert q.locator('iframe').get_attribute('srcdoc')==fr.get_attribute('srcdoc')
    q.close()
    print(width,k,errors)
   assert not errors
   p.close()
  b.close()

