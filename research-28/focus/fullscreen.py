from gallery import *
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 results=[]
 for width in (1280,390):
  p=b.new_page(offline=True,viewport=dict(width=width,height=860))
  p.set_default_timeout(2800)
  p.goto((root.parent/'Review.html').as_uri())
  keys=p.locator('option').all_inner_texts()
  for i,label in enumerate(keys):
   if 'Alloy' not in label:continue
   p.select_option('#trial',str(i))
   p.click('#show')
   skill=p.locator('#result').inner_text().split()[2]
   for idx,side in enumerate(['A','B']):
    p.click('#solo'+side)
    p.wait_for_timeout(280)
    f=p.locator('iframe').nth(idx).content_frame
    canvas=f.locator('canvas')
    canvas.scroll_into_view_if_needed()
    canvas.focus()
    enabled=canvas.evaluate('e=>e.ownerDocument.fullscreenEnabled')
    buttons=f.locator('#full:visible').count()
    canvas.press('f')
    p.wait_for_timeout(360)
    active=canvas.evaluate('e=>!!e.ownerDocument.fullscreenElement')
    wrapped=canvas.evaluate('e=>e.ownerDocument.fullscreenElement?.contains(e.ownerDocument.querySelector("#overview"))??false')
    if active:
     canvas.press('f')
     p.wait_for_timeout(280)
    off=canvas.evaluate('e=>!e.ownerDocument.fullscreenElement')
    if not off:p.keyboard.press('Escape')
    results.append(dict(pair=label,width=width,skill=skill==side,enabled=enabled,button=buttons,entered=active,controls_inside=wrapped,second_f_exited=active and off))
    if active or buttons:print(results[-1])
  p.close()
 b.close()
 (root/'fullscreen.json').write_text(json.dumps(results,indent=2))
