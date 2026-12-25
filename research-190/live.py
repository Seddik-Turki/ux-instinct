import sys
sys.path.append('../research-181')
from test import *
class Panel:
 def __init__(self,p,frame):
  self.locator=frame.locator
  self.get_by_text=frame.get_by_text
  self.get_by_role=frame.get_by_role
  self.wait_for_timeout=p.wait_for_timeout
  self.keyboard=p.keyboard
def verify(p,j,w):
 name=p.evaluate('j=>records[index].id.split("-").slice(0,2).join("-")+"-"+records[index].id.split("-")[2+Number(j===sides[index])]',j)
 fr=p.locator('#panels>section>iframe').nth(j)
 panel=Panel(p,fr.content_frame)
 panel.locator('canvas:visible').first.wait_for()
 r=dict(name=name,w=w,frameWidth=fr.evaluate('e=>e.clientWidth'))
 pick(panel,name,'piano')
 a=r['start']=coords(panel,name)
 p.keyboard.down('ArrowRight')
 h=r['first']=coords(panel,name)
 for _ in range(4):p.keyboard.down('ArrowRight')
 p.keyboard.up('ArrowRight')
 v=r['hold']=coords(panel,name)
 u=r['undo']=press(panel,name,'Control+z')
 orig=read(out/(name+'.same'))
 r['moved']=change(a,v,1)
 r['grouped']=r['moved'] and u==a
 r['match']=r['moved']==change(orig['start'],orig['hold'],1)
 r['overflow']=panel.locator('html').evaluate('e=>e.scrollWidth>innerWidth+1')
 return r
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 rows=[]
 for w in [1280,390]:
  p=b.new_page(viewport=dict(width=w,height=860))
  p.set_default_timeout(6000)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:160]))
  assert p.goto('http://127.0.0.1:48731/190/'+sys.argv[1]).ok
  assert p.locator('#submitVote').is_disabled()
  for i in range(4):
   p.select_option('#trial',str(i))
   p.click('#design button:last-child')
   assert p.locator('#submitVote').is_enabled()
   p.click('summary')
   p.wait_for_timeout(770)
   for j,side in enumerate('AB'):
    p.click('#solo'+side)
    p.wait_for_timeout(540)
    try:r=verify(p,j,w)
    except Exception as ex:r=dict(w=w,i=i,j=j,issue=repr(ex)[:220])
    rows.append(r)
    Path('live'+sys.argv[1]+'.json').write_text(json.dumps(rows))
    print(w,i,side,r.get('name'),r.get('match'),r.get('issue'),flush=True)
   p.click('#behavior button:last-child')
   p.click('#both')
  assert not errors,errors
  p.close()
 b.close()
