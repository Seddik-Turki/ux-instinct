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
   if page=='Return.html':
    expected=read(out/(k+'.saved'))
    resume(f)
    p.keyboard.type('blue')
    p.wait_for_timeout(110)
    result=field(f,1).input_value()
    assert result==expected['after']['values'][1],(k,result,expected['after'])
   else:
    field(f,0).fill(title)
    field(f,1).fill(story)
    p.wait_for_timeout(580)
    f.locator('body').evaluate('e=>e.dataset.old=1')
    p.click('[data-reopen="'+side+'"]')
    f.locator('body:not([data-old]) textarea').first.wait_for(state='attached')
    p.wait_for_timeout(200)
    resume(f)
    assert field(f,1).input_value()==story,(k,'lost')
  p.click('#behavior button:last-child')
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
 p.click('#show')
 assert 'Guide on' in p.locator('#result').inner_text()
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
  for page,n in [('Return.html',int(sys.argv[1])),('Review.html',int(sys.argv[1]))]:
   if len(sys.argv)>2 and page!=sys.argv[2]:continue
   for w in (390,1280):check(b,w,page,n)
  b.close()
