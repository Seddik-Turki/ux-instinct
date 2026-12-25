from verify import *
import csv
def check(b,w,page,n):
 p=b.new_page(viewport=dict(width=w,height=850),offline=True)
 p.set_default_timeout(4100)
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)[:200]))
 p.goto((root/page).as_uri())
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
   x=text(f)
   original=x.input_value()
   x.focus()
   p.keyboard.press('Control+Home')
   p.keyboard.insert_text('At low tide. ')
   btn(f,'Accept').click()
   p.wait_for_timeout(280)
   src=out/(k+'.results') if k.endswith('-guided') else prior/(('page-astra-guided' if page=='Revision.html' else k)+'.results')
   expected=read(src)[str(w)]['accept']
   assert state(f)==expected['applied']
   x.focus()
   p.keyboard.press('Control+z')
   p.wait_for_timeout(320)
   assert state(f)==expected['undo']
   p.keyboard.press('Control+Shift+z')
   p.wait_for_timeout(320)
   assert state(f)==expected['redo']
   p.wait_for_timeout(900)
   f.locator('body').evaluate('e=>e.dataset.old=1')
   p.click('[data-reopen="'+side+'"]')
   f.locator('body:not([data-old]) textarea').wait_for()
   p.wait_for_timeout(330)
   assert state(f)==read(src)[str(w)]['reopen']['returned'],(k,state(f))
  p.click('#behavior button:last-child')
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
 p.click('#show')
 assert 'Candidate on' in p.locator('#result').inner_text()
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
