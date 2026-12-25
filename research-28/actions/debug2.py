from outline import *
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',args=['--force-device-scale-factor=2'])
 data={}
 for w,d in [(390,2)]:
  p=b.new_page(viewport=dict(width=w,height=920),device_scale_factor=d,offline=True,has_touch=True)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:100]))
  p.set_default_timeout(3000)
  p.goto((root/'Selection.html').as_uri())
  p.click('#both')
  p.wait_for_timeout(320)
  rows=[]
  for i in range(2):
   fr=p.locator('iframe').nth(i).content_frame
   c=fr.locator('canvas')
   def state():
    p.wait_for_timeout(160)
    return c.evaluate("""e=>{
    const data=e.getContext('2d').getImageData(0,0,e.width,e.height).data;let n=0,h=0;
    for(let j=0;j<data.length;j+=4){
     if(data[j]===21&&data[j+1]===79&&data[j+2]===72)n++;
     h=(Math.imul(h,31)+data[j]+data[j+1]*256+data[j+2]*65536)|0
    }
    return [n,h,e.width,e.height,e.ownerDocument.querySelector('#status').textContent]}""")
   initial=state();print(c.evaluate('e=>[devicePixelRatio,innerWidth,e.clientWidth,e.ownerDocument.body.clientWidth]'))
   fr.locator('.name').nth(2).click()
   chosen=state()
   print(i,w,initial,chosen,errors)
   if w==390 and i==0:p.locator('iframe').nth(i).screenshot(scale='css',path=root/f'outline-{w}.png')
   fr.locator('.eye').nth(2).click()
   hidden=state()
   fr.locator('.eye').nth(2).click()
   shown=state()
   c.press('ArrowRight')
   rotated=state()
   rows.append(dict(initial=initial,selected=chosen[0],hidden=hidden[0],shown=shown[0],rotated=rotated[0]))
  assert rows[0]['initial']==rows[1]['initial'] and rows[0]['initial'][0]==0,rows
  winner=[i for i,r in enumerate(rows) if r['selected']>10 and r['hidden']==0 and r['shown']>10 and r['rotated']>10]
  assert len(winner)==1,rows
  p.click('#show')
  assert 'Prototype on '+'AB'[winner[0]] in p.locator('#result').inner_text()
  assert not errors,errors
  print(w,rows)
  data[w]=rows
  p.close()
 b.close()
 (root/'outline-check.json').write_text(json.dumps(data,indent=2))




