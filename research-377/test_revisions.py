from revision import *
url='http://127.0.0.1:48731/377/Review'
results=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for width in [390,1280]:
  p=b.new_page(viewport={'width':width,'height':860})
  p.set_default_timeout(7000)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:130]))
  assert p.goto(url).ok
  for i in range(4):
   p.select_option('#trial',str(i));p.wait_for_timeout(380)
   name=p.evaluate('records[index].id.slice(8)')
   side=p.evaluate('sides[index]')
   for j,label in enumerate('AB'):
    idx=int(j==side)
    f=source(name,idx)
    p.click('#solo'+label)
    p.click('#compareSize')
    p.click('#look'+label)
    for k,(img,reading) in pair(f).items():
     p.select_option('#lookWidth',k)
     p.evaluate("document.getElementById('photo').decode()")
     assert base64.b64decode(p.locator('#photo').get_attribute('src').split(',')[1])==img.read_bytes()
     assert p.locator('#reading').inner_text()==reading
     assert p.locator('#look').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
    p.keyboard.press('Escape')
    if width==1280:
     with p.context.expect_page() as e:p.get_by_role('button',name='Open '+label+' in a new tab').click()
     q=e.value;q.wait_for_load_state();q.wait_for_timeout(700)
     z=q.locator('iframe').first.element_handle().content_frame()
     assert q.evaluate('window.opener===null && document.body.children.length===1')
     assert z.evaluate('[innerWidth,innerHeight]')==q.evaluate('[innerWidth,innerHeight]')
     cfg[f.stem]=read(f.parent.parent/'selectors.json')[f.stem]
     if cfg[f.stem].get('fatal'):
      z.locator('button#viewPlan').click()
      assert not z.frame_locator('#chatFrame').locator('input,textarea').count()
     else:
      t=field(z,f.stem,'chat')
      assert (value(t)==message)==trace(f,'button').get('restored',False),(name,j,value(t))
      if value(t)==message:
       act(z,f.stem,'send')
       q.wait_for_timeout(720)
       sent=not value(t) and loc(z,f.stem,'log').inner_text().count(message)==1
       assert sent==(trace(f,'button')['count']==1 and trace(f,'button')['cleared']),(name,j,sent)
      t=field(z,f.stem,'chat')
      t.fill('Maple 912')
      q.wait_for_timeout(460)
      assert value(t)=='Maple 912'
     q.close()
    assert not p.locator('#result').inner_text().strip()
    results.append([width,i,label])
   assert all("Identifier 'project' has already been declared" in x and name in ['show1-astra','show2-astra'] for x in errors),errors
   errors.clear()
   print(width,i,flush=True)
  p.close()
 b.close()
Path('revision-checks.json').write_text(json.dumps(results))
