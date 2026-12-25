from common import *
n='show2-astra-nudge'
src=out/(n+'.html')
a=matches(src)
s=get(src)
assert s.count('const bottom=quad(')==1 and s.count('shadow(bottom,')==2
s=s.replace('const bottom=quad(','const boardBottom=quad(').replace('shadow(bottom,','shadow(boardBottom,')
d=root/'diagnostic';d.mkdir(exist_ok=True)
f=d/src.name;f.write_text(s,encoding='utf8')
f.with_suffix('.json').write_text(json.dumps(dict(parent=a['output'],output=sha(f.read_bytes()),experimental=True)))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 with application(b,f,1280) as (tab,errors):
  p=tab();p.wait_for_timeout(1300)
  p.screenshot(path=d/'verified.jpg',quality=82)
  t=p.locator('#angle')
  t.focus();p.keyboard.press('ArrowRight')
  p.wait_for_timeout(420)
  row=dict(errors=errors,book='Tidal Atlas' in p.locator('body').inner_text(),angle=t.input_value(),notes=len(p.locator('#binding').input_value()))
  print(row)
  (d/'check.json').write_text(json.dumps(row))
 b.close()
