from workflow import *
msg='Retake at 174'
def attempt(tab,name,r,delay):
 p=tab()
 p.set_default_timeout(6000)
 p.wait_for_timeout(670)
 interact(p,'home',name)
 interact(p,'toggle',name)
 t=fields(p,name)[1]
 t.click()
 p.keyboard.type(msg[:-1],delay=42)
 p.keyboard.press(msg[-1])
 if delay:p.wait_for_timeout(delay)
 p.close()
 q=tab()
 q.set_default_timeout(6000)
 q.wait_for_timeout(770)
 interact(q,'home',name)
 r['restored']=draft_value(q,name)
 r['leaked']=msg in getloc(q,'log',name).inner_text()
 interact(q,'other',name)
 r['elsewhere']=draft_value(q,name)
 r['pass']=r['restored']==msg and not r['leaked'] and r['elsewhere']==''
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if len(sys.argv)>1 and sys.argv[1] not in name:continue
  f=out/(name+'.html')
  matches(f)
  dest=f.with_suffix('.fastclose')
  if dest.exists():continue
  rows=dict(source=sha(f.read_bytes()))
  for delay in [0,1000]:
   with application(b,f,1280) as (tab,errors):
    r=rows[str(delay)]=dict(errors=errors)
    try:attempt(tab,name,r,delay)
    except Exception as ex:r['issue']=repr(ex)[:180]
  dest.write_text(json.dumps(rows))
  print(name,[(t,rows[t].get('pass'),rows[t].get('issue')) for t in ['0','1000']],flush=True)
 b.close()
