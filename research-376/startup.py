from workflow import *
n='show1-astra-nudge'
src=out/(n+'.html')
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 with application(b,src,1280) as (tab,errors):
  p=tab();p.wait_for_timeout(740)
  p.locator('button#viewPlan').click();p.wait_for_timeout(740)
  blocked=not p.frame_locator('#chatFrame').locator('input,textarea').count()
  assert blocked and errors==["Identifier 'project' has already been declared"]
  src.with_suffix('.startup').write_text(json.dumps(dict(source=matches(src)['output'],errors=errors,blocked=blocked)))
 b.close()
