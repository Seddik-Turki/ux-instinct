from workflow import *
n='show2-sol-control'
f=out/(n+'.html')
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 with application(b,f,1280) as (tab,errors):
  p=tab()
  p.wait_for_timeout(790)
  p.locator('#chat-tab').click()
  p.wait_for_timeout(540)
  blocked=not p.locator('#message').is_visible()
  r=dict(source=matches(f)['output'],errors=errors,blocked=blocked)
  print(r)
  assert blocked and errors==['string "#d7d1be" is not a function']
  f.with_suffix('.startup').write_text(json.dumps(r))
 b.close()
