from verify import *
from edit import stale as changed
from retry import fault
def retired(tab,r,w):
 p=tab()
 prepare(p)
 p.wait_for_timeout(600)
 q=tab()
 resume(q)
 r['shared']=state(q)['values']==[title,story]
 if not r['shared']:return
 q.bring_to_front()
 button(q,'file entry').click()
 q.wait_for_timeout(500)
 r['after']=state(q)
 q.close()
 p.bring_to_front()
 if field(p,1).count():
  field(p,1).focus()
  p.keyboard.press('Home')
  p.wait_for_timeout(400)
 r['staleView']=state(p)
 z=reopen(tab,p)
 r['pairs']=z.evaluate('Object.entries(localStorage)')
 resume(z)
 r['final']=state(z)
 r['resurrected']=r['final']['values']==[title,story]
 a=button(z,'archive')
 if a.count():a.click();z.wait_for_timeout(260)
 r['archive']=z.locator('body').inner_text()[:320]
 r['filed']=title.lower() in r['archive'].lower()
