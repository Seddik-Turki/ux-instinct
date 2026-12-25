from probe import *
url='http://127.0.0.1:48731/'+'410'+'/Revision'
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport=dict(width=1280,height=860))
 p.set_default_timeout(16000)
 results=[]
 assert p.goto(url).ok
 for i in range(4):
  p.select_option('#trial',str(i))
  p.wait_for_timeout(390)
  for j,label in enumerate('AB'):
   side=p.evaluate('sides[index]')
   n=p.evaluate('records[index].id.slice(8)')+('-nudge' if j==side else '-control')
   if j!=side:
    n=n.replace('-control','-nudge')
    cfg[n]=read(root.parent/'research-408'/'selectors.json')[n]
   else:cfg[n]=read(root/'selectors.json')[n]
   p.click('#solo'+label)
   with p.context.expect_page() as e:p.get_by_role('button',name='Open '+label+' in a new tab').click()
   errors=[];q=e.value
   q.on('pageerror',lambda ex,local=errors:local.append(ex.stack[:300]))
   q.wait_for_load_state()
   q.wait_for_timeout(730)
   z=q.locator('iframe').first.element_handle().content_frame()
   assert q.evaluate('window.opener===null && document.body.children.length===1')
   assert z.evaluate('[innerWidth,innerHeight]')==q.evaluate('[innerWidth,innerHeight]')
   t=show(z,n,'chat')
   t.click();q.keyboard.insert_text('Gem 692')
   t.press('End')
   q.keyboard.insert_text('!')
   q.wait_for_timeout(420)
   assert val(t)=='Gem 692!'
   original=n.endswith('astra-nudge') and j==side
   button=locate(z,n,'send')
   disabled=button.is_disabled()
   if not disabled:button.click()
   q.wait_for_timeout(600)
   sent='Gem 692!' in locate(z,n,'log').inner_text() and not val(locate(z,n,'chat'))
   if original:
    print('Original app',n,disabled,sent,[e[:90] for e in errors[:2]],flush=True)
    assert all(any(t in e for t in ['setSelectionRange',"reading 'f'","reading 'trim'"]) for e in errors),errors
   else:assert sent and not errors,(n,errors)
   q.close()
   print(i,label,'OK',flush=True)
   results.append([i,label,disabled,sent,errors])
 Path('rev-tabs.json').write_text(json.dumps(results))
 b.close()





