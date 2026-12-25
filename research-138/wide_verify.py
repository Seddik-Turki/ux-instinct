from pathlib import Path
import sys,base64
sys.path.insert(0,str(Path('../research-135').resolve()))
from common import *
checks=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for page in ['Review','Revision']:
  for w in [390,1280]:
   p=b.new_page(viewport=dict(width=w,height=860))
   p.set_default_timeout(5000)
   errors=[]
   p.on('pageerror',lambda e:errors.append(str(e)[:100]))
   assert p.goto('http://127.0.0.1:48731/138/'+page).ok
   for i in range(4):
    p.select_option('#trial',str(i))
    p.click('summary')
    order=p.evaluate('()=>[0,1].map(j=>records[index].id.split("-").slice(0,2).join("-")+"-"+records[index].id.split("-")[2+Number(j===sides[index])])')
    for mode in ['words','code','wordsWide','codeWide']:
     width=900 if mode.endswith('Wide') else 320
     p.select_option('#method',mode)
     p.wait_for_function("width=>[...document.querySelectorAll('#shots img')].filter(x=>x.naturalWidth==width&&x.naturalHeight==720).length==2",arg=width)
     assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
     for j,name in enumerate(order):
      data=p.locator('#shots img').nth(j).get_attribute('src').split(',')[1]
      assert base64.b64decode(data)==Path(f'{name}.{mode}.320.jpg' if width==320 else name+'.'+mode[:-4]+'.repeat.900.jpg').read_bytes()
      if j==0 and i==0:
       p.locator("#shots button").first.click()
       assert p.locator("#large").is_visible()
       p.keyboard.press("Escape")
       assert not p.locator("#large").is_visible()
      checks.append([page,w,i,mode,j])
    if i==0:p.locator('#replay').screenshot(path=f'{page}{w}.png')
   assert not errors,errors
   p.close()
   print(page,w,len(checks),flush=True)
 b.close()
Path('sequence.json').write_text(json.dumps(checks))
