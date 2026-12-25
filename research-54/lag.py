"""Supplementary slow lock scheduling in test contexts only. Retain native lock exclusion."""
from preview import *
import sys
def test(b,f):
 results={}
 for reverse in [False,True]:
  with application(b,f,1280) as (new,errors):
   def tab():
    p=new()
    p.evaluate("""()=>{
      const native=navigator.locks.request.bind(navigator.locks);
      navigator.locks.request=async (...args)=>{
       await new Promise(resolve=>setTimeout(resolve,350));
       return native(...args)
      }
    }""")
    return p
   r=compete(tab,reverse)
   r.pop('storage')
   r['errors']=errors
   results['reverse' if reverse else 'forward']=r
   print(f.stem,reverse,r['overlap'],r['success'],r['unchanged'],errors,flush=True)
 (root/(f.stem+'-lag.json')).write_text(json.dumps(results,indent=2),encoding='utf8')
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('folio-*.html')):
   if not f.with_suffix('.json').exists() or (root/(f.stem+'-lag.json')).exists():continue
   if len(sys.argv)>1 and not any(k in f.stem for k in sys.argv[1:]):continue
   test(b,f)
  b.close()

