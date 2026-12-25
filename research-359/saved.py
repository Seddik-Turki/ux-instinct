from workflow import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for n,c in cfg.items():
  if not c.get('save') or (sys.argv[1:] and n not in sys.argv[1:]):continue
  f=out/(n+'.html')
  dest=f.with_suffix('.save')
  if dest.exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(source=matches(f)['output'],errors=errors)
   try:
    p=tab();p.wait_for_timeout(820)
    if 'home' in c:act(p,n,'home')
    t=field(p,n,'note')
    start=value(t)
    write(p,t,'Fig 658 ')
    assert value(t)=='Fig 658 '+start
    act(p,n,'save')
    p.wait_for_timeout(900)
    p.close()
    p=tab();p.wait_for_timeout(870)
    if 'home' in c:act(p,n,'home')
    r['saved']=value(field(p,n,'note'))=='Fig 658 '+start
   except Exception as e:r['issue']=str(e)[:120]
   dest.write_text(json.dumps(r))
   print(n,r.get('saved'),r.get('issue'),errors)
 b.close()
