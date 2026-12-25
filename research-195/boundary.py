from transfer import *
def trial(tab,name,r):
 p=tab()
 p.set_default_timeout(4900)
 p.wait_for_timeout(630)
 interact(p,'home',name)
 def readback():return draft_value(p,name)
 def typeit(token):
  t=fields(p,name)[1]
  t.click()
  assert readback()==''
  p.keyboard.type(token,delay=52)
 def step(k):
  p.keyboard.press(k)
  p.wait_for_timeout(180)
  return readback()
 typeit(first)
 getloc(p,'other',name).click()
 p.wait_for_timeout(530)
 for sel in cfg[name].get('drawers',[]):
  if p.locator(sel).get_attribute('aria-expanded')=='false':p.locator(sel).click()
 typeit(second)
 p.wait_for_timeout(340)
 assert readback()==second
 undo=r['undo']=[]
 for _ in range(len(second)+2):
  undo.append(step('Control+z'))
  if not undo[-1]:break
 r['empty']=not undo[-1]
 r['extra']=step('Control+z')
 redo=r['redo']=[step('Control+Shift+z') for _ in range(len(undo)+1)]
 r['wrong']=any(first in v for v in undo+[r['extra']]+redo)
 r['focus']=fields(p,name)[1].evaluate('e=>document.activeElement===e && document.hasFocus()')
 r['valid']=all(second.startswith(v) for v in undo+redo)
 interact(p,'home',name)
 r['home']=readback()
 p.close()
 p=tab()
 p.wait_for_timeout(660)
 interact(p,'home',name)
 r['first']=readback()
 interact(p,'other',name)
 r['second']=readback()
 r['pass']=r['empty'] and not r['extra'] and not r['wrong'] and r['valid'] and r['focus'] and redo[-1]==second==r['second'] and r['first']==first==r['home']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in sorted(cfg):
  if sys.argv[1] not in name:continue
  f=out/(name+'.html')
  path=here/(name+'.boundary')
  if path.exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(source=matches(f)['output'],errors=errors)
   try:trial(tab,name,r)
   except Exception as e:r['issue']=repr(e)[:140]
   path.write_text(json.dumps(r))
   print(name,r.get('pass'),r.get('wrong'),r.get('issue'),flush=True)
 b.close()
