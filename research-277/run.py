from pathlib import Path
import sys
lab=Path.cwd()
n=int(sys.argv[1])
src=lab.parent/f'research-{n}'
sys.path.insert(0,str(src))
from test import *
folder=lab/str(n)
folder.mkdir(exist_ok=True)
def trial(p,name,r):
 def capture(k):
  p.wait_for_timeout(470)
  r[k]=coords(p,name)
  p.screenshot(path=folder/(name+'.'+k+'.jpg'),quality=81)
 def drag(i,dx,dy):
  pt=locate(p)
  r['point'+str(i)]=pt
  x,y=pt[:2]
  p.mouse.move(x,y)
  p.mouse.down()
  p.mouse.move(x+dx,y+dy,steps=8)
 p.wait_for_timeout(820)
 capture('start')
 drag(1,38,17)
 p.mouse.up()
 capture('saved')
 p.reload(timeout=20000)
 p.wait_for_timeout(700)
 capture('first')
 drag(2,-45,16)
 capture('preview')
 p.reload(timeout=20000)
 p.mouse.up()
 p.wait_for_timeout(700)
 capture('returned')
 r['valid']=change(r['start'],r['saved'],1) and change(r['first'],r['preview'],1)
 r['persistent']=r['saved']==r['first'] and change(r['start'],r['saved'],1)
 r['leak']=r['returned']==r['preview'] and r['preview']!=r['first']
 r['ok']=r['valid'] and r['persistent'] and r['returned']==r['saved']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('*.html')):
  if n==275 and 'control' in f.name:continue
  if not f.with_suffix('.fixed').exists() or (len(sys.argv)>2 and sys.argv[2] not in f.stem):continue
  dest=folder/(f.stem+'.json')
  if dest.exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(source=matches(f)['output'],errors=errors)
   try:trial(tab(),f.stem,r)
   except Exception as e:r['issue']=repr(e)[:120]
   dest.write_text(json.dumps(r))
   print(n,f.stem,r.get('valid'),r.get('persistent'),r.get('leak'),r.get('ok'),r.get('issue'),flush=True)
 b.close()
