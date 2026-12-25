from common import *
with sync_playwright() as pw:
 for args in [[],['--use-angle=swiftshader']]:
  b=pw.chromium.launch(channel='msedge',args=args)
  f=out/'show2-sol-control.html'
  with application(b,f,1280) as (tab,errors):
   p=tab()
   print(args,p.evaluate("!!document.createElement('canvas').getContext('webgl')"),p.locator('body').inner_text()[130:220],errors)
   print([s[:220] for s in p.evaluate("Array.from(document.querySelectorAll('form,[role=log],button[type=submit]'),x=>x.outerHTML.slice(0,100))")])
  b.close()
