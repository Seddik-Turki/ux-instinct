from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-117').resolve()))
from navigation import *
class Panel:
 def __init__(self,p,frame):
  self.locator=frame.locator
  self.get_by_text=frame.get_by_text
  self.wait_for_timeout=p.wait_for_timeout
def verify_pair(p,idx,j,w):
 name=p.evaluate('j=>records[index].id.split("-").slice(0,2).join("-")+"-"+records[index].id.split("-")[2+Number(j===sides[index])]',j)
 fr=p.locator('#panels>section>iframe').nth(j)
 c=fr.content_frame.locator('canvas').first
 c.wait_for()
 panel=Panel(p,fr.content_frame)
 label=name_button(panel)
 label.wait_for(timeout=4300)
 before=coordinates(panel)
 label.click();p.wait_for_timeout(250)
 p.keyboard.down('ArrowRight')
 first=coordinates(panel)
 for _ in range(4):p.keyboard.down('ArrowRight')
 p.keyboard.up('ArrowRight')
 after=coordinates(panel)
 result=dict(app=name,side='AB'[j],width=w,frameWidth=fr.evaluate('f=>f.clientWidth'),before=before,after=after,right=isolated(before,after) and after[1][0]>first[1][0]>before[1][0])
 result['scroll']=fr.content_frame.locator('html').evaluate("el=>el.scrollWidth>innerWidth+1")
 if result['right']:
  p.keyboard.press('Control+z')
  result['undo']=coordinates(panel)==before
 assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
 return result
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 rows=[]
 for w in [1280,390]:
  p=b.new_page(viewport=dict(width=w,height=860))
  p.set_default_timeout(5500)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:120]))
  assert p.goto('http://127.0.0.1:48731/178/'+sys.argv[1]).ok
  assert p.locator('#submitVote').is_disabled()
  assert p.locator('#trial option').count()==4
  for i in range(4):
   p.select_option('#trial',str(i))
   p.click('#design button:last-child')
   assert p.locator('#submitVote').is_enabled()
   p.click('summary')
   p.wait_for_timeout(640)
   for j,side in enumerate('AB'):
    if True:p.click('#solo'+side)
    else:p.click('#both')
    try:r=verify_pair(p,i,j,w)
    except Exception as exc:r=dict(width=w,index=i,side=side,issue=repr(exc)[:180])
    rows.append(r)
    print(w,i,side,r.get('app'),r.get('right'),r.get('undo'),r.get('scroll'),r.get('issue'),flush=True)
   p.click('#behavior button:last-child')
   p.click('#both')
  assert not errors,errors
  p.close()
 b.close()
 Path('solo'+sys.argv[1]+'.json').write_text(json.dumps(rows))
 assert all(not r.get('issue') for r in rows)





