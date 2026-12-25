from probe import *
folder=root/'drags';folder.mkdir(exist_ok=True)
grips=read(root/'grips.json')
def grab(n):
 f=out/(n+'.html');dest=folder/(n+'.json')
 if dest.exists():return
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  with application(b,f,1280) as (tab,errors):
   p=tab();p.wait_for_timeout(1150)
   x,y=grips[n]
   r=dict(source=matches(f)['output'],grip=[x,y],errors=errors)
   def snap(k):
    p.wait_for_timeout(300)
    r[k]=dict(angle=value(loc(p,n,'angle')),focus=p.evaluate("document.activeElement.id||document.activeElement.tagName"),sha=sha(p.screenshot(path=folder/(n+'.'+k+'.jpg'),quality=75)))
   snap('initial')
   p.mouse.move(x,y);p.mouse.down();p.mouse.move(x,y-47,steps=12)
   snap('moving')
   p.keyboard.press('Escape');snap('escape')
   p.mouse.move(x,y-60,steps=5);p.mouse.up();snap('release')
   p.reload(timeout=15000);p.wait_for_timeout(1150)
   snap('restored')
  with application(b,f,1280) as (tab,errors):
   r['secondErrors']=errors
   p=tab();p.wait_for_timeout(1150)
   snap('fresh')
   p.mouse.move(x,y);p.mouse.down();p.mouse.move(x,y-47,steps=12);p.mouse.up()
   snap('committed')
   p.keyboard.press('Control+z');snap('undo')
   p.keyboard.press('Control+Shift+z');snap('redo')
   dest.write_text(json.dumps(r))
   print(n,[v['angle'] for v in r.values() if type(v)==dict],errors,flush=True)
  b.close()
with ThreadPoolExecutor(2) as pool:list(pool.map(grab,[n for n in grips if not sys.argv[1:] or n in sys.argv[1:]]))


