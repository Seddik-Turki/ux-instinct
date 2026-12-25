from transfer import *
def departure(tab,name,r):
 p=tab()
 p.set_default_timeout(4700)
 p.wait_for_timeout(690)
 interact(p,'home',name)
 def network():return getloc(p,'toggle',name).evaluate("e=>[e.innerText,e.title,e.getAttribute('aria-label'),e.getAttribute('aria-checked'),e.getAttribute('aria-pressed'),e.matches('input')?e.checked:e.querySelector('input')?.checked]")
 def capture(show):
  log=getloc(p,'log',name).inner_text()
  t=getloc(p,'display',name).inner_text() if 'display' in cfg[name] else fields(p,name)[0].input_value()
  v=draft_value(p,name)
  r['steps'].append([show,v or 'Empty',str(log.count(draft)), 'Yes' if t==marker+base else 'Changed' if marker in t else 'No'])
  return dict(count=log.count(draft),draft=v,clean=first not in log and second not in log,own=t==marker+base,other=marker not in t)
 on=network()
 interact(p,'toggle',name)
 off=network()
 assert on!=off
 t=edit(p,name)
 base=t.input_value()
 t.click()
 t.press('Control+Home')
 p.keyboard.insert_text(marker)
 if 'save' in cfg[name]:interact(p,'save',name)
 write(p,fields(p,name)[1],draft)
 getloc(p,'send',name).click()
 p.keyboard.insert_text(first)
 interact(p,'other',name)
 r['steps']=[]
 r['arrive']=capture('Glasshouse')
 t=fields(p,name)[1]
 t.click()
 p.keyboard.insert_text(second)
 p.close()
 p=tab()
 p.set_default_timeout(4700)
 p.wait_for_timeout(720)
 interact(p,'other',name)
 r['restart']=capture('Glasshouse')
 if network()==off:interact(p,'toggle',name)
 p.wait_for_timeout(1450)
 assert network()==on
 r['online']=capture('Glasshouse')
 interact(p,'home',name)
 r['back']=capture('Tidelands')
 p.close()
 p=tab()
 p.wait_for_timeout(690)
 interact(p,'home',name)
 r['final']=capture('Tidelands')
 interact(p,'other',name)
 r['again']=capture('Glasshouse')
 r['separate']=all(r[k]['other'] and not r[k]['count'] and r[k]['draft']==('' if k=='arrive' else second) for k in ['arrive','restart','online','again'])
 r['restored']=all(r[k]['own'] and r[k]['draft']==first and r[k]['count']==1 for k in ['back','final'])
 r['private']=all(r[k]['clean'] for k in ['arrive','restart','online','back','final','again'])
 r['pass']=r['separate'] and r['restored'] and r['private']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in sorted(cfg):
  if len(sys.argv)>1 and sys.argv[1] not in name:continue
  f=out/(name+'.html')
  path=here/(name+'.departure')
  if path.exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(source=matches(f)['output'],errors=errors)
   try:departure(tab,name,r)
   except Exception as e:r['issue']=repr(e)[:190]
   path.write_text(json.dumps(r))
   print(name,r.get('pass'),r.get('issue'),flush=True)
 b.close()
