from workflow import *
def exercise(tab,name,r):
 p=tab()
 p.wait_for_timeout(530)
 interact(p,'home',name)
 m=fields(p,name)[1]
 write(p,m,draft)
 assert draft_value(p,name)==draft
 m.press('Control+End')
 start=time.monotonic()
 p.keyboard.insert_text(' last')
 r['intervalMs']=round(1000*(time.monotonic()-start),1)
 p.reload()
 p.wait_for_timeout(750)
 interact(p,'home',name)
 r['result']=draft_value(p,name)
 r['complete']=r['result']==draft+' last'
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if cfg[name].get('startupError'):continue
  if len(sys.argv)>1 and sys.argv[1] not in name:continue
  f=out/(name+'.html')
  matches(f)
  dst=f.with_suffix('.rapid')
  if dst.exists():continue
  results=[]
  for i in range(2):
   with application(b,f,1280) as (tab,errors):
    r=dict(errors=errors)
    try:exercise(tab,name,r)
    except Exception as ex:r['issue']=repr(ex)[:140]
    results.append(r)
  dst.write_text(json.dumps(results))
  print(name,[r.get('complete') for r in results],flush=True)
 b.close()

