from overlap import *
destdir=work.parent/'research-104'/'outputs'
def status(p):
 return t.elem(p,'toggle').evaluate("e=>[e.innerText,e.getAttribute('aria-checked'),e.getAttribute('aria-label'),e.checked]")
def online(p):
 label,attr,aria,checked=status(p)
 if checked!=None:return checked
 if attr!=None:return attr=='true'
 assert label.lower().strip() in ['online','offline'],status(p)
 return label.lower().strip()=='online'
def connect(p,want):
 if online(p)!=want:
  switch=t.elem(p,'toggle')
  if switch.evaluate("e=>e.type==='checkbox'"):switch.press('Space')
  else:switch.click()
  t.wait(p,650)
 assert online(p)==want,status(p)
def run(tab,r,mode):
 p=t.start(tab)
 r['start']=status(p)
 connect(p,False)
 r['offline']=status(p)
 t.prepend(p,'msg',a)
 t.wait(p,800)
 assert t.msg(p).input_value()==a
 if mode=='stale':
  q=tab()
  t.go(q,0)
  r['loaded']=snap(q)
  connect(q,False)
  connect(p,False)
  r['before']=[snap(v) for v in [p,q]]
 t.elem(p,'send').click()
 t.wait(p,920)
 r['first']=snap(p)
 r['pending']=t.elem(p,'log').inner_text()[-120:]
 assert r['first'][1]==''
 if mode=='stale':
  r['stale']=snap(q)
  r['retry']=t.msg(q).input_value()==a and t.elem(q,'send').is_enabled()
  if r['retry']:
   t.elem(q,'send').click()
   t.wait(q,760)
  q.close()
 else:
  p.close()
  p=tab()
  t.go(p,0)
  r['restored']=snap(p)
  r['net']=status(p)
  connect(p,False)
  if not t.msg(p).input_value():
   t.prepend(p,'msg',a)
   t.wait(p,600)
   assert t.msg(p).input_value()==a
   t.elem(p,'send').click()
   t.wait(p,760)
 r['queued']=snap(p)
 connect(p,True)
 t.wait(p,950)
 r['live']=snap(p)
 p.close()
 z=tab()
 t.go(z,0)
 connect(z,True)
 t.wait(z,1050)
 r['saved']=t.saved(z)
 r['moon']=snap(z)
 r['delivered']=t.elem(z,'log').inner_text()[-180:]
 t.go(z,1)
 r['glass']=snap(z)
 r['eligible']=mode=='repeat' or r['before'][1][1]==a
 r['pass']=(r['moon'][1:]==['',2 if mode=='repeat' else 1,0] and r['glass'][1:]==['',0,0]) if r['eligible'] else None
with sync_playwright() as pw:
 browser=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if not name.endswith(sys.argv[1]):continue
  t.cfg=cfg[name]
  f=item(name)
  verify(f)
  for mode in ['stale','repeat']:
   dest=destdir/(name+'.'+mode)
   if dest.exists():continue
   with application(browser,f,1280) as (tab,errors):
    r=dict(errors=errors)
    try:run(tab,r,mode)
    except Exception as exc:r['issue']=repr(exc)[:180]
    print(dest.name,r.get('moon'),r.get('pass'),r.get('issue'),flush=True)
    dest.write_text(json.dumps(r))
 browser.close()

