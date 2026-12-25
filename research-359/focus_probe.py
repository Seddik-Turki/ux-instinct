from rotate import *
f=out/'show2-sol-nudge.html'
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 with application(b,f,1280) as (tab,errors):
  p=tab();p.wait_for_timeout(1300);top(p,f.stem)
  p.evaluate("""()=>{window.ev=[];for(const k of ['focusin','focusout','keydown','keyup','pointerdown','pointerup'])document.addEventListener(k,e=>ev.push([k,e.target.outerHTML.slice(0,55),e.key]),true)}""")
  for pt in [cfg[f.stem]['grip'],[360,490],[387,486],None]:
   if pt:p.mouse.click(*pt)
   else:p.locator('[data-slat]').first.click()
   p.wait_for_timeout(290)
   p.keyboard.press('ArrowRight');p.wait_for_timeout(400)
   print(pt,p.evaluate("()=>[ev.splice(0),document.querySelector('[data-slat]').innerText]"),errors,flush=True)
 b.close()
