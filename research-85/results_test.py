from common import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in (390,1280):
  p=b.new_page(offline=True,viewport=dict(width=w,height=880))
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto((root/'Results.html').as_uri())
  for m in models:
   p.select_option('#model',m)
   for mode in ['escape','blur','cancel','loss']:
    p.select_option('#event',mode)
    p.wait_for_function("Array.from(document.querySelectorAll('img')).every(i=>i.complete&&i.naturalWidth>0)")
    assert p.locator('article').count()==2 and p.evaluate('document.documentElement.scrollWidth<=innerWidth')
    for i,a in enumerate(['control','inline']):
     f=out/f"stall-{m.split('-')[-1]}-{a}.motion"
     d=read(f)[mode]
     item=p.locator('article').nth(i)
     if 'restored' in d:
      assert item.locator('small').inner_text()==('Restored' if d['restored'] else 'Did not restore')
      assert item.locator('svg text').count()==8
     else:assert item.locator('small').inner_text()=='Unscored'
  assert not errors
  p.close()
  print(w,'passed',flush=True)
 b.close()
