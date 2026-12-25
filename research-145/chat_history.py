from exercise import *
def check(tab,name,kind,r):
 p=tab()
 p.set_default_timeout(5500)
 p.wait_for_timeout(630)
 interact(p,'home',name)
 def m():return fields(p,name)[1]
 def log():return getloc(p,'log',name).inner_text()
 write(p,m(),draft)
 interact(p,'send',name)
 p.wait_for_timeout(1200)
 r['sent']=m().input_value()
 r['first']=log().count(draft)
 value='Iris 174'
 write(p,m(),value)
 r['new']=m().input_value()
 c=p.context.new_cdp_session(p)
 for action,redo in [('undo',False),('again',False),('redo',True)]:
  m().click()
  if kind=='keys':p.keyboard.press('Control+Shift+z' if redo else 'Control+z')
  else:
   c.send('Input.dispatchKeyEvent',dict(type='rawKeyDown',commands=['Redo' if redo else 'Undo']))
   c.send('Input.dispatchKeyEvent',dict(type='keyUp'))
  p.wait_for_timeout(350)
  r[action]=m().input_value()
 r['end']=log().count(draft)
 r['pass']=r['first']==r['end']==1 and r['sent']==r['undo']==r['again']=='' and r['new']==r['redo']==value and value not in log()
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if cfg[name].get('startupError') or (len(sys.argv)>1 and sys.argv[1] not in name):continue
  f=out/(name+'.html')
  matches(f)
  dest=f.with_suffix('.chatundo')
  if dest.exists():continue
  rows={}
  for kind in ['keys','browser']:
   with application(b,f,1280) as (tab,errors):
    r=rows[kind]=dict(errors=errors)
    try:check(tab,name,kind,r)
    except Exception as e:r['issue']=repr(e)[:140]
  rows['both']=all(rows[k].get('pass') for k in ['keys','browser'])
  dest.write_text(json.dumps(rows))
  print(name,rows['both'],[rows[k].get('issue') for k in ['keys','browser']],flush=True)
 b.close()
