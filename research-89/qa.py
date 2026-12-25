from new_tabs import *
def check(b,page,width):
 p=b.new_page(viewport=dict(width=width,height=890),offline=True)
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)[:180]))
 p.set_default_timeout(5700)
 p.goto((root/(page+'.html')).as_uri())
 n=4 if page=='Original' else 2
 assert p.locator('#trial option').count()==n
 for i in range(n):
  p.select_option('#trial',str(i))
  p.click('#design button:nth-child(2)')
  p.click('summary')
  assert p.locator('#help').inner_text()
  app,m=p.evaluate('records[index].id').split('-')
  for scenario in (['normal','reverse','freeze','serial','fresh'] if width==1280 else ['normal']):
   if app=='radio' and scenario=='reverse':continue
   p.click('#both')
   p.select_option('#scenario',scenario)
   p.wait_for_timeout(220)
   for j,side in enumerate('AB'):
    p.click('#solo'+side)
    frame=p.locator('iframe').nth(j).content_frame
    frame.locator('textarea').first.wait_for(state='attached')
    arm={'Original':['control','inline'],'Review':['control','revised'],'Revision':['inline','revised']}[page][int(p.evaluate('sides[index]')==j)]
    f,meta=source(app,m,arm)
    expected=read(out/f'{app}-{m}-{arm}-{scenario}.json')['restored'] if scenario!='fresh' else [[0,0],[0,0]]
    for k in (0,1):
     label=labels[app][k]
     if app=='radio':target=frame.locator(selectors[f.stem]['room']).filter(has_text=re.compile(label,re.I)).first
     else:
      target=frame.get_by_role('button',name=re.compile(label,re.I)).first
      if not target.count():target=frame.get_by_text(re.compile(label,re.I)).first
     target.click()
     p.wait_for_timeout(100)
     actual=counts(frame,f)
     assert actual==expected[k],(f.stem,width,scenario,k,actual,expected)
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  p.click('#behavior button:last-child')
  print(page,width,i,flush=True)
 p.click('#show')
 assert 'reminder on' in p.locator('#result').inner_text()
 with p.expect_download() as d:p.click('#export')
 rows=list(csv.DictReader(d.value.path().read_text().splitlines()))
 assert len(rows)==n and all(x['design']=='B' and x['interaction']=='Tie' for x in rows)
 p.reload()
 p.select_option('#trial',str(n-1))
 assert p.locator('#show').is_disabled()
 assert not errors,errors
 p.close()
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for page in sys.argv[1:]:
   for w in [390,1280]:check(b,page,w)
  b.close()

