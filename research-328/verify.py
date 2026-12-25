from compare import *
checks=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for width in [390,1280]:
  p=b.new_page(viewport=dict(width=width,height=860))
  p.set_default_timeout(6000)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:180]))
  if '--prep' in sys.argv:
   p.route('**/*',lambda r:r.fulfill(body=get(lab/'Review.html'),content_type='text/html'))
   p.goto('http://127.0.0.1/')
  else:assert p.goto('http://127.0.0.1:48731/328/Review').ok
  for i in range(4):
   p.select_option('#trial',str(i))
   side=p.evaluate('sides[index]')
   key=p.evaluate("records[index].id.split('-').slice(-2).join('-')")
   p.click('#motionOpen')
   for direction in ['same','resize']:
    p.select_option('#dragDir',str(direction))
    p.click('#keySteps button:first-child')
    for step in ['orbit','held','window','tiny','drop','undo']:
     if step!='orbit':p.keyboard.press('ArrowRight')
     assert p.locator('#motion').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
     assert p.evaluate("document.activeElement.getAttribute('aria-pressed')==='true'")
     for j in range(2):
      rev,arm=('310','nudge') if j==side else ('307','control')
      tag=key+'-'+arm+'.'+str(direction)
      img=p.locator('#motion img').nth(j)
      img.evaluate('e=>e.decode()')
      assert base64.b64decode(img.get_attribute('src').split(',')[1])==(lab/(tag+'.'+step+'.jpg')).read_bytes()
      d=read(lab/(tag+'.json'))[step]
      assert img.evaluate('e=>e.naturalWidth')==d['size']['width']
      text=p.locator('#motion figcaption').nth(j).inner_text()
      x,z=d['coords'][1]
      assert 'X '+format(x,'g')+' m' in text and 'Z '+format(z,'g')+' m' in text,text
      checks.append([width,i,j,direction,step])
     if not i and direction=='resize' and step=='tiny':p.screenshot(path=lab/('check'+str(width)+'.jpg'),quality=90)
   p.keyboard.press('ArrowLeft')
   assert p.locator('#keySteps button').nth(4).get_attribute('aria-pressed')=='true'
   p.keyboard.press('Escape')
   assert not p.locator('#motion').is_visible() and not errors,errors
   print(width,i,len(checks),flush=True)
  p.close()
 b.close()
assert len(checks)==192
if '--prep' not in sys.argv:Path('verified.json').write_text(json.dumps(checks))
