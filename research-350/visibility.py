from rotate import *
from check import delta
from compare import app
n='show1-sol-nudge'
f=out/(n+'.html')
def probe(q,z,errors):
 q.wait_for_timeout(840)
 top(z,n)
 def reading():
  return int(z.locator('.angle-value').first.inner_text().replace('°',''))
 a=reading()
 g=read(f.with_suffix('.turn'))['grip']
 q.mouse.move(*g);q.mouse.down()
 for i in range(1,17):q.mouse.move(*stroke(cfg[n]['pivot'],g,i*2))
 q.mouse.up()
 q.wait_for_timeout(520)
 d=reading()
 print(errors,a,d,flush=True)
 return dict(errors=errors,start=a,end=d,drag=abs(delta(a,d)-32)<4)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport=dict(width=1280,height=860))
 p.set_default_timeout(5800)
 assert p.goto('http://127.0.0.1:48731/350/Review').ok
 p.select_option('#trial','1')
 l='AB'[p.evaluate('sides[index]')]
 p.click('#solo'+l)
 rows=[]
 for i in range(3):
  with p.context.expect_page() as e:p.get_by_role('button',name='Open '+l+' in a new tab').click()
  q=e.value
  errors=[]
  q.on('pageerror',lambda e:errors.append(str(e)[:110]))
  q.wait_for_load_state()
  z=q.locator('iframe').first.element_handle().content_frame()
  rows.append(probe(q,z,errors))
  q.close()
 Path('opened.json').write_text(json.dumps(rows,indent=2))
 for guarded in [False,True]:
  q=b.new_page(viewport=dict(width=1280,height=860))
  errors=[]
  q.on('pageerror',lambda e:errors.append(str(e)[:110]))
  q.route('**/*',lambda r:r.fulfill(body='<main></main>',content_type='text/html') if r.request.url=='http://127.0.0.1/' else r.abort())
  q.goto('http://127.0.0.1/')
  q.set_content('<iframe sandbox="allow-scripts allow-forms" style="position:fixed;inset:0;width:0;height:100%;border:0"></iframe>')
  src=app(f).replace('__SAVED__','[]')
  if guarded:
   assert src.count('      renderModel();')==1
   src=src.replace('      renderModel();','      if(camera)renderModel();')
  q.evaluate('s=>document.querySelector("iframe").srcdoc=s',src)
  q.wait_for_timeout(880)
  q.locator('iframe').evaluate('e=>e.style.width="100%"')
  z=q.locator('iframe').first.element_handle().content_frame()
  rows.append(probe(q,z,errors))
  q.close()
 Path('visibility.json').write_text(json.dumps(rows,indent=2))
 b.close()
