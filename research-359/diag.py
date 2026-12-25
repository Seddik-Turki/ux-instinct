from rotate import *
f=out/'show2-sol-nudge.html'
d=Path('diagnostic');d.mkdir(exist_ok=True)
s=get(f).replace('  const parts = geometry();','  const parts = geometry();window.__testData={view,width,height,parts:parts.length,p0:project([0,0,0]),pt:project(vertices(parts[0])[0]),state:[canvas.width,canvas.height],can:canvas.getBoundingClientRect().toJSON()};')
dest=d/f.name
dest.write_text(s,encoding='utf8')
dest.with_suffix('.json').write_text(json.dumps(dict(output=sha(dest.read_bytes()))))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 with application(b,dest,1280) as (tab,errors):
  p=tab();p.wait_for_timeout(1350)
  for k in ['before','end']:
   if k=='end':top(p,f.stem)
   print(p.evaluate('window.__testData'),errors,flush=True)
   p.screenshot(path=d/(k+'.jpg'))
 b.close()
