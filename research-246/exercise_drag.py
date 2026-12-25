from pathlib import Path
import sys,math
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-218'))
from test import *
def exercise(p,r,width,action):
 p.wait_for_timeout(800)
 name='show1-astra-nudge'
 def snap(k):r[k]=coords(p,name)
 snap('start')
 x,y=(settings(name).get('point') or locate(p))[:2]
 p.mouse.move(x,y)
 p.mouse.down()
 p.mouse.move(x+45,y+21,steps=11)
 snap('preview')
 p.set_viewport_size(dict(width=width,height=p.viewport_size['height']))
 p.wait_for_timeout(530)
 snap('resized')
 if action!='still':p.mouse.move(x+47,y+21)
 snap('tiny')
 if action=='cancel':p.keyboard.press('Escape')
 p.mouse.up()
 snap('release')
 if action!='cancel':
  r['undo']=press(p,name,'Control+z')
  r['redo']=press(p,name,'Control+Shift+z')
  r['history']=r['undo']==r['start'] and r['redo']==r['release'] and change(r['start'],r['release'],1)
 else:r['history']=r['start']==r['release']
 r['delta']=round(math.dist(r['preview'][1],r['tiny'][1]),3)
 r['pass']=bool(r['history'] and change(r['start'],r['preview'],1) and r['preview']==r['resized'] and r['delta']<=.20 and (r['release']==r['preview'] if action=='still' else r['release']==r['tiny'] if action=='tiny' else True))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for width,action in [(1040,'tiny'),(1280,'tiny'),(1040,'still'),(1040,'cancel'),(1450,'tiny'),(960,'tiny')]:
  for f in [out/'show1-astra-nudge.html',lab/'adapted.html']:
   path=lab/f'{width}-{action}-{f.stem}.json'
   if path.exists():continue
   assert sha(f.read_bytes())==read(lab/'hashes.json')[f.name]
   with application(b,f,1280) as (tab,errors):
    r=dict(source=sha(f.read_bytes()),errors=errors)
    exercise(tab(),r,width,action)
    path.write_text(json.dumps(r))
    print(path.name,r['delta'],r['pass'],flush=True)
 b.close()
