from check import here
from common import *
url='http://127.0.0.1:48731/'+Path.cwd().name.split('-')[-1]+'/Review'
revision='Revision' in sys.argv
if revision:url=url.replace('/Review','/Revision')
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])
 results=[]
 for i in range(4):
  p=b.new_page(viewport={'width':1280,'height':830},screen={'width':1600,'height':960})
  p.set_default_timeout(30000)
  assert p.goto(url).ok
  p.select_option('#trial',str(i))
  p.wait_for_timeout(630)
  p.click('#both')
  for j,side in enumerate('AB'):
   fr=p.locator('#panels iframe').nth(j)
   z=fr.element_handle().content_frame()
   z.evaluate("window.__liveProbe='present'")
   before=z.evaluate('[innerWidth,innerHeight]')
   p.get_by_role('button',name='Full screen '+side,exact=True).click()
   p.wait_for_function("document.fullscreenElement!==null")
   p.wait_for_timeout(620)
   assert fr.evaluate('e=>e===document.fullscreenElement')
   assert z.evaluate('[innerWidth,innerHeight]')==p.evaluate('[innerWidth,innerHeight]')
   assert z.evaluate("window.__liveProbe==='present' && document.body.innerText.trim().length>10")
   p.evaluate('document.exitFullscreen()')
   p.wait_for_timeout(450)
   assert z.evaluate('[innerWidth,innerHeight]')==before
   assert z.evaluate("window.__liveProbe==='present'")
   results.append([i,side,before])
   print(i,side,'OK',flush=True)
  p.close()
 b.close()
 Path(('old-' if revision else '')+'allFull.json').write_text(json.dumps(results))






