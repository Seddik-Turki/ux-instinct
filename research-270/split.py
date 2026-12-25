from common import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('*.html')):
  dest=f.with_suffix('.600initial.jpg')
  if dest.exists() or not f.with_suffix('.1280').exists():continue
  matches(f)
  with application(b,f,600) as (tab,errors):
   p=tab()
   p.wait_for_timeout(1050)
   assert p.evaluate("innerWidth===600")
   p.screenshot(path=dest,quality=88)
   assert not errors
 b.close()
