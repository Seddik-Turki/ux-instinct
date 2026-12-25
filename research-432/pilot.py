from review432 import *
import tempfile,shutil
with tempfile.TemporaryDirectory(dir=root) as tmp:
 folder=Path(tmp)
 render432.lab=folder
 shutil.copy('visual.js',folder/'visual.js')
 import review432
 # Keep study files at root. Use a disposable render folder and copy the generated controls there.
 original=render432.build
 def emit(rows,page):
  shutil.copy('visual.html',folder/'visual.html')
  original(rows,page)
 render432.build=emit
 build('Review',True)
 sys.path.insert(0,str(root.parent/'review-hub'))
 import server
 f=folder/'Review.html'
 body=server.review((f,[],sha(get(f).encode())))
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  p=b.new_page(viewport=dict(width=1280,height=860))
  p.set_default_timeout(15000)
  p.route('**/*',lambda r:r.fulfill(body=body,content_type='text/html') if r.request.url=='http://127.0.0.1:48731/test' else r.abort())
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:100]))
  p.goto('http://127.0.0.1:48731/test')
  for j,c in enumerate('AB'):
   p.click('#solo'+c);p.wait_for_timeout(800)
   z=p.locator('#panels iframe').nth(j).element_handle().content_frame()
   n='show2-sol-'+('control' if z.locator('#draft[aria-label="Catalogue description"]').count() else 'nudge')
   t=show(z,n,'label')
   t.click();t.press('Control+Home');p.keyboard.insert_text('Keep 85. ');p.wait_for_timeout(700)
   p.get_by_role('button',name='Full screen '+c,exact=True).click()
   p.wait_for_function('!!document.fullscreenElement')
   assert 'Keep 85.' in val(t)
   p.evaluate('document.exitFullscreen()');p.wait_for_timeout(400)
   with p.context.expect_page() as event:p.get_by_role('button',name='Link tab '+c).click()
   q=event.value;q.wait_for_timeout(970)
   w=q.locator('iframe').element_handle().content_frame()
   assert 'Keep 85.' in val(show(w,n,'label'))
   q.close()
   p.click('#compareSize');p.click('#look'+c)
   for k in ['arrows.tap','vertical.hold','mixed.reopen','fold.undo','draft.redo']:
    p.select_option('#lookWidth',k)
    p.evaluate("document.getElementById('photo').decode()")
   p.keyboard.press('Escape')
   print(n,'passed',flush=True)
  assert not errors,errors
  b.close()

