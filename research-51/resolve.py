"""Rerun only unmeasured observations after adapting to a different UI."""
from probe import *
import relay,burr,folio,sys
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for stem in sys.argv[1:]:
  f=out/(stem+'.html')
  path=root/(stem+'-actions.json')
  old=root/('unresolved-'+path.name)
  if not old.exists():old.write_bytes(path.read_bytes())
  data=json.loads(path.read_text())
  module={'relay':relay,'burr':burr,'folio':folio}[stem.split('-')[0]]
  for w,cases in data.items():
   for name,obs in cases.items():
    if 'success' in obs or (w=='390' and name in ['competing','resize','fullscreen']):continue
    with application(b,f,int(w)) as (tab,errors):
     result={'errors':errors}
     try:getattr(module,name)(tab,result,int(w))
     except Exception as e:
      print(stem,w,name,'unresolved',type(e).__name__,str(e)[:120],flush=True)
      continue
     print(stem,w,name,result.get('success'),errors,flush=True)
     if 'success' in result and not errors:cases[name]=result
  tmp=path.with_suffix('.tmp')
  tmp.write_text(json.dumps(data,indent=2))
  tmp.replace(path)
 b.close()
