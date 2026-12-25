from motion import *
params=read(root/'orbit.json')
def test(b,n):
 path=dest/(n+'.orbit.json')
 if path.exists():return
 f=out/(n+'.html')
 with application(b,f,1280) as (tab,errors):
  p=tab();p.wait_for_timeout(950)
  sel,x,y=params[n]
  if sel:p.locator(sel).first.click()
  p.mouse.move(x,y)
  r={'source':matches(f)['output'],'errors':errors}
  for k in ['side','turned','back']:
   if k!='side':
    spec=[x,y,94,-35] if k=='turned' else [x+94,y-35,-94,35]
    gesture(p,spec);p.mouse.up()
   p.wait_for_timeout(420)
   r[k]={'angles':angles(p,n),'sha':sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=78))}
  print(n,[r[k]['angles'] for k in ['side','turned','back']],errors,flush=True)
  path.write_text(json.dumps(r))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for n in sys.argv[1:] or params:test(b,n)
 b.close()
