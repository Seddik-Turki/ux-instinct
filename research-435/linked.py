from make import *
from check import sync_playwright,show,readall
def bits(z):
 return [int(t in readall(z,name)[0]) for t in ['Mint 71','Amber 82']]
def edit(z,k,text):
 t=show(z,name,k);t.click();t.press('Control+Home' if 'Mint' in text else 'Control+End');z.page.keyboard.insert_text(text);z.page.wait_for_timeout(650)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport=dict(width=1420,height=890))
 p.set_default_timeout(10000);errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)[:175]))
 assert p.goto('http://127.0.0.1:48731/435/Review').ok
 results=[]
 for i,c in enumerate('AB'):
  p.click('#solo'+c);p.wait_for_timeout(690)
  z=p.locator('#panels iframe').nth(i).element_handle().content_frame()
  edit(z,'label','Mint 71. ')
  with p.context.expect_page() as ev:p.get_by_role('button',name='Link tab '+c).click()
  q=ev.value;q.on('pageerror',lambda e:errors.append(str(e)[:175]))
  q.wait_for_timeout(920);w=q.locator('iframe').element_handle().content_frame()
  assert q.evaluate('window.opener===null')
  assert bits(z)==bits(w)==[1,0]

  q.bring_to_front();q.wait_for_timeout(350);seen=bits(w)
  edit(w,'label',' Amber 82.');p.bring_to_front();p.wait_for_timeout(450)
  both=bits(z);show(z,name,'label').click()
  p.keyboard.press('Control+z');p.wait_for_timeout(490);undo=bits(z)
  assert bits(w)==undo
  p.keyboard.press('Control+Shift+z');p.wait_for_timeout(460);redo=bits(z)
  q.bring_to_front();q.wait_for_timeout(320);peer=bits(w)
  result=[seen,both,undo,redo,peer];results.append(result);print(result,errors,flush=True)
  q.close()
 assert [[1,0],[1,1],[0,1],[1,1],[1,1]] in results and [[1,0],[1,1],[1,0],[1,1],[1,1]] in results and not errors
 Path('linked.json').write_text(json.dumps(sorted(results)))
 b.close()


