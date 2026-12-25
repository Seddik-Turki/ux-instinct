from exercise import *
exec(get(root/'layout.py').split('with sync_playwright()')[0])
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name,c in cfg.items():
  f=out/(name+'.html')
  dest=f.with_suffix('.offlineLayout')
  if dest.exists():continue
  matches(f)
  rows={}
  with application(b,f,1280) as (tab,errors):
   p=tab()
   p.wait_for_timeout(600)
   interact(p,'home',name)
   interact(p,'toggle',name)
   write(p,fields(p,name)[1],'Preview draft')
   for w,h in [(1280,640),(620,760),(390,810),(320,640)]:
    p.set_viewport_size(dict(width=w,height=h))
    p.wait_for_timeout(480)
    mobile=p.locator('[data-panel=chat]:visible,#tabChat:visible')
    if mobile.count():
     mobile.first.click()
     p.wait_for_timeout(410)
    for sel in cfg[name].get('drawers',[]):
     if 'chat' in sel and p.locator(sel).get_attribute('aria-expanded')=='false':
      p.locator(sel).click()
      p.wait_for_timeout(400)
    send=getloc(p,'send',name)
    if send.is_visible():send.scroll_into_view_if_needed(timeout=2400)
    p.wait_for_timeout(400)
    row=rows[w]=p.evaluate(check)
    row['hit']=send.evaluate("e=>{let r=e.getBoundingClientRect();return e.contains(document.elementFromPoint(r.x+r.width/2,r.y+r.height/2))}") if send.is_visible() else None
    if row['hits'] or row['overflow'] or row['hit']!=True:
     print(name,w,row,flush=True)
     p.screenshot(path=f.with_suffix('.offline'+str(w)+'.jpg'))
   dest.write_text(json.dumps(dict(rows=rows,errors=errors)))
 b.close()
