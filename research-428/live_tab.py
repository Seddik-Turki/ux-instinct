from check import here
from identify import identify
from probe import *
url='http://127.0.0.1:48731/'+'428'+'/Review'
revision='Revision' in sys.argv
if revision:url=url.replace('/Review','/Revision')
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])
 p=b.new_page(viewport=dict(width=1280,height=860))
 p.set_default_timeout(30000)
 results=[]
 assert p.goto(url).ok
 for i in range(4):
  p.select_option('#trial',str(i))
  p.wait_for_timeout(390)
  for j,label in enumerate('AB'):
   p.click('#solo'+label);source=identify(p);n=source.stem
   cfg[n]=read(source.parent.parent/'selectors.json')[n]
   with p.context.expect_page() as e:p.get_by_role('button',name='Open '+label+' in a new tab').click()
   errors=[];q=e.value
   q.on('pageerror',lambda ex,local=errors:local.append(ex.stack[:300]))
   q.wait_for_load_state()
   q.wait_for_timeout(730)
   z=q.locator('iframe').first.element_handle().content_frame()
   assert q.evaluate('window.opener===null && document.body.children.length===1')
   assert z.evaluate('[innerWidth,innerHeight]')==q.evaluate('[innerWidth,innerHeight]')
   t=show(z,n,'chat')
   if cfg[n].get('noChat'):
    assert not t.is_visible() and z.locator('[id=chat]').count()==2
    field=show(z,n,'label');field.click();q.keyboard.insert_text('Paper 65')
    assert 'Paper 65' in val(field) and not errors
    results.append([i,label,'chat hidden','writing passed',errors]);q.close();continue
   t.click();q.keyboard.insert_text('Gem 692')
   t.press('End')
   q.keyboard.insert_text('!')
   q.wait_for_timeout(420)
   assert val(t)=='Gem 692!'
   button=locate(z,n,'send')
   disabled=button.is_disabled()
   if not disabled:button.click()
   elif cfg[n].get('enterFallback'):t.press('Enter')
   q.wait_for_timeout(600)
   sent='Gem 692!' in locate(z,n,'log').inner_text() and not val(locate(z,n,'chat'))
   assert sent and not errors,(n,errors)
   q.close()
   print(i,label,'OK',flush=True)
   results.append([i,label,disabled,sent,errors])
 Path(('old-' if revision else '')+'tabChecks.json').write_text(json.dumps(results))
 b.close()






