from common import *
n='show1-sol-control'
src=out/(n+'.html')
a=matches(src)
s=get(src)
assert s.count('vec2 cast =')==1 and s.count('dot(cast, cast)')==1
s=s.replace('vec2 cast =','vec2 shadowRay =').replace('dot(cast, cast)','dot(shadowRay, shadowRay)')
d=root/'diagnostic';d.mkdir(exist_ok=True)
f=d/src.name;f.write_text(s,encoding='utf8')
f.with_suffix('.json').write_text(json.dumps(dict(parent=a['output'],output=sha(f.read_bytes()),experimental=True)))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 with application(b,f,1280) as (tab,errors):
  p=tab();p.wait_for_timeout(1500)
  p.screenshot(path=d/'shader.jpg',quality=82)
  t=p.locator('#angle-slider')
  before=t.input_value();t.focus();p.keyboard.press('ArrowRight');p.wait_for_timeout(460)
  row=dict(errors=errors,book='Tidal Atlas' in p.locator('h1').first.inner_text(),before=before,after=t.input_value(),chat=len(p.locator('#thread').inner_text()))
  print(row)
  (d/'shader.json').write_text(json.dumps(row))
 b.close()
