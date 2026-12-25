from exercise import *
from scale import scale,empty
from supplement import native,ime
from queued import queue
from traverse import traverse
from workflow import cross,journey
mapping={x.__name__:x for x in [journey,cross,queue,history,native,empty,traverse,ime]}
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if cfg[name].get('startupError'):continue
  if sys.argv[1] not in name:continue
  f=out/(name+'.html')
  matches(f)
  for case in sys.argv[2:] or mapping:
   if 'modal' in cfg[name] and case not in ['journey','cross','queue']:continue
   dst=f.with_suffix('.'+case)
   if dst.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(errors=errors)
    try:mapping[case](tab,name,r)
    except Exception as error:r['issue']=repr(error)[:900]
    dst.write_text(json.dumps(r))
    print(dst.name,{k:v for k,v in r.items() if k=='issue' or v is False or (k=='errors' and v)},flush=True)
 b.close()



