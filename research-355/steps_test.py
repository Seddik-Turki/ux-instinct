from workflow import *
import base64
sample='--sample' in sys.argv
url=Path('sample.html').resolve().as_uri() if sample else 'http://127.0.0.1:48731/'+'355'+'/Review'
count=0
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for width in [390,1280]:
  p=b.new_page(viewport=dict(width=width,height=860))
  p.set_default_timeout(5000)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:100]))
  p.goto(url)
  for i in range(1 if sample else 4):
   p.select_option('#trial',str(i))
   p.click('#soloA')
   p.wait_for_timeout(520)
   version=p.evaluate("records[index].id.slice(8)")
   side=p.evaluate("sides[index]")
   field=p.locator('#panels>section>iframe').first.content_frame.locator('body')
   field.wait_for(state='attached',timeout=15000)
   field.evaluate("e=>e.dataset.scenario='retained'")
   p.click('#compareSize')
   p.select_option('#lookWidth','first')
   p.focus('#lookA')
   p.keyboard.press('ArrowDown')
   assert p.locator('#lookWidth').input_value()=='second'
   p.keyboard.press('ArrowUp')
   assert p.locator('#earlier').is_disabled()
   p.click('#later')
   assert p.locator('#lookWidth').input_value()=='second'
   p.click('#earlier')
   assert p.locator('#lookWidth').input_value()=='first'
   assert p.locator('#look').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
   for w in ['first', 'second', 'editedSecond', 'homeAgain', 'homeReload', 'otherReload', 'lineBefore', 'lineReturn', 'lineFocus', 'offlineDraft', 'queued', 'checkOther', 'afterClose', 'onlineAgain', 'enqueued', 'reconnect1', 'reconnect2', 'checkReload', 'repeatMessage', 'written', 'back', 'forward', 'sent', 'close-note', 'close-chat']:
    p.select_option('#lookWidth',str(w))
    p.focus('#lookA')
    for j,key in enumerate(['ArrowLeft','ArrowRight']):
     p.keyboard.press(key)
     if not p.locator('#photo').get_attribute('src'):
      assert not (out/(version+('-nudge' if j==side else '-control')+'.'+str(w)+'.jpg')).exists()
      continue
     p.evaluate("document.getElementById('photo').decode()")
     src=p.locator('#photo').get_attribute('src')
     f=out/(version+('-nudge' if j==side else '-control')+'.'+str(w)+'.jpg')
     key=version+('-nudge' if j==side else '-control')
     if cfg[key].get('broken') and '.' in w:f=out/(key+'.1280.jpg')
     from check import describe
     assert p.locator('#reading').inner_text()==describe(out/(version+('-nudge' if j==side else '-control')+'.html'))[w]
     assert base64.b64decode(src.split(',')[1])==f.read_bytes(),f
     assert p.locator('#photo').evaluate('e=>e.naturalWidth') in [1280,1120]
     assert p.locator('#look').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
     count+=1
   p.select_option('#lookWidth','1280');p.evaluate("document.getElementById('photo').decode()")
   p.click('#pixels')
   assert p.locator('#photo').evaluate('e=>e.clientWidth')==1280
   p.click('#pixels')
   p.keyboard.press('Escape')
   assert field.evaluate('e=>e.dataset.scenario')=='retained'
   assert not p.locator('#result').inner_text().strip()
   assert not errors,errors
   print(width,i,count,flush=True)
  p.close()
 b.close()
if not sample:Path('steps_check.json').write_text(json.dumps(dict(captures=count)))

