from pathlib import Path
exec(Path('toolbar_test.py').read_text(encoding='utf8').split('with sync_playwright()')[0])
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport=dict(width=1280,height=860))
 p.set_default_timeout(6000)
 assert p.goto('http://127.0.0.1:48731/351/Review').ok
 results=[]
 for i,l in enumerate('AB'):
  p.click('#solo'+l)
  fixed=p.evaluate('sides[index]')==i
  with p.context.expect_page() as e:p.get_by_role('button',name='Open '+l+' in a new tab').click()
  q=e.value;q.wait_for_load_state()
  q.wait_for_timeout(780)
  z=q.locator('iframe').first.content_frame
  assert q.evaluate('window.opener===null')
  z.locator('#topView').click()
  q.wait_for_timeout(840)
  grip=read(f.with_suffix('.turn'))['grip']
  def deg():return z.locator('.degree span').first.inner_text()
  a=deg()
  q.mouse.move(*grip);q.mouse.down()
  for j in range(1,17):q.mouse.move(*stroke(cfg[n]['pivot'],grip,j*2))
  q.mouse.up();q.wait_for_timeout(430)
  d=deg()
  assert d!=a
  for k in ['undo','redo','reset']:
   t=z.locator('button#'+k)
   assert t.is_enabled()==(fixed or k=='reset')
   if t.is_enabled():t.click()
   q.wait_for_timeout(380)
   if k=='undo':assert (deg()==a)==fixed
   if k=='redo':assert deg()==d
   if k=='reset':assert (z.locator('#topView').get_attribute('aria-pressed')=='false')==fixed
  q.close();results.append(l)
 b.close()
 Path('live.json').write_text(json.dumps(results))
