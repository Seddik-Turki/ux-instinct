from gallery import *
from playwright.sync_api import sync_playwright
results={}
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for ver,f in [('draft',out/'escapement-astra-draft.html'),('2.12.1',root.parent/'research-36/pilot/escapement-sol-skill.html'),('2.12.2',out/'escapement-sol-skill.html')]:
  assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_text())['output']
  p=b.new_page(viewport=dict(width=390,height=860),device_scale_factor=2,has_touch=True,offline=True)
  p.goto((root/'harness.html').as_uri())
  p.set_content('<iframe sandbox="allow-scripts allow-forms" style="position:fixed;inset:0;border:0;width:100%;height:100%"></iframe>')
  p.locator('iframe').evaluate('(e,s)=>e.srcdoc=s',wrap(f.read_text(encoding='utf8')))
  c=p.frame_locator('iframe').locator('canvas').first
  c.wait_for(timeout=3500)
  p.wait_for_timeout(420)
  results[ver]=c.evaluate('e=>({dpr:devicePixelRatio,css:e.clientWidth,backing:e.width,ratio:e.width/e.clientWidth})')
  print(ver,results[ver])
  p.close()
 b.close()
(root/'density.json').write_text(json.dumps(results,indent=2))
