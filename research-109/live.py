from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-98').resolve()))
from camera import *
class Panel:
 def __init__(self,p,f):
  self.locator=f.content_frame.locator
  self.wait_for_timeout=p.wait_for_timeout
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 tests=[]
 for gallery in ('Review','Revision'):
  p=b.new_page(viewport=dict(width=1280,height=860))
  p.set_default_timeout(4500)
  assert p.goto('http://127.0.0.1:48731/109/'+gallery).ok
  for i in range(4):
   p.select_option('#trial',str(i))
   p.click('summary')
   for j,side in enumerate('AB'):
    p.click('#solo'+side)
    f=p.locator('#panels > section > iframe').nth(j)
    f.evaluate("f=>{f.style.width='1280px';f.style.height='860px';f.style.position='fixed';f.style.top='0';f.style.left='0';f.style.zIndex='1000'}")
    p.wait_for_timeout(600)
    panel=Panel(p,f)
    canvas=panel.locator('canvas').first
    x,y=canvas.evaluate(find)[0][:2]
    a=coordinates(panel)
    p.locator('[data-arm=capture]').evaluate('b=>b.click()')
    p.wait_for_timeout(150)
    p.mouse.move(x,y)
    p.mouse.down()
    p.mouse.move(x+19,y+5,steps=5)
    preview=coordinates(panel)
    p.mouse.move(x+60,y+24,steps=6)
    p.mouse.up()
    z=coordinates(panel)
    status=p.locator('output').nth(j).inner_text()
    name=p.evaluate('j=>records[index].id.split("-").slice(0,2).join("-")+"-"+records[index].id.split("-")[2+Number(j===sides[index])]',j)
    expected=read(Path('outputs',name+'.capture'))['rollback']
    tests.append(dict(name=name,status=status,preview=isolated(a,preview),rollback=z==a,expected=expected))
    f.evaluate("f=>f.removeAttribute('style')")
    print(tests[-1],flush=True)
   p.click('#both')
  p.close()
 b.close()
 Path('live.json').write_text(json.dumps(tests))
 assert all(t['status']=='Capture released' and t['preview'] and t['rollback']==t['expected'] for t in tests)
