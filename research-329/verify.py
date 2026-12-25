from repair import *
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in [390,1280]:
  p=b.new_page(viewport=dict(width=w,height=860))
  p.set_default_timeout(6100)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:110]))
  if '--prep' in sys.argv:
   p.route('**/*',lambda r:r.fulfill(body=get(lab/'Review.html'),content_type='text/html'))
    # review body served on loopback in memory
   p.goto('http://127.0.0.1/')
  else:assert p.goto('http://127.0.0.1:48731/329/Review').ok
  side=p.evaluate('sides[index]')
  for j,label in enumerate('AB'):
   p.click('#solo'+label)
   f=p.locator('#panels iframe').nth(j).element_handle().content_frame()
   loc(f,name,'home').wait_for()
   act(f,name,'home')
   act(f,name,'toggle')
   write(p,field(f,name,'chat'),draft)
   act(f,name,'send')
   p.wait_for_timeout(470)
   def status():
    log=loc(f,name,'log').inner_text()
    return [value(field(f,name,'chat')),log.count(draft),'Queued' in log,second in log]
   queued=status()
   if j==side:
    assert queued==['',1,True,False],queued
    assert field(f,name,'chat').evaluate('e=>e.ownerDocument.activeElement===e')
    p.keyboard.insert_text(second)
    p.wait_for_timeout(550)
   else:
    assert queued[:2]==[draft,0],queued
    write(p,field(f,name,'chat'),second)
   act(f,name,'other')
   act(f,name,'home')
   act(f,name,'toggle')
   p.wait_for_timeout(900)
   after=status()
   assert after==[second if j==side else second+draft,1,False,False],after
   act(f,name,'toggle')
   act(f,name,'toggle')
   p.wait_for_timeout(750)
   assert status()==after and not errors,errors
   rows.append(dict(width=w,fixed=j==side,queued=queued,after=after))
   print(w,label,'passed',flush=True)
  p.close()
 b.close()
Path('prep.json' if '--prep' in sys.argv else 'live.json').write_text(json.dumps(rows))
