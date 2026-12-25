from kinetic import *
def picking(tab,r,w):
 p=tab()
 c=p.locator('canvas').first

 for name in ['snare','tom']:
  if name=='tom':
   c.scroll_into_view_if_needed()
   box=c.bounding_box()
   x,y=box['x']+box['width']*.55,box['y']+box['height']*.5
   p.mouse.move(x,y);p.mouse.down();p.mouse.move(x+27,y+12,steps=6);p.mouse.up()
   p.set_viewport_size(dict(width=920 if w==390 else 520,height=850))
   p.wait_for_timeout(470)
   p.get_by_role('button',name=re.compile('fit',re.I)).first.click()
   p.wait_for_timeout(500)
  d=r[name]=sample(p,c,name)
  if name=='tom':p.screenshot(path=root/'tom-after-fit.png')
  d['selected']=[]
  for u,v in d['pts']:
   part(p,'bass').click()
   c.scroll_into_view_if_needed()
   p.wait_for_timeout(100)
   b=c.bounding_box()
   x,y=b['x']+u*b['width'],b['y']+v*b['height']
   if not c.evaluate('(e,pt)=>e===document.elementFromPoint(...pt)',[x,y]):continue
   p.touchscreen.tap(x,y)
   p.wait_for_timeout(180)
   d['selected'].append(p.locator('#name').text_content().lower())
  d['correct']=sum(name in x for x in d['selected'])
  if len(d['selected'])==5:d['success']=d['correct']==5


with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 with application(b,out/'kinetic-sol-r2-skill.html',1280) as (tab,errors):
  r={}
  picking(tab,r,1280)
  print(r['tom']['inner'],r['tom']['correct'],errors)
 b.close()
