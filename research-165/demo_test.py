from playwright.sync_api import sync_playwright
from pathlib import Path
import json
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in [1280,390]:
  p=b.new_page(viewport=dict(width=w,height=860))
  p.set_default_timeout(4500)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:120]))
  p.goto('http://127.0.0.1:48731/165/Review')
  for i in range(3):
   p.select_option('#trial',str(i))
   p.click('#design button:last-child')
   assert p.locator('#submitVote').is_enabled()
   p.click('summary')
   p.wait_for_timeout(400)
   for j in range(2):
    if w==390:p.click('#solo'+'AB'[j])
    frame=p.locator('#panels>section>iframe').nth(j).content_frame
    def field(k):
     f=frame.locator('iframe[title='+k+']')
     return f.content_frame.locator('#'+k) if f.count() else frame.locator('#'+k)
    def typeit(t,v):t.click();p.keyboard.type(v,delay=30)
    def values():return [x.input_value() for x in ([field('title')] if i==2 else [])+[field('label'),field('chat')]]
    def key(v):p.keyboard.press(v);p.wait_for_timeout(105)
    if i==2:typeit(field('title'),'Orbit')
    if i:typeit(field('label'),'Label')
    if i!=2:
     typeit(field('chat'),'Violet')
     frame.get_by_text('Send',exact=True).click() if not frame.locator('iframe[title=chat]').count() else frame.frame_locator('iframe[title=chat]').get_by_text('Send',exact=True).click()
    typeit(field('chat'),'Ochre')
    if i==2:field('label').click()
    key('Control+z')
    key('Control+z')
    after=values()
    key('Control+Shift+z')
    final=values()
    variant=p.evaluate('j=>sides[index]===j',j)
    ok=[final[-1]=='Ochre',after[0]=='Label',after[0]=='Orbit'][i]
    rows.append(dict(w=w,i=i,j=j,variant=variant,expected=ok==variant,after=after,final=final))
    Path('demo.json').write_text(json.dumps(rows,indent=2))
   if w==1280 and i==2:p.locator('#panels').screenshot(path='demo.png')
  assert not errors,errors
  p.close()
 b.close()
print(len(rows),sum(r['expected'] for r in rows))
