from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-280'))
from workflow import *
name='show2-astra-nudge'
width=int(sys.argv[1])
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport=dict(width=width,height=860))
 p.set_default_timeout(7200)
 err=[]
 p.on('pageerror',lambda e:err.append(str(e)[:155]))
 assert p.goto('http://127.0.0.1:48731/290/Review').ok
 for i,k in enumerate(['note','chat']):
  p.select_option('#trial',str(i))
  side=p.evaluate('sides[index]')
  for j in range(2):
   letter='AB'[j]
   p.click('#solo'+letter)
   def openfield():
    p.wait_for_timeout(950)
    z=p.locator('#panels>section>iframe').nth(j).element_handle().content_frame()
    act(z,name,'home')
    t=field(z,name,k)
    return z,t
   z,t=openfield()
   assert value(t).startswith('Birch 416'),(i,j,err)
   pick=locator(z,cfg[name][k].split('|')[0]+'|select:visible')
   expected=k=='chat' or j==side
   assert bool(pick.count())==expected,(i,j,err)
   if expected:
    option=pick.locator('option').filter(has_text='Hazel 527').first
    pick.select_option(value=option.get_attribute('value'))
    p.wait_for_timeout(490)
    assert value(field(z,name,k)).startswith('Hazel 527')
    if k=='note':save(z,name)
    else:act(z,name,'send')
    p.wait_for_timeout(700)
   p.click('[data-reopen="'+letter+'"]')
   z,t=openfield()
   if k=='note':assert value(t).startswith('Hazel 527' if expected else 'Birch 416'),(i,j,err)
   else:assert loc(z,name,'log').inner_text().count('Hazel 527')==1,(i,j,err)
   assert not err and not p.locator('#result').inner_text().strip()
   rows.append([k,letter,expected])
   print(width,k,letter,'ok',flush=True)
  p.click('#both')
 b.close()
Path('checked'+str(width)+'.json').write_text(json.dumps(rows))
