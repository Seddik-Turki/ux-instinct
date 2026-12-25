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
  else:assert p.goto('http://127.0.0.1:48731/320/Review').ok
  for i in range(4):
   p.select_option('#trial',str(i))
   side=p.evaluate('sides[index]')
   key=p.evaluate("records[index].id.split('-').slice(-2).join('-')")
   p.click('#motionOpen')
   for direction in [-1,1]:
    p.select_option('#dragDir',str(direction))
    p.click('#keySteps button:first-child')
    for step in ['picked','right','up']:
     if step!='picked':p.keyboard.press('ArrowRight')
     assert p.locator('#motion').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
     assert p.evaluate("document.activeElement.getAttribute('aria-pressed')==='true'")
     for j in range(2):
      rev,arm=('310','nudge') if j==side else ('307','control')
      tag=rev+'-'+key+'-'+arm+'.'+str(direction)
      img=p.locator('#motion img').nth(j)
      img.evaluate('e=>e.decode()')
      assert base64.b64decode(img.get_attribute('src').split(',')[1])==(lab/(tag+'.'+step+'.jpg')).read_bytes()
      t=read(lab/(tag+'.json'))[step]['pt']
      dot=p.locator('#motion svg').nth(j).locator('circle').last
      assert [int(dot.get_attribute(k)) for k in ['cx','cy']]==t[:2]
      box=p.locator('#motion .crop').nth(j).bounding_box()
      xy=dot.bounding_box()
      assert box['x']<xy['x']<box['x']+box['width'] and box['y']<xy['y']<box['y']+box['height']
      checks.append([width,i,j,direction,step])
     if not i and direction<0 and step=='right':p.screenshot(path=lab/('check'+str(width)+'.jpg'),quality=90)
   p.click('#pathMotion')
   assert not p.locator('#motion circle').count()
   p.click('#pathMotion')
   p.click('#zoomMotion')
   assert p.locator('.film').first.evaluate('e=>!e.style.transform')
   p.click('#zoomMotion')
   p.keyboard.press('Escape')
   assert not p.locator('#motion').is_visible() and not errors,errors
   print(width,i,len(checks),flush=True)
  p.close()
 b.close()
assert len(checks)==96
if '--prep' not in sys.argv:Path('verified.json').write_text(json.dumps(checks))
