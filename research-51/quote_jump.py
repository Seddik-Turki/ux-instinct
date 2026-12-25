"""Supplemental quote identity test. Both possible sources have the same sender and message body."""
from relay import *
def jump(tab,r,w):
 p=tab()
 room(p,'Platform')
 def send(msg):
  field(p).fill(msg)
  p.locator('#send').click()
  p.wait_for_timeout(340)
 log=p.locator(':is(#messages,#list,[role=log])').first
 rows=log.locator('article')
 def matching(text):
  return rows.filter(has=p.locator('.body',has_text=re.compile('^'+text+'$')))
 same='Ready 414'
 send(same)
 send('Gate 1 now open')
 send(same)
 assert matching(same).count()==2,'both identical sends must be present'
 for i in range(6):send('Shift note '+str(i+1))
 origin=matching(same).nth(1)
 origin.hover()
 origin.get_by_role('button',name=re.compile('reply',re.I)).first.click()
 send('Which track 847')
 response=matching('Which track 847')
 q=response.locator('.quote,blockquote,button').filter(has_text=same).first
 r['quoted']=q.count()>0
 if not r['quoted']:return
 q.scroll_into_view_if_needed()
 r['before']=q.bounding_box()['y']
 r['control']=q.evaluate("e=>e.tagName")
 q.click()
 p.wait_for_timeout(500)
 r['exact_focus']=origin.evaluate('e=>e.contains(document.activeElement)')
 r['first_focus']=matching(same).first.evaluate('e=>e.contains(document.activeElement)')
 button=p.get_by_role('button',name=re.compile('return|back to',re.I)).first
 r['return_control']=button.count()>0 and button.is_visible()
 if not r['return_control']:
  r['success']=False
  return
 button.click()
 p.wait_for_timeout(500)
 r['focus_returned']=q.evaluate('e=>e===document.activeElement')
 r['after']=q.bounding_box()['y']
 r['success']=r['exact_focus'] and r['focus_returned'] and abs(r['after']-r['before'])<4
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('relay-*.html')):
   dest=root/(f.stem+'-jump.json')
   if dest.exists() or not f.with_suffix('.json').exists():continue
   results={}
   for w in (390,1280):
    with application(b,f,w) as (tab,errors):
     r=results[w]={'errors':errors}
     try:jump(tab,r,w)
     except Exception as e:r['unclear']=str(e)[:140] or type(e).__name__
     print(f.stem,w,r,flush=True)
   dest.write_text(json.dumps(results,indent=2),encoding='utf8')
  b.close()
