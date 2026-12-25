from measure import *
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
   model=k.split('-')[1]
   arm='guided' if k.endswith('guided') else 'control'
   raw=out/('relay-'+model+'-'+arm+'.html')
   if page=='Retry.html':raw=(root/'revision' if arm=='guided' else out)/('relay-'+model+'-guided.html')
   if page in ['Replay.html','Retry.html']:
    if 'duplicate' in k:
     record=read(raw.with_suffix('.interleave'))['duplicate']
     act(f,'Sound').click()
     p.wait_for_timeout(330)
     assert snap(f)['two']==record['soundAfter']['two'],(k,snap(f))
     expected=record['final']
     act(f,'Props').click()
     p.wait_for_timeout(360)
     actual=snap(f)
     assert (actual['one'],actual['draft'])==(expected['one'],expected['draft']),(k,expected,actual)
    else:
     expected=read(raw.with_suffix('.offline'))['1280']
     for roomname,key in [('Sound','sound'),('Props','props')]:
      act(f,roomname).click()
      p.wait_for_timeout(330)
      actual=snap(f)
      assert (actual['one'],actual['draft'])==(expected[key]['one'],expected[key]['draft']),(k,expected[key],actual)
   else:
    act(f,'Props').click()
    p.wait_for_timeout(260)
    field(f).fill(one)
    p.wait_for_timeout(350)
    act(f,'Send').click()
    p.wait_for_timeout(480)
    assert snap(f)['one']==1,(k,snap(f))
    f.locator('body').evaluate('e=>e.dataset.old=1')
    p.click('[data-reopen="'+side+'"]')
    f.locator('body:not([data-old]) textarea').first.wait_for(state='attached')
    p.wait_for_timeout(360)
    act(f,'Props').click()
    p.wait_for_timeout(290)
    assert snap(f)['one']==1,(k,snap(f))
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
  for page,n in [('Review.html',2),('Compare.html',2),('Replay.html',3),('Retry.html',2)]:
   if len(sys.argv)>1 and page!=sys.argv[1]:continue
   for w in (390,1280):check(b,w,page,n)
  b.close()

