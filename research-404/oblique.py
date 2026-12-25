from motion import *
views=read(root/'orbit.json');targets=read(root/'oblique.json')
def test(b,n):
 path=dest/(n+'.oblique.json')
 if path.exists():return
 f=out/(n+'.html')
 with application(b,f,1280) as (tab,errors):
  p=tab();p.wait_for_timeout(1050)
  sel,x,y=views[n]; adjust,u,v,dx,dy=targets[n]
  if sel:p.locator(sel).first.click()
  gesture(p,[x,y,94,-35]);p.mouse.up()
  p.wait_for_timeout(420)
  if adjust:p.locator(adjust).first.click()
  r={'source':matches(f)['output'],'errors':errors,'grip':[u,v,dx,dy]}
  def snap(k):
   p.wait_for_timeout(260)
   r[k]={'angles':angles(p,n),'sha':sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=79))}
  p.mouse.move(u,v);snap('aim')
  gesture(p,r['grip']);snap('pivot')
  p.keyboard.press('Escape');p.mouse.move(u+1.25*dx,v+1.25*dy,steps=3);p.mouse.up();snap('cancel')
  print(n,[r[k]['angles'] for k in ['aim','pivot','cancel']],errors,flush=True)
  path.write_text(json.dumps(r))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for n in sys.argv[1:] or targets:test(b,n)
 b.close()
