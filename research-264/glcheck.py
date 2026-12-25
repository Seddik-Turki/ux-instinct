from common import *
with sync_playwright() as pw:
 for args in [[],['--use-angle=swiftshader','--enable-unsafe-swiftshader']]:
  b=pw.chromium.launch(channel='msedge',args=args)
  p=b.new_page()
  p.on('console',lambda msg:print(msg.type,msg.text[:240]))
  p.set_content(render(get(out/'show2-astra-nudge.html')))
  p.wait_for_timeout(800)
  print(args,p.evaluate('!!document.createElement("canvas").getContext("webgl2")'),p.locator('#fallback').is_visible())
  b.close()
