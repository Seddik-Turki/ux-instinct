from build import *
counts=read(lab/'measurements.json')
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport=dict(width=1280,height=1200))
 p.set_default_timeout(5000)
 p.goto('http://127.0.0.1:48731/273/Review')
 p.click('#phone')
 for j,side in enumerate('AB'):
  p.click('#solo'+side)
  key='adjusted' if j==p.evaluate('sides[0]') else 'original'
  d=next(r for r in counts if r['version']==key and r['w']==390 and r['i']==0 and not r['near'])
  assert len(d['badges'])==3
  fr=p.locator('#panels>section>iframe').nth(j).content_frame
  c=fr.locator('#gallery')
  for point in d['badges']:
   p.click('#reset')
   p.wait_for_timeout(900)
   assert c.evaluate('e=>[innerWidth,innerHeight]')==[390,860],c.evaluate('e=>[innerWidth,innerHeight]')
   c.click(position=dict(x=point['x'],y=point['y']))
   card=fr.locator('.card').nth(point['id'])
   assert 'selected' in card.get_attribute('class')
   pose=lambda:fr.locator('input[type=number]').evaluate_all('es=>es.map(e=>e.value)')
   a=pose()
   p.keyboard.press('ArrowRight')
   z=pose()
   assert {i//2 for i in range(6) if a[i]!=z[i]}=={point['id']},(a,z,point)
   p.keyboard.press('Control+z')
   assert pose()==a
   print(key,point['id'],flush=True)
 b.close()
