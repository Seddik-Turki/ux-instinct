from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-257'))
from scout import *
rows=[]
with sync_playwright() as pw:
 for args in [[],['--use-gl=angle','--use-angle=swiftshader']]:
  b=pw.chromium.launch(channel='msedge',args=args)
  for w in [1280,390]:
   for key in ['original','repaired']:
    f=lab/(key+'.html')
    with application(b,f,w) as (tab,errors):
     p=tab()
     logs=[]
     p.on('console',lambda m:logs.append(m.text[:214]) if m.type=='error' else None)
     p.reload(timeout=16000)
     p.wait_for_timeout(930)
     gl=p.evaluate("!!document.querySelector('canvas').getContext('webgl')")
     fallback=p.locator('#fallback').is_visible()
     r=dict(width=w,args=args,variant=key,errors=errors,logs=logs,gl=gl,fallback=fallback)
     assert gl and not errors
     p.screenshot(path=f.with_suffix('.'+str(w)+str(len(args))+'.jpg'))
     if key=='original':assert fallback and any('uMode' in msg and 'Precisions' in msg for msg in logs)
     else:
      assert not fallback and not logs,(errors,logs)
      pt=locate(p)
      print(w,pt,flush=True)
      x,y=pt[:2]
      def coords():return p.locator('#x1,#z1').evaluate_all("els=>els.map(e=>Number(e.value))")
      r['before']=coords()
      p.mouse.move(x,y)
      p.mouse.down()
      p.mouse.move(x+28,y+8,steps=7)
      p.mouse.up()
      p.wait_for_timeout(450)
      r['after']=coords()
      assert r['before']!=r['after'],r
     rows.append(r)
     Path('checks.json').write_text(json.dumps(rows,indent=2))
  b.close()
