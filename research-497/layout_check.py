from common import *
from playwright.sync_api import sync_playwright
from pathlib import Path
source=get(root/'visible.js')
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for width in [390,680,1280]:
  p=b.new_page(viewport=dict(width=width,height=860),offline=True)
  p.set_content('<body style="font:16px Arial"><p>Bonjour</p><div style="position:absolute;top:55px">A long example</div><div style="position:absolute;top:56px">Second</div><span style="visibility:hidden">Hidden</span><div style="overflow:hidden;height:0">Clipped</div></body>')
  result=p.evaluate(source)
  assert result['lines']==3 and result['total']==1,result
  p.evaluate("document.querySelectorAll('div')[1].style.top='85px'")
  assert p.evaluate(source)['total']==0
  p.set_content('<details><summary>Heading</summary><p>Invisible</p></details>')
  assert p.evaluate(source)['lines']==1
  p.locator('summary').click()
  assert p.evaluate(source)['lines']==2
  p.close()
 b.close()
for f in sorted((root/'survey').glob('*.json')):
 data=read(f)
 for w,r in data.items():
  assert sha(f.with_suffix('.'+w+'.jpg').read_bytes())==r['image']
  total=sum(v['total'] for v in r['legibility'])
  if total or r['overflow']:print(f.stem,w,total,r['overflow'])
print('layout check complete')
