from probe import *
url='http://127.0.0.1:48731/'+'388'+'/Review'
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport=dict(width=1280,height=860))
 p.set_default_timeout(6500)
 errors=[];results=[]
 assert p.goto(url).ok
 for i in range(4):
  p.select_option('#trial',str(i))
  p.wait_for_timeout(388)
  for j,label in enumerate('AB'):
   side=p.evaluate('sides[index]')
   n=p.evaluate('records[index].id.slice(8)')+('-nudge' if j==side else '-control')
   p.click('#solo'+label)
   with p.context.expect_page() as e:p.get_by_role('button',name='Open '+label+' in a new tab').click()
   q=e.value
   q.on('pageerror',lambda ex:errors.append(str(ex)[:100]))
   q.wait_for_load_state()
   q.wait_for_timeout(730)
   z=q.locator('iframe').first.element_handle().content_frame()
   assert q.evaluate('window.opener===null && document.body.children.length===1')
   assert z.evaluate('[innerWidth,innerHeight]')==q.evaluate('[innerWidth,innerHeight]')
   if cfg[n].get('blockedChat'):
    act(z,n,'chatTab')
    assert not loc(z,n,'chat').is_visible() and not errors
    results.append([i,label,'chat unavailable'])
    q.close()
    continue
   if cfg[n].get('fatal'):
    if n=='show1-astra-nudge':
     z.locator('button#viewPlan').click()
     assert not z.frame_locator('#chatFrame').locator('input,textarea').count()
    else:
     z.locator('#chat-tab').click()
     assert not z.locator('#message').is_visible()
    assert all(cfg[n]['fatal'] in v for v in errors)
    errors.clear()
    q.close()
    results.append([i,label,'startup failure reproduced'])
    continue
   for k in ['note','chat']:
    if k=='chat' and 'closeEdit' in cfg[n] and loc(z,n,'closeEdit').is_visible():act(z,n,'closeEdit')
    if k+'Tab' in cfg[n]:act(z,n,k+'Tab')
    if k=='note' and 'edit' in cfg[n] and (not loc(z,n,k).is_visible() or loc(z,n,k).evaluate('e=>e.readOnly')):act(z,n,'edit')
    t=loc(z,n,k)
    t.click()
    t.press('Control+Home')
    q.keyboard.insert_text('Gem 692')
    q.wait_for_timeout(390)
    assert 'Gem 692' in value(t),(n,k,errors)
   if 'send' in cfg[n]:act(z,n,'send')
   else:q.keyboard.press('Enter')
   q.wait_for_timeout(550)
   assert 'Gem 692' in loc(z,n,'log').inner_text() and not value(loc(z,n,'chat')),(n,errors)
   assert not errors,errors
   q.close()
   print(i,label,'OK',flush=True)
   results.append([i,label])
 Path('tabChecks.json').write_text(json.dumps(results))
 b.close()
