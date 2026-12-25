from probe import *
url='http://127.0.0.1:48731/'+'403'+'/Review'
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport=dict(width=1280,height=860))
 p.set_default_timeout(6500)
 results=[]
 assert p.goto(url).ok
 for i in range(4):
  p.select_option('#trial',str(i))
  p.wait_for_timeout(390)
  for j,label in enumerate('AB'):
   side=p.evaluate('sides[index]')
   n=p.evaluate('records[index].id.slice(8)')+('-nudge' if j==side else '-control')
   p.click('#solo'+label)
   p.wait_for_timeout(450)
   z=p.locator('#panels iframe').nth(j).element_handle().content_frame()
   errors=[]
   t=locate(z,n,'chat')
   t.click();p.keyboard.insert_text('Final test 882')
   p.wait_for_timeout(480)
   assert val(t)=='Final test 882'
   locate(z,n,'send').click()
   p.wait_for_timeout(750)
   assert 'Final test 882' in locate(z,n,'log').inner_text() and not val(locate(z,n,'chat')),(n,val(t))
   results.append([i,label])
   print(i,label,'live pass',flush=True)
 Path('live403.json').write_text(json.dumps(results))
 b.close()
