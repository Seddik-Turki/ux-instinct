from build import *
class Preview:
 def __init__(self,page):
  self.page=page
  self.frame=page.locator('iframe').first.element_handle().content_frame()
 def locator(self,*a):return self.frame.locator(*a)
 def __getattr__(self,key):return getattr(self.page,key)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport=dict(width=1280,height=860))
 p.set_default_timeout(6500)
 assert p.goto('http://127.0.0.1:48731/363/Review').ok
 evidence=[]
 for i,(model,point) in enumerate([('astra',522),('sol',1120)]):
  p.select_option('#trial',str(i));p.wait_for_timeout(390)
  for j,side in enumerate('AB'):
   p.click('#solo'+side)
   variant='fix' if p.evaluate('sides[index]')==j else 'raw'
   stem=('fresh-' if model=='sol' else '')+model+'-'+variant
   p.click('#compareSize')
   p.click('#look'+side)
   for k in steps:
    p.select_option('#lookWidth',k)
    p.evaluate("document.getElementById('photo').decode()")
    assert base64.b64decode(p.locator('#photo').get_attribute('src').split(',')[1])==Path(stem+'.'+k+'.jpg').read_bytes()
   p.keyboard.press('Escape')
   with p.context.expect_page() as e:p.get_by_role('button',name='Open '+side+' in a new tab').click()
   q=e.value
   q.wait_for_load_state()
   q.wait_for_timeout(700)
   assert q.evaluate('window.opener===null && document.body.children.length===1')
   q.set_viewport_size(dict(width=1280,height=860))
   tr=gesture(lambda:Preview(q),'show1-'+model+'-nudge',model,point)
   expected=read(Path(stem+'.json'))[str(point)]
   print(stem,tr==expected,tr,flush=True)
   assert tr==expected
   evidence.append([model,side,tr])
 Path('live.json').write_text(json.dumps(evidence))
 b.close()
