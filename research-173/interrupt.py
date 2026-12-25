from exercise import *
repeat='Ready 846'
separate='Again 325'
unsent='Pending 702'
def trial(tab,name,r):
 p=tab()
 def click(key):
  interact(p,key,name)
 def m():return fields(p,name)[1]
 def draft(text):
  t=m()
  t.click()
  t.press('Control+a')
  p.keyboard.insert_text(text)
  p.wait_for_timeout(450)
  assert m().input_value()==text
 def send(text):
  draft(text)
  click('send')
  p.wait_for_timeout(540)
 def network():
  el=getloc(p,'toggle',name)
  return el.evaluate("e=>[e.innerText,e.title,e.getAttribute('aria-label'),e.getAttribute('aria-checked'),e.getAttribute('aria-pressed'),e.matches('input')?e.checked:e.querySelector('input')?.checked]")
 def capture():
  log=getloc(p,'log',name).inner_text()
  return dict(first=log.count(repeat),second=log.count(separate),leak=unsent in log,draft=m().input_value())
 def reopen():
  p.close()
  u=tab()
  u.wait_for_timeout(950)
  return u
 p.wait_for_timeout(620)
 click('home')
 r['on']=network()
 click('toggle')
 r['off']=network()
 send(repeat)
 r['once']=capture()
 send(repeat)
 r['twice']=capture()
 click('other')
 send(separate)
 draft(unsent)
 p.wait_for_timeout(1050)
 r['other']=capture()
 p=reopen()
 click('other')
 r['restart']=capture()
 r['mode']=network()
 if r['mode']==r['off']:
  click('toggle')
  p.wait_for_timeout(1300)
 elif r['mode']!=r['on']:raise ValueError('ambiguous toggle')
 for _ in range(2):
  click('toggle')
  p.wait_for_timeout(930)
 r['reconnected']=network()
 assert r['on']==r['reconnected'] and r['on']!=r['off']
 r['second']=capture()
 click('home')
 r['first']=capture()
 p=reopen()
 click('home')
 r['final1']=capture()
 click('other')
 r['final2']=capture()
 r['repeat']=all(r[k]['first']==2 for k in ['first','final1'])
 r['onceOnly']=all(r[k]['second']==1 for k in ['second','final2'])
 r['private']=not any(r[k]['leak'] for k in ['first','second','final1','final2'])
 r['separate']=all(r[k]['second']==0 and not r[k]['draft'] for k in ['first','final1']) and all(r[k]['first']==0 for k in ['second','final2'])
 r['recovery']=all(r[k]['draft']==unsent for k in ['other','restart','second','final2'])
 r['pass']=all(r[k] for k in ['repeat','onceOnly','private','separate','recovery'])
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if cfg[name].get("startupError") or len(sys.argv)>1 and sys.argv[1] not in name:continue
  f=out/(name+'.html')
  matches(f)
  dest=out/(name+'.interruption')
  if dest.exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(errors=errors,sha=sha(f.read_bytes()))
   try:trial(tab,name,r)
   except Exception as e:r['issue']=repr(e)[:165]
   dest.write_text(json.dumps(r))
   print(name,r.get('pass'),r.get('issue'),flush=True)
 b.close()
