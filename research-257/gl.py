from scout import *
with sync_playwright() as pw:
 for args in [[],['--use-gl=angle','--use-angle=swiftshader']]:
  b=pw.chromium.launch(channel='msedge',args=args)
  with application(b,out/'show1-astra-control.html',1280) as (tab,errors):
   p=tab()
   p.on('console',lambda m:print(m.text[:245]) if m.type=='error' else None)
   p.reload(timeout=16000)
   p.wait_for_timeout(990)
   print(args,p.evaluate("!!document.querySelector('canvas').getContext('webgl')"),p.locator('#fallback').is_visible(),locate(p),errors,flush=True)
  b.close()
