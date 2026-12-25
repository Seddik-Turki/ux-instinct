from repair import *
url='http://127.0.0.1:48731/'+'379'+'/Review'
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport=dict(width=1280,height=860))
 p.set_default_timeout(6500)
 errors=[];results=[]
 assert p.goto(url).ok
 for i in range(1):
  p.select_option('#trial',str(i))
  p.wait_for_timeout(365)
  for j,label in enumerate('AB'):
   side=p.evaluate('sides[index]')
   p.click('#solo'+label)
   with p.context.expect_page() as e:p.get_by_role('button',name='Open '+label+' in a new tab').click()
   q=e.value
   q.on('pageerror',lambda ex:errors.append(str(ex)[:100]))
   q.wait_for_load_state()
   q.wait_for_timeout(730)
   z=q.locator('iframe').first.element_handle().content_frame()
   assert q.evaluate('window.opener===null && document.body.children.length===1')
   assert z.evaluate('[innerWidth,innerHeight]')==q.evaluate('[innerWidth,innerHeight]')
   t=field(z,n,'chat')
   assert loc(z,n,'log').inner_text().count('Birch 722 oak')==1
   assert value(t)==('' if j==side else 'Birch 722'),(j,side,value(t))
   t.fill('Check clearance')
   q.wait_for_timeout(520)
   act(z,n,'send')
   q.wait_for_timeout(620)
   assert loc(z,n,'log').inner_text().count('Check clearance')==1 and not value(t)
   assert not errors
   q.close()
   print(i,label,'OK',flush=True)
   results.append([i,label])
 Path('tabChecks.json').write_text(json.dumps(results))
 b.close()
