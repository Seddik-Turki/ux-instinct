from results import *
base=root/'local-edit'
base.mkdir(exist_ok=True)
def test(n):
 f=out/(n+'.html');dest=base/(n+'.json')
 if dest.exists():return
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  with application(b,f,1280) as (tab,errors):
   p=tab();p.wait_for_timeout(750);p.set_default_timeout(4700)
   t=field(p,n,'note')
   orig=value(t)
   write(p,t,paste)
   v=[value(t)]
   for k in ['Control+z','Control+Shift+z']:
    p.keyboard.press(k);p.wait_for_timeout(300);v.append(value(t))
   r=dict(source=matches(f)['output'],correct=same(v,[paste+orig,orig,paste+orig]),errors=errors,withinDialog='closeEdit' in cfg[n])
   dest.write_text(json.dumps(r))
   print(n,r['correct'],errors,flush=True)
  b.close()
with ThreadPoolExecutor(2) as pool:list(pool.map(test,[n for n in cfg if not sys.argv[1:] or n in sys.argv[1:]]))


