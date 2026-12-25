from common import *
from exercise import marker,draft
checks=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for page in ['Review','Revision']:
  for w in [390,1280]:
   p=b.new_page(viewport=dict(width=w,height=860))
   p.set_default_timeout(6000)
   assert p.goto('http://127.0.0.1:48731/121/'+page).ok
   for i in range(4):
    p.select_option('#trial',str(i))
    p.click('summary')
    order=p.evaluate('()=>[0,1].map(j=>records[index].id.split("-").slice(0,2).join("-")+"-"+records[index].id.split("-")[2+Number(j===sides[index])])')
    assert not p.locator('#result').inner_text().strip()
    for mode in ['native','history']:
     p.select_option('#method',mode)
     for t in range(5):
      assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
      rows=p.locator('#frames tr').evaluate_all('rs=>rs.map(r=>[...r.cells].map(c=>c.textContent))')
      for j,name in enumerate(order):
       f=out/(name+'.'+mode)
       raw=read(f)
       a,c=[marker+raw['initial'][0],draft] if not t else raw[('' if mode=='native' else 'after')+str(t-1)]
       assert rows[j]==['AB'[j],a[:24].strip()+'…',c or 'Empty'],(page,i,mode,t,j,rows[j])
       checks.append([page,w,i,mode,t,j])
      if t==1 and i==0 and mode=='native':p.locator('#replay').screenshot(path=page+str(w)+'.png')
      p.click('#forwardStep')
     assert p.locator('#backStep').is_disabled()
     p.click('#forwardStep')
     p.click('#backStep')
     assert p.locator('#backStep').is_disabled()
   p.close()
   print(page,w,len(checks),flush=True)
 b.close()
Path('sequence.json').write_text(json.dumps(checks))
assert len(checks)==320
