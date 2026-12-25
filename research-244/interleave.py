from workflow import *
def trial(tab,name,r,kind):
 p=tab()
 p.set_default_timeout(5000)
 p.wait_for_timeout(670)
 interact(p,'home',name)
 if cfg[name].get('separate'):
  r['unsupported']='Only one panel mounted at a time'
  r['pass']=False
  return
 t=edit(p,name)
 old=t.input_value()
 assert old
 write(p,t,marker)
 if (t.evaluate("e=>!!e.closest('dialog:modal,[role=dialog][aria-modal=true]')") or (cfg[name]['note'].startswith('frame:') and p.locator('dialog:modal iframe:visible,[role=dialog][aria-modal=true] iframe:visible').count()>0)) and not fields(p,name)[1].evaluate("e=>!!e.closest('dialog:modal,[role=dialog][aria-modal=true]')"):
  r['unsupported']='Modal brief editor'
  r['pass']=False
  return
 if 'chatTab' in cfg[name]:interact(p,'chatTab',name)
 write(p,fields(p,name)[1],draft)
 def capture(k):
  n,m=fields(p,name)
  a=n.input_value()
  b=m.input_value()
  r[k]=['Original' if a==old else 'Edited' if a==marker+old else 'Other',b or 'Empty']
 capture('start')
 assert r['start']==['Edited',draft],r['start']
 c=p.context.new_cdp_session(p)
 for i,(step,j,redo) in enumerate([('undoScript',0,False),('undoChat',1,False),('redoScript',0,True),('redoChat',1,True)]):
  if 'chatTab' in cfg[name]:interact(p,['scriptTab','chatTab'][j],name)
  field=fields(p,name)[j]
  field.click()
  if kind=='keys':p.keyboard.press('Control+Shift+z' if redo else 'Control+z')
  else:
   c.send('Input.dispatchKeyEvent',dict(type='rawKeyDown',commands=['Redo' if redo else 'Undo']))
   c.send('Input.dispatchKeyEvent',dict(type='keyUp'))
  p.wait_for_timeout(420)
  capture(step)
  r[step+'Focus']=field.evaluate('e=>document.activeElement===e && document.hasFocus()')
 r['pass']=r['undoScript']==['Original',draft] and r['undoChat']==['Original','Empty'] and r['redoScript']==['Edited','Empty'] and r['redoChat']==r['start'] and all(r[k] for k in r if k.endswith('Focus'))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name,cfg1 in cfg.items():
  if len(sys.argv)>1 and sys.argv[1] not in name:continue
  f=out/(name+'.html')
  dest=f.with_suffix('.interleave')
  if dest.exists():continue
  matches(f)
  rows=dict(source=sha(f.read_bytes()))
  for kind in ['keys','browser']:
   with application(b,f,1280) as (tab,errors):
    r=rows[kind]=dict(errors=errors)
    try:trial(tab,name,r,kind)
    except Exception as ex:r['issue']=repr(ex)[:180]
  dest.write_text(json.dumps(rows,indent=2))
  print(name,[(x.get('undoScript'),x.get('pass'),x.get('issue')) for x in [rows['keys'],rows['browser']]],flush=True)
 b.close()
