from compare import *
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for width in ([int(sys.argv[-1])] if sys.argv[-1].isdigit() else [1280,390]):
  p=b.new_page(viewport=dict(width=width,height=860))
  p.set_default_timeout(6400)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:110]))
  if '--prep' in sys.argv:
   p.route('**/*',lambda r:r.fulfill(body=get(lab/'Review.html'),content_type='text/html'))
   p.goto('http://127.0.0.1/')
  else:assert p.goto('http://127.0.0.1:48731/325/Review').ok
  for i in range(4):
   p.select_option('#trial',str(i))
   key=p.evaluate("records[index].id.split('-').slice(-2).join('-')")
   side=p.evaluate('sides[index]')
   for j in [0,1]:
    n=key+('-nudge' if j==side else '-control')
    label='AB'[j]
    p.click('#solo'+label)
    p.wait_for_timeout(650)
    a=p.locator('#panels iframe').nth(j).element_handle().content_frame()
    act(a,n,'home')
    t=field(a,n,'chat')
    t.click()
    p.keyboard.insert_text('Lime 618 ')
    p.wait_for_timeout(950)
    with p.context.expect_page() as e:p.get_by_role('button',name='Link tab '+label).click()
    peer=e.value
    peer.set_default_timeout(5800)
    peer.on('pageerror',lambda e:errors.append(str(e)[:110]))
    peer.locator('iframe').wait_for()
    peer.wait_for_timeout(830)
    assert peer.evaluate('opener===null')
    z=peer.locator('iframe').element_handle().content_frame()
    act(z,n,'home')
    u=field(z,n,'chat')
    native=read(lab/(n+'.chat.json'))
    r=dict(name=n,width=width,shared=value(u)==native['first'])
    assert r['shared']==native['shared'],(n,r,errors,value(u)[:32],len(value(u)),len(native["first"]))
    if r['shared']:
     act(z,n,'send')
     p.wait_for_timeout(1070)
     p.bring_to_front()
     p.wait_for_timeout(460)
     for k,cmd in [('return',''),('undo','Control+z'),('redo','Control+Shift+z')]:
      if cmd:
       p.keyboard.press(cmd)
       p.wait_for_timeout(480)
      r[k]=value(field(a,n,'chat'))
      if k=='return':field(a,n,'chat').click()
      assert r[k]==native[k],(n,k,r[k][:35],len(r[k]),native[k][:35],len(native[k]),errors)
      assert loc(a,n,'log').inner_text().count('Lime 618')==native['copies'][k],(n,k,'copies')
    assert not errors,errors
    if j==0:peer.close()
    else:
     p.click('#reset')
     p.wait_for_timeout(580)
     assert peer.is_closed()
    print(n,width,r['shared'],flush=True)
    rows.append(r)
    Path(('prep' if '--prep' in sys.argv else 'live')+str(width)+'.json').write_text(json.dumps(rows))
  p.close()
 b.close()
