import sys,json
from pathlib import Path
lab=Path.cwd()
n=int(sys.argv[1])
sys.path.insert(0,str(lab.parent/f'research-{n}'))
from test import *
blue='vase' if n==227 else 'capsule'
folder=lab/str(n)
folder.mkdir(exist_ok=True)
probe=(lab.parent/'research-227/moving_labels.py').read_text().split('probe="""')[1].split('"""')[0]
check=(lab.parent/'research-234/layout.py').read_text().split('check=r"""')[1].split('"""')[0]
def trial(p,f,r):
 p.set_default_timeout(6500)
 p.add_init_script(probe)
 p.reload(timeout=22000)
 p.wait_for_timeout(920)
 name=f.stem
 pick(p,name,blue)
 def snap(k,width=0,key=None):
  if width:
   p.set_viewport_size(dict(width=width,height=800 if width!=740 else 390))
   p.wait_for_timeout(580)
  if key:p.keyboard.press(key)
  v=r[k]=coords(p,name)
  r['scan'][k]=p.evaluate('currentLabels()')
  r['scan'][k]['dom']=p.evaluate(check)
  r['scan'][k]['focus']=p.evaluate('document.activeElement.tagName')
  if width or key=='ArrowRight' or k=='undo':
   p.screenshot(path=folder/(name+'.'+k+'.jpg'),quality=87)
  return v
 a=snap('start')
 h=snap('moved',key='ArrowRight')
 narrow=snap('narrow',390)
 u=snap('undo',key='Control+z')
 side=snap('side',740)
 d=snap('redo',key='Control+Shift+z')
 large=snap('large',1280)
 u2=snap('back',key='Control+z')
 d2=snap('last',key='Control+Shift+z')
 r['move']=change(a,h,1)
 r['stable']=h==narrow and side==u and large==d
 r['undoOK']=r['move'] and u==a
 r['redoOK']=r['undoOK'] and d==h
 r['pass']=r['stable'] and r['redoOK'] and u2==a and d2==h
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('*.html')):
  dest=folder/(f.stem+'.resize')
  if dest.exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(source=matches(f)['output'],errors=errors,scan={})
   try:trial(tab(),f,r)
   except Exception as e:r['issue']=repr(e)[:170]
   dest.write_text(json.dumps(r))
   print(n,f.stem,r.get('move'),r.get('pass'),r.get('issue'),flush=True)
 b.close()
