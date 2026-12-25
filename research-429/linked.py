from make import *
from check import sync_playwright,angles
def setangle(z,i,v):
 t=z.locator('#angle'+str(i));t.fill(str(v));t.press('Enter');t.press('Tab');z.page.wait_for_timeout(660)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport=dict(width=1420,height=890))
 p.set_default_timeout(10000);errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)[:175]))
 assert p.goto('http://127.0.0.1:48731/429/Review').ok
 results=[]
 for i,c in enumerate('AB'):
  p.click('#solo'+c);p.wait_for_timeout(690)
  z=p.locator('#panels iframe').nth(i).element_handle().content_frame()
  with p.context.expect_page() as ev:p.get_by_role('button',name='Link tab '+c).click()
  q=ev.value;q.on('pageerror',lambda e:errors.append(str(e)[:175]))
  q.wait_for_timeout(920);w=q.locator('iframe').element_handle().content_frame()
  assert q.evaluate('window.opener===null')
  assert angles(w,name)==angles(z,name)==[76,63]
  p.bring_to_front();setangle(z,0,91)
  q.bring_to_front();q.wait_for_timeout(330);seen=angles(w,name)
  setangle(w,1,101);p.bring_to_front();p.wait_for_timeout(440)
  both=angles(z,name)
  z.locator('#undo').click();p.wait_for_timeout(490);undo=angles(z,name)
  z.locator('#redo').click();p.wait_for_timeout(460);redo=angles(z,name)
  q.bring_to_front();q.wait_for_timeout(320);peer=angles(w,name)
  result=[seen,both,undo,redo,peer];results.append(result);print(result,errors,flush=True)
  q.close()
 assert [[91,63],[91,101],[76,101],[91,101],[91,101]] in results and not errors
 Path('linked.json').write_text(json.dumps(sorted(results)))
 b.close()
