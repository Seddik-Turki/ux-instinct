from fix import *
import base64
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 count=0
 for width in [390,1280]:
  p=b.new_page(viewport=dict(width=width,height=860))
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:110]))
  assert p.goto('http://127.0.0.1:48731/345/Review').ok
  p.wait_for_timeout(740)
  p.click('#compareSize')
  opts=p.locator('#lookWidth option').evaluate_all('els=>els.map(e=>e.value)')
  assert len(opts)==12
  side=p.evaluate('sides[index]')
  for k in opts:
   p.select_option('#lookWidth',k)
   for j,label in enumerate('AB'):
    p.click('#look'+label)
    p.evaluate("document.getElementById('photo').decode()")
    name='show2-sol-'+('nudge' if j==side else 'control')
    assert base64.b64decode(p.locator('#photo').get_attribute('src').split(',')[1])==(here/(name+'.'+k+'.jpg')).read_bytes()
    assert p.locator('#reading').inner_text().startswith('Blue')
    assert p.locator('#look').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
    count+=1
  assert not errors,errors
  p.close()
 b.close()
 print(count)
 (here/'steps_check.json').write_text(json.dumps(dict(captures=count)))
