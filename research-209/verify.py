from pathlib import Path
import json
from playwright.sync_api import sync_playwright
checks=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in [390,1280]:
  p=b.new_page(viewport=dict(width=w,height=860))
  p.set_default_timeout(8000)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:130]))
  assert p.goto('http://127.0.0.1:48731/209/Review').ok
  for i in range(12):
   p.select_option('#trial',str(i))
   p.click('summary')
   order=p.evaluate('()=>[0,1].map(j=>records[index].id.split("-").slice(0,3).join("-").slice(1)+"-"+records[index].id.split("-")[3+Number(j===sides[index])])')
   assert not p.locator('#result').inner_text().strip()
   for mode in ['keys','browser']:
    p.select_option('#method','sent'+mode)
    expect=[json.loads(Path(n+'.'+mode).read_text())['steps'] for n in order]
    for t in range(6):
     assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
     rows=p.locator('#frames tr').evaluate_all('rs=>rs.map(r=>[...r.cells].map(c=>c.textContent))')
     for j in range(2):
      assert rows[j]==['AB'[j],*expect[j][t]],(i,t,rows,order)
      checks.append([w,order[j],mode,t])
     if i==0 and t==4 and mode=='keys':p.locator('#replay').screenshot(path='replay'+str(w)+'.png')
     p.click('#forwardStep')
   assert p.locator('#panels>section>iframe').count()==2
   for j in range(2):p.locator('#panels>section>iframe').nth(j).content_frame.locator('body').wait_for()
  print(w,len(checks),errors,flush=True)
  assert not errors
  p.close()
 b.close()
assert len(checks)==576
Path('checks.json').write_text(json.dumps(checks))
