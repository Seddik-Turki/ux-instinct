from measure import *
from extra66 import collision, duplicate as twice
from interleave import duplicate as mixed
from offline import queue as qtest
rev=root/'revision'
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for model in ['astra','sol']:
   f=rev/f'relay-{model}-guided.html'
   deadline=time.monotonic()+420
   while not f.with_suffix('.json').exists():
    if time.monotonic()>deadline:raise TimeoutError
    time.sleep(4)
   matches(f)
   dest=f.with_suffix('.interleave')
   if not dest.exists():
    for suffix,group in [('interleave',[mixed]),('extra',[twice,collision])]:
     data={}
     for t in group:
      with application(b,f,1280) as (tab,errors):
       r=data[t.__name__]=dict(errors=errors)
       try:t(tab,r,1280)
       except Exception as exc:r['review']=str(exc)[:200]
       print(model,suffix,t.__name__,r.get('shared'),r.get('safe'),r.get('review'),flush=True)
     f.with_suffix('.'+suffix).write_text(json.dumps(data,indent=2))
   if not f.with_suffix('.results').exists():
    data=suite(b,f,[keyboard,duplicate,deliberate,newer,qtest])
    f.with_suffix('.results').write_text(json.dumps(data,indent=2))
    f.with_suffix('.offline').write_text(json.dumps({w:z['queue'] for w,z in data.items()},indent=2))
  b.close()
