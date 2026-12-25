from measure_build import *
import probe
stem='stage2-astra-control'
f=out/(stem+'.html')
original=probe.coordinates
def slow(p):
 p.wait_for_timeout(670)
 return original(p)
probe.coordinates=slow
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for case in ['capture','touch','blur','other','owner']:
  p=f.with_suffix('.'+case)
  if not p.exists():continue
  if read(p).get('valid',read(p).get('active')):continue
  with application(b,f,1280) as (tab,errors):
   r=dict(errors=errors)
   if case=='capture':
    capture.__globals__['coordinates']=slow
    capture(tab,f,r)
   elif case in ['touch','blur']:probe.interrupt(tab,f,r,*points(f),case)
   else:
    release.__globals__['coordinates']=slow
    release(tab,f,r,case=='owner')
   p.with_suffix('.settled'+case).write_text(json.dumps(r))
   print(case,{k:v for k,v in r.items() if type(v)==bool},flush=True)
 b.close()
