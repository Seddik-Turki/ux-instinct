from spatial import *
def touch(tab,r,w):
 p=tab()
 button(p,'#full','full').tap()
 p.wait_for_timeout(550)
 r['entered']=p.evaluate('!!document.fullscreenElement')
 if not r['entered']:return
 for x in p.locator('button').all():
  if not x.evaluate("e=>{let b=e.getBoundingClientRect();return document.fullscreenElement.contains(e)&&e.contains(document.elementFromPoint(b.x+b.width/2,b.y+b.height/2))}"):continue
  label=x.inner_text()
  if 'full' in label.lower() or 'exit' in label.lower():
   r['label']=label
   x.tap()
   p.wait_for_timeout(530)
   r['exited']=p.evaluate('!document.fullscreenElement')
   break
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for d in (out,root/'revision'):
  for f in d.glob('orbit-*.html'):
   data=suite(b,f,[touch])
   f.with_suffix('.touch').write_text(json.dumps(data))
   print(d.name,f.name,[v['touch'] for v in data.values()])
 b.close()
