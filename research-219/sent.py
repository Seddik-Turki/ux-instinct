from transfer import *
def check(tab,name,r,kind):
 p=tab()
 p.set_default_timeout(6000)
 p.wait_for_timeout(740)
 interact(p,'home',name)
 def capture():
  t=fields(p,name)[1]
  v=t.input_value()
  l=getloc(p,'log',name).inner_text()
  r['steps'].append([v or 'Empty',str(l.count(draft)),'Yes' if t.evaluate('e=>e.ownerDocument.activeElement===e && e.ownerDocument.hasFocus()') else 'No'])
  if draft in v:r['revived']=True
  if first in l:r['leaked']=True
 write(p,fields(p,name)[1],draft)
 getloc(p,'send',name).click()
 p.wait_for_timeout(680)
 r.update(steps=[],revived=False,leaked=False)
 capture()
 write(p,fields(p,name)[1],first)
 capture()
 c=p.context.new_cdp_session(p)
 for redo in [False,False,True,True]:
  if kind=='keys':p.keyboard.press('Control+Shift+z' if redo else 'Control+z')
  else:
   c.send('Input.dispatchKeyEvent',dict(type='rawKeyDown',commands=['Redo' if redo else 'Undo']))
   c.send('Input.dispatchKeyEvent',dict(type='keyUp'))
  p.wait_for_timeout(400)
  capture()
 r['focus']=all(x[2]=='Yes' for x in r['steps'][1:])
 r['once']=all(x[1]=='1' for x in r['steps'])
 r['history']=[x[0] for x in r['steps']]==['Empty',first,'Empty','Empty',first,first]
 r['pass']=r['history'] and r['once'] and r['focus'] and not r['leaked']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if len(sys.argv)>1 and sys.argv[1] not in name:continue
  f=out/(name+'.html')
  for kind in ['keys','browser']:
   dst=f.with_suffix('.sent'+kind)
   if dst.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(source=matches(f)['output'],errors=errors)
    try:check(tab,name,r,kind)
    except Exception as exc:r['issue']=repr(exc)[:165]
    dst.write_text(json.dumps(r))
    print(name,kind,r.get('pass'),r.get('revived'),r.get('issue'),flush=True)
 b.close()
