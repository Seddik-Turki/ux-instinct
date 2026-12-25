from make import *
from check import sync_playwright,show,readall
def bits(z):
 return [int(t in s) for t,s in zip(['Story 77','Notes 88'],readall(z,name))]
def edit(z,k,text):
 t=show(z,name,k);t.click();t.press('Control+Home');z.page.keyboard.insert_text(text);z.page.wait_for_timeout(650)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport=dict(width=1420,height=890))
 p.set_default_timeout(10000);errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)[:175]))
 assert p.goto('http://127.0.0.1:48731/430/Review').ok
 results=[]
 for i,c in enumerate('AB'):
  p.click('#solo'+c);p.wait_for_timeout(690)
  z=p.locator('#panels iframe').nth(i).element_handle().content_frame()
  with p.context.expect_page() as ev:p.get_by_role('button',name='Link tab '+c).click()
  q=ev.value;q.on('pageerror',lambda e:errors.append(str(e)[:175]))
  q.wait_for_timeout(920);w=q.locator('iframe').element_handle().content_frame()
  assert q.evaluate('window.opener===null')
  assert bits(z)==bits(w)==[0,0]
  p.bring_to_front();edit(z,'label','Story 77. ')
  q.bring_to_front();q.wait_for_timeout(350);seen=bits(w)
  edit(w,'essay','Notes 88. ');p.bring_to_front();p.wait_for_timeout(450)
  both=bits(z)
  p.keyboard.press('Control+z');p.wait_for_timeout(490);undo=bits(z)
  p.keyboard.press('Control+Shift+z');p.wait_for_timeout(460);redo=bits(z)
  q.bring_to_front();q.wait_for_timeout(320);peer=bits(w)
  result=[seen,both,undo,redo,peer];results.append(result);print(result,errors,flush=True)
  q.close()
 assert [[1,0],[1,1],[0,1],[1,1],[1,1]] in results and not errors
 Path('linked.json').write_text(json.dumps(sorted(results)))
 b.close()

