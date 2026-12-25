from probe import *
import csv
def check(b,w,page,n):
 p=b.new_page(viewport=dict(width=w,height=850),offline=True)
 p.set_default_timeout(4100)
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)[:200]))
 p.goto((here/page).as_uri())
 assert p.locator('#trial option').count()==n
 for i in range(n):
  p.select_option('#trial',str(i))
  assert not p.locator('details').evaluate('e=>e.open')
  p.click('#design button:nth-child(2)')
  p.click('summary')
  assert p.locator('#help').inner_text()
  for j,side in enumerate('AB'):
   p.click('#solo'+side)
   f=p.locator('iframe').nth(j).content_frame
   f.locator('body').wait_for()
   p.wait_for_timeout(280)
   k=p.evaluate("j=>records[index].id.replace('-saved','')+'-'+(j===sides[index]?'guided':'control')",j)
   assert f.locator('button:visible').count()>0
   f.get_by_role('button',name='Ruby',exact=True).click()
   p.wait_for_timeout(230)
   assert 'ruby' in label(f).lower()
   p.locator('iframe').nth(j).evaluate("e=>e.scrollIntoView({block:'center'})")
   p.wait_for_timeout(320)
   frame(f)
   pt=frame(f)['Ruby'][:2]
   before=label(f)
   p.mouse.move(*pt)
   p.mouse.down()
   p.mouse.move(pt[0]+25,pt[1]+8,steps=6)
   p.mouse.up()
   p.wait_for_timeout(310)
   assert label(f)!=before and 'ruby' in label(f).lower(),(k,label(f),before)
   committed=label(f)
   p.keyboard.press('Control+z')
   p.wait_for_timeout(160)
   assert label(f)==before
   p.mouse.move(*pt)
   p.mouse.down()
   p.mouse.move(pt[0]-17,pt[1]+10,steps=5)
   p.wait_for_timeout(160)
   assert label(f)!=before
   p.keyboard.press('l')
   p.mouse.move(pt[0]-25,pt[1]+17,steps=4)
   p.mouse.up()
   p.wait_for_timeout(180)
   assert (label(f)==before)==k.endswith('-guided'),(k,label(f),before)
   p.keyboard.press('Control+Shift+z')
   p.wait_for_timeout(180)
   assert (label(f)==committed)==k.endswith('-guided'),(k,label(f),committed)
   f.locator('body').evaluate('e=>e.dataset.old=1')
   p.click('[data-reopen="'+side+'"]')
   f.locator('body:not([data-old]) canvas').first.wait_for(state='attached')
   f.get_by_role('button',name='Ruby',exact=True).click()
   assert label(f)==before,(k,label(f),before)
  p.click('#behavior button:last-child')
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
 p.click('#show')
 assert 'Rollback on' in p.locator('#result').inner_text()
 def export():
  with p.expect_download() as d:p.click('#export')
  return list(csv.DictReader(d.value.path().read_text().splitlines()))
 first=export()
 assert len(first)==n and all(x['design']=='B' and x['interaction']=='Tie' and x['design_after_reveal']==x['interaction_after_reveal']=='false' for x in first)
 p.reload()
 assert export()==first
 p.select_option('#trial',str(n-1))
 assert p.locator('#show').is_disabled()
 p.click('#design button:first-child')
 assert export()[-1]['design_after_reveal']=='true'
 assert not errors,errors
 p.close()
 print(page,w,'passed',flush=True)
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for w in (390,1280):check(b,w,sys.argv[1] if len(sys.argv)>1 else 'Review.html',1)
  b.close()
