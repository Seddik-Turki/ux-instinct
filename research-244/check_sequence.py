from transfer import *
import sys

from common import *
from exercise import marker,draft
checks=[]
cache={}
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for page in ['Review']:
  for w in [390,1280]:
   p=b.new_page(viewport=dict(width=w,height=860))
   p.set_default_timeout(6000)
   assert p.goto('http://127.0.0.1:48731/244/'+page).ok
   for i in range(4):
    p.select_option('#trial',str(i))
    p.click('summary')
    order=p.evaluate('()=>[0,1].map(j=>records[index].id.split("-").slice(0,2).join("-")+"-"+records[index].id.split("-")[2+Number(j===sides[index])])')
    assert not p.locator('#result').inner_text().strip()
    for mode in [rep+mode for rep in ['one','two','visit'] for mode in modes]+['draftplain','draftsame','draftchanged','draftpending','handoff','handoff2','handoff3','handoffWait','sentkeys','sentbrowser','chatfirst','editorfirst','unfinished','departure','mixedkeys','mixedbrowser','pendingoffline','pendingonline','intentional']:
     p.select_option('#method',mode)
     for t in range(7 if mode.startswith('draft') else 4 if mode=='unfinished' or mode.startswith('pending') else 5 if mode=='intentional' or mode.startswith('handoff') or mode.startswith('mixed') else 6 if mode in ['sentkeys','sentbrowser','departure','chatfirst','editorfirst'] else 8):
      assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
      rows=p.locator('#frames tr').evaluate_all('rs=>rs.map(r=>[...r.cells].map(c=>c.textContent))')
      for j,name in enumerate(order):
       from samples import samples
       if name not in cache:cache[name]=samples(out/(name+'.html'))
       expected=cache[name][mode][t]
       assert rows[j]==['AB'[j],*[v or 'Empty' for v in expected]],(page,i,mode,t,j,rows[j])
       checks.append([page,w,i,mode,t,j])
      if t==3 and i==0 and mode=='onechatkeys':p.locator('#replay').screenshot(path=page+str(w)+'.png')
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
assert len(checks)==3216



