from common import *
from exercise import marker,draft
checks=[]
cache={}
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for page in ['Review','Revision']:
  for w in [390,1280]:
   p=b.new_page(viewport=dict(width=w,height=860))
   p.set_default_timeout(6000)
   assert p.goto('http://127.0.0.1:48731/150/'+page).ok
   for i in range(4):
    p.select_option('#trial',str(i))
    p.click('summary')
    order=p.evaluate('()=>[0,1].map(j=>records[index].id.split("-").slice(0,2).join("-")+"-"+records[index].id.split("-")[2+Number(j===sides[index])])')
    assert not p.locator('#result').inner_text().strip()
    for mode in ['tabs','recipe','queue','keyboard','native','arrows','size','ime','phone','sentKey','sentNative','roundKey','roundNative','interrupt','sequential','chatundo','stale','continuity','rapid']:
     p.select_option('#method',mode)
     for t in range(4):
      assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
      rows=p.locator('#frames tr').evaluate_all('rs=>rs.map(r=>[...r.cells].map(c=>c.textContent))')
      for j,name in enumerate(order):
       from samples import samples
       if name not in cache:cache[name]=samples(out/(name+'.html'))
       expected=cache[name][mode][t]
       assert rows[j]==['AB'[j],*[v or 'Empty' for v in expected]],(page,i,mode,t,j,rows[j])
       checks.append([page,w,i,mode,t,j])
      if t==1 and i==0 and mode=='ime':p.locator('#replay').screenshot(path=page+str(w)+'.png')
      p.click('#forwardStep')
     assert p.locator('#backStep').is_disabled()
     p.click('#forwardStep')
     p.click('#backStep')
     assert p.locator('#backStep').is_disabled()
   p.close()
   print(page,w,len(checks),flush=True)
 b.close()
Path('sequence.json').write_text(json.dumps(checks))
assert len(checks)==2432



