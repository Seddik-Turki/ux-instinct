from exercise import *
exec(get(root/'handoff.py').split('with sync_playwright()')[0])
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if len(sys.argv)>1 and sys.argv[1] not in name:continue
  f=out/(name+'.html')
  for method,delay in [('handoff2',0),('handoff3',0),('handoffWait',150)]:
   dest=f.with_suffix('.'+method)
   if dest.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(source=matches(f)['output'],errors=errors,delay=delay)
    try:run_trial(tab,name,r,delay)
    except Exception as ex:r['issue']=repr(ex)[:180]
    dest.write_text(json.dumps(r))
    print(name,method,r.get('pass'),r.get('issue'),flush=True)
 b.close()
