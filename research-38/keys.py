"""Supplementary behavior check for retention of the draft's explicit send binding."""
from beacon import *
import sys
def measure(tab):
 p=tab()
 room(p,'Newsroom')
 r={}
 t=field(p)
 for k in ('Enter','Shift+Enter','Control+Enter','Meta+Enter','composition'):
  token='Input '+str(100+len(r))
  t.fill(token)
  if k=='composition':
   t.evaluate("""e=>e.dispatchEvent(new KeyboardEvent('keydown',{bubbles:true,cancelable:true,key:'Enter',code:'Enter',isComposing:true,ctrlKey:true,keyCode:229}))""")
  else:t.press(k)
  p.wait_for_timeout(480)
  text=t.input_value()
  r[k]=dict(sent=feed(p).inner_text().count(token),retained=text.startswith(token),linebreak='\n' in text)
 return r
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('beacon-*.html')):
   if not f.with_suffix('.json').exists() or len(sys.argv)>1 and not any(x in f.stem for x in sys.argv[1:]):continue
   result={}
   for w in [390,1280]:
    with application(b,f,w) as (tab,errors):
     try:r=measure(tab)
     except Exception as e:r={'unclear':str(e)[:100]}
     r['errors']=errors
     result[w]=r
     print(f.stem,w,[x['sent'] for x in r.values() if isinstance(x,dict)],flush=True)
   (root/(f.stem+'-keys.json')).write_text(json.dumps(result,indent=2))
  b.close()
