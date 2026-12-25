from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib,base64,json
url='http://127.0.0.1:48731/530/Review'
frames=Path('frames')
expected={hashlib.sha256(f.read_bytes()).hexdigest() for f in frames.glob('*.jpg')}
assert len(list(frames.glob('*.jpg')))==48
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in [390,1280]:
  errors=[];seen=set()
  p=b.new_page(viewport=dict(width=w,height=900))
  p.set_default_timeout(90000)
  p.on('pageerror',lambda e:errors.append(str(e)[:120]))
  p.route('**/submit/**',lambda r:r.abort())
  assert p.goto(url).ok
  assert p.locator('#trial option').count()==8
  for i in range(8):
   p.select_option('#trial',str(i))
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
   assert not p.locator('#taskPanel').is_visible()
   assert p.locator('#openLive').is_disabled()
   for j in [1,2,3]:
    p.click('[data-w="'+str(j)+'"]')
    assert p.evaluate("async()=>{const imgs=[...document.querySelectorAll('#first img')];await Promise.all(imgs.map(e=>e.decode()));return imgs.length===2 && imgs[0].width===imgs[1].width && imgs[0].height===imgs[1].height}")
    for src in p.locator('#first img').evaluate_all('imgs=>imgs.map(i=>i.src)'):
     digest=hashlib.sha256(base64.b64decode(src.split(',')[1])).hexdigest()
     assert digest in expected
     seen.add(digest)
   p.click('#design button >> nth=2')
   p.click('#openLive')
   assert p.locator('#design button:disabled').count()==3 and p.locator('#show').is_disabled()
   assert not p.locator('#startHints').is_visible()
   if w==1280:
    for j,label in enumerate('AB'):
     p.click('#solo'+label)
     fr=p.locator('#panels iframe').nth(j)
     f=fr.element_handle().content_frame()
     f.wait_for_function('document.body && document.body.innerText.trim().length>20')
     p.get_by_role('button',name='Full screen '+label,exact=True).click()
     p.wait_for_function('!!document.fullscreenElement')
     assert fr.evaluate('e=>e===document.fullscreenElement')
     p.evaluate('document.exitFullscreen()');p.wait_for_function('!document.fullscreenElement');p.wait_for_timeout(1000);p.bring_to_front();print(i+1,label,'tab',flush=True)
     with p.context.expect_page(timeout=65000) as ev:p.get_by_role('button',name='Open '+label+' in a new tab').click()
     q=ev.value;q.locator('iframe').wait_for()
     assert q.evaluate('window.opener===null && document.body.children.length===1')
     q.locator('iframe').element_handle().content_frame().wait_for_function('document.body && document.body.innerText.trim().length>20')
     q.close();p.bring_to_front();p.wait_for_timeout(490)
   assert not errors,errors
   print('PASS',w,i+1,flush=True)
  assert seen==expected
  p.close()
 b.close()

