import sys
from pathlib import Path
sys.path.insert(0,str(Path('../research-270').resolve()))
from common import *
import base64
sample='--sample' in sys.argv
url=Path('sample.html').resolve().as_uri() if sample else 'http://127.0.0.1:48731/282/Reopen'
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
   version=p.evaluate("records[index].id.split('-').slice(-2).join('-')")
   side=p.evaluate("sides[index]")
   field=p.locator('#panels iframe').first.content_frame.locator('input:not([type]),input[type=text],[contenteditable=true]').first
   field.fill('Keep this')
   p.click('#compareSize')
   for w in [1280,768,600,390,320]:
    p.select_option('#lookWidth',str(w))
    p.focus('#lookA')
    for j,key in enumerate(['ArrowLeft','ArrowRight']):
     p.keyboard.press(key)
     p.evaluate("document.getElementById('photo').decode()")
     src=p.locator('#photo').get_attribute('src')
     f=Path('../research-'+('275' if j==side else '270'))/'outputs'/(version+('-nudge' if j==side else '-control')+'.'+str(w)+'initial.jpg')
     assert base64.b64decode(src.split(',')[1])==f.read_bytes(),f
     assert p.locator('#photo').evaluate('e=>e.naturalWidth')==w
     assert p.locator('#look').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
     count+=1
   p.select_option('#lookWidth','1280')
   p.click('#pixels')
   assert p.locator('#photo').evaluate('e=>e.clientWidth')==1280
   p.click('#pixels')
   p.keyboard.press('Escape')
   assert field.evaluate('e=>e.value??e.textContent')=='Keep this'
   assert not p.locator('#result').inner_text().strip()
   assert not errors,errors
   print(width,i,count,flush=True)
  p.close()
 b.close()
if not sample:Path('visual_check.json').write_text(json.dumps(dict(captures=count)))

