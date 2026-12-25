from pathlib import Path
from playwright.sync_api import sync_playwright
import sys,json
page=sys.argv[1]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 log=[]
 for w in [390,1280]:
  p=b.new_page(viewport=dict(width=w,height=870))
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:100]))
  p.set_default_timeout(4500)
  assert p.goto('http://127.0.0.1:48731/103/'+page).ok
  for i in range(4):
   p.select_option('#trial',str(i))
   p.click('#design button:last-child')
   assert p.locator('#submitVote').is_enabled()
   p.click('summary')
   for order in ['other','owner']:
    p.select_option('#order',order)
    for step in range(6):
     assert p.locator('#caption').inner_text().startswith(str(step+1))
     assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
     for j in range(2):
      name=p.evaluate('j=>records[index].id.split("-").slice(0,2).join("-")+"-"+records[index].id.split("-")[2+Number(j===sides[index])]',j)
      r=json.loads(Path('outputs',name+'.'+order).read_text())
      poses=r[['start','first','second','partial','continued','final'][step]]
      actual=p.locator('#plots > div').nth(j).locator('circle').evaluate_all("cs=>cs.slice(3).map(c=>[+c.getAttribute('cx'),+c.getAttribute('cy')])")
      center=any(n<0 for xy in r['start'] for n in xy)
      assert all(abs(n+(5 if k==0 else 3)*center-actual[o][k])<0.001 for o,xy in enumerate(poses) for k,n in enumerate(xy))
      log.append([w,name,order,step,j])
     p.locator('#nextStep').evaluate('b=>b.click()')
   for j,side in enumerate('AB'):
    p.click('#solo'+side)
    p.locator('#panels iframe').nth(j).content_frame.locator('canvas').first.wait_for()
   p.click('#both')
   assert not errors,errors
   print(page,w,i,len(log),flush=True)
  p.close()
 b.close()
 Path('qa'+page+'.json').write_text(json.dumps(log))
