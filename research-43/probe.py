"""One independent offline browser context per case. Keep model output immutable."""
from extra import *
import sys
def run(app,cases,widths=(390,1280)):
 args=sys.argv[1:]
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob(app+'-*.html')):
   if not f.with_suffix('.json').exists() or args and not any(k in f.stem for k in args):continue
   results={}
   for w in widths:
    row=results[w]={}
    for test in cases:
     r=row[test.__name__]={}
     try:
      with application(b,f,w) as (tab,errors):
       r['errors']=errors
       test(tab,r,w)
     except Exception as e:r['unclear']=str(e)[:160]
    print(f.stem,w,row,flush=True)
   dest=root/(f.stem+'-actions.json')
   tmp=dest.with_suffix('.tmp')
   tmp.write_text(json.dumps(results,indent=2))
   tmp.replace(dest)
  b.close()
