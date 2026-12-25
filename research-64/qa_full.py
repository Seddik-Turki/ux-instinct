from editor import *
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
   if page=='History.html':
    expected=read(out/(k+'.replay'))
    assert text(f).input_value()[:60]==expected['current']
    seen=set()
    def capture():
     alltext=f.locator('body').inner_text()+'\n'+f.locator('textarea:visible').first.input_value()
     seen.update(v for v in ['Stew 229','Roast 553'] if v in alltext)
    capture()
    btn(f,'History').click()
    p.wait_for_timeout(220)
    capture()
    for x in f.locator('select:visible').all():
     for idx in range(x.locator('option').count()):
      if not x.locator('option').nth(idx).is_disabled():
       x.select_option(index=idx)
       p.wait_for_timeout(60)
       capture()
    for x in f.get_by_role('button',name=re.compile(r'Draft \d+',re.I)).all():
     x.click()
     p.wait_for_timeout(60)
     capture()
    assert sorted(seen)==expected['visible'],(k,seen,expected['visible'])
    f.locator('body').evaluate('e=>e.dataset.previous=1')
    p.click('[data-reopen="'+side+'"]')
    f.locator('body:not([data-previous]) textarea').first.wait_for()
    assert text(f).input_value()[:60]==expected['current']
   elif k.startswith('orbit'):
    assert f.locator('canvas').first.evaluate("e=>e.width>100&&e.height>100")
    f.get_by_role('button',name=re.compile('^Dial$',re.I)).first.click()
    p.wait_for_timeout(100)
    assert 'dial' in f.locator('output').first.inner_text().lower()
   else:
    btn(f,'Accept').click()
    p.wait_for_timeout(130)
    assert text(f).input_value()==read(out/(k+'.results'))[str(w)]['accept']['applied']['text']
  p.click('#behavior button:last-child')
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
 p.click('#show')
 assert 'Revision on' in p.locator('#result').inner_text()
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
  for page,n in [('Fullscreen.html',2)]:
   if len(sys.argv)>1 and page!=sys.argv[1]:continue
   for w in (390,1280):check(b,w,page,n)
  b.close()

 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for d in [out,root/'revision']:
   for f in d.glob('orbit-*-guided.html'):suite(b,f,[])
  b.close()
