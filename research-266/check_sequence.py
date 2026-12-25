from inspect_runs import *
from playwright.sync_api import sync_playwright
checks=[]
cache={}
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for page in ['Review']:
  for w in [390,1280]:
   p=b.new_page(viewport=dict(width=w,height=860))
   p.set_default_timeout(6000)
   assert p.goto('http://127.0.0.1:48731/266/'+page).ok
   for i in range(1):
    p.select_option('#trial',str(i))
    p.click('summary')
    n=234 if i<4 else 244
    prefix='show'+str(1+(i%4)//2)+'-'+('astra' if i%2==0 else 'sol')+'-'
    order=[a for a in p.evaluate("[0,1].map(j=>j===sides[index]?'adjusted':'original')")]
    assert not p.locator('#result').inner_text().strip()
    for mode in modes:
     p.select_option('#method',mode)
     for t in range(len(present(trial('original',mode),mode))):
      assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
      rows=p.locator('#frames tr').evaluate_all('rs=>rs.map(r=>[...r.cells].map(c=>c.textContent))')
      for j,name in enumerate(order):
       
       expected=present(trial(name,mode),mode)[t]
       assert rows[j]==['AB'[j],*[v or 'Empty' for v in expected]],(page,i,mode,t,j,rows[j])
       checks.append([page,w,i,mode,t,j])
      if t==3 and i==0 and mode=='offline':p.locator('#replay').screenshot(path=page+str(w)+'.png')
      p.click('#forwardStep')
     assert p.locator('#backStep').is_disabled()
     p.click('#forwardStep')
     p.click('#backStep')
     p.focus('#forwardStep')
     p.keyboard.press('ArrowRight')
     assert p.evaluate('step')==1
     p.keyboard.press('ArrowLeft')
     assert p.locator('#backStep').is_disabled()
   p.close()
   print(page,w,len(checks),flush=True)
 b.close()
Path('sequence.json').write_text(json.dumps(checks))
assert len(checks)==152



