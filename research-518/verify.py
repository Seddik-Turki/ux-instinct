from playwright.sync_api import sync_playwright
from pathlib import Path
import json,hashlib,base64
proof={(i,a,w):h for i,a,w,h in json.loads(Path('frames.json').read_text())}
url='http://127.0.0.1:48731/518/Review'
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])
 errors=[];checks=[]
 for w in [390,1280]:
  p=b.new_page(viewport=dict(width=w,height=900))
  p.set_default_timeout(180000)
  p.on('pageerror',lambda e:errors.append(str(e)[:140]))
  assert p.goto(url).ok
  assert 'designs rated' in p.locator('#log').text_content(),(errors,p.locator('#log').text_content())
  for i in range(12):
   p.select_option('#trial',str(i))
   assert not p.locator('#panels iframe').count() and not p.locator('#behavior').is_visible()
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
   if not i:p.screenshot(path=f'review{w}.jpg',quality=80)
   for width in range(1,4):
    p.click(f'[data-w="{(width-1)%4+1}"]')
    assert p.evaluate("async()=>{const imgs=[...document.querySelectorAll('#first img')];await Promise.all(imgs.map(e=>e.decode()));return imgs[0].width===imgs[1].width && imgs[0].height===imgs[1].height}")
    for j in [0,1]:
     key,side,s=p.evaluate("j=>[records[index].id,Number(sides[index]===j),document.querySelectorAll('#first img')[j].src]",j)
     assert hashlib.sha256(base64.b64decode(s.split(',')[1])).hexdigest()==proof[key,side,width]
   p.click('#first button >> nth=0')
   p.keyboard.press('ArrowRight');p.wait_for_timeout(110)
   assert p.locator('#photo').get_attribute('src')==p.locator('#first img').nth(1).get_attribute('src')
   p.keyboard.press('Escape')
   assert p.locator('#openLive').is_disabled()
   p.click('#design button >> nth=2')
   assert p.locator('#openLive').is_enabled()
   p.click('#openLive')
   assert p.locator('#behavior').is_visible()
   assert p.locator('#design button:disabled').count()==3 and p.locator('#show').is_disabled()
   p.click('#compareSize')
   for which in (0,1):
    p.select_option('#lookWidth','after.'+str(which))
    for letter in 'AB':
     p.click('#look'+letter)
     assert p.evaluate("([j,key])=>{const data=records[index].samples[Number(j===sides[index])][key];return data?$('photo').src.endsWith(data):$('photo').hidden}",[int(letter=='B'),'after.'+str(which)])
   p.keyboard.press('Escape')
   p.click('#land')
   for j,label in enumerate('AB'):
    p.click('#solo'+label)
    fr=p.locator('#panels iframe').nth(j)
    p.wait_for_function("j=>document.querySelectorAll('#panels iframe')[j].srcdoc.length>1000",arg=j)
    assert p.evaluate("""j=>document.querySelectorAll('#panels iframe')[j].srcdoc===records[index].apps[Number(j===sides[index])].replace('__SAVED__','[]')""",j)
    f=fr.element_handle().content_frame()
    f.locator('body').wait_for(state='attached')
    if w==1280:
     f.wait_for_function('innerWidth===680 && innerHeight===360',timeout=180000)
    f.wait_for_function('document.body.innerText.trim().length>20')
    f.evaluate('window.review518=1')
    if w==1280:
     p.get_by_role('button',name='Full screen '+label,exact=True).click()
     p.wait_for_function('!!document.fullscreenElement')
     assert fr.evaluate('e=>e===document.fullscreenElement')
     p.evaluate('document.exitFullscreen()');p.wait_for_timeout(270)
     if i<12:
      with p.context.expect_page() as ev:p.get_by_role('button',name='Open '+label+' in a new tab').click()
      q=ev.value;q.locator('iframe').wait_for()
      assert q.evaluate('window.opener===null && document.body.children.length===1')
      q.close()
   p.click('#land')
   p.click('#openLive');assert not p.locator('#lookWidth [data-after]').count();p.click('#openLive')
   assert f.evaluate('window.review518===1')
   assert not errors,errors
   checks.append([w,i]);print(w,i,flush=True)
  p.close()
 b.close()
Path('checked.json').write_text(json.dumps(checks))
