from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-181').resolve()))
from test import *
def trial(p,name,r,mode):
 p.set_default_timeout(5600)
 p.wait_for_timeout(810)
 pick(p,name,'piano')
 a=r['start']=coords(p,name)
 p.keyboard.down('ArrowRight')
 for _ in range(4):p.keyboard.down('ArrowRight')
 h=r['held']=coords(p,name)
 def blur():
  p.evaluate("""()=>{window.lost=false;window.addEventListener('blur',e=>window.lost=e.isTrusted,{once:true});let t=document.createElement('iframe');t.style='position:fixed;top:0;left:0;width:1px;height:1px';document.body.append(t);t.contentWindow.focus()}""")
  p.wait_for_timeout(260)
  r['blur']=p.evaluate('window.lost')
  assert r['blur']
 if mode=='key':
  blur()
  r['lost']=coords(p,name)
  p.keyboard.up('ArrowRight')
  pick(p,name,'piano')
  v=r['tap']=press(p,name,'ArrowRight')
  r['undo1']=press(p,name,'Control+z')
  r['undo2']=press(p,name,'Control+z')
  r['redo1']=press(p,name,'Control+Shift+z')
  r['redo2']=press(p,name,'Control+Shift+z')
  r['pass']=change(a,h,1) and change(h,v,1) and r['lost']==h==r['undo1']==r['redo1'] and r['undo2']==a and r['redo2']==v
 else:
  p.keyboard.up('ArrowRight')
  r['undo']=u=press(p,name,'Control+z')
  x,y,*_=settings(name).get('point') or locate(p)
  p.mouse.move(x,y)
  p.mouse.down()
  p.mouse.move(x+45,y+21,steps=11)
  r['preview']=coords(p,name)
  r['picked']=change(u,r['preview'],1)
  if mode=='blur':blur()
  else:p.keyboard.press('Escape')
  r['cancel']=coords(p,name)
  p.mouse.up()
  r['release']=coords(p,name)
  pick(p,name,'piano')
  r['redo']=press(p,name,'Control+Shift+z')
  r['again']=press(p,name,'Control+z')
  r['eligible']=change(a,h,1) and u==a
  r['pass']=r['eligible'] and r['picked'] and a==r['cancel']==r['release']==r['again'] and r['redo']==h
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('*.html')):
   if sys.argv[1] not in f.stem:continue
   for mode in ['key','escape','blur']:
    path=Path(f.stem+'.'+mode)
    if path.exists():continue
    with application(b,f,1280) as (tab,errors):
     r=dict(source=matches(f)['output'],errors=errors)
     try:trial(tab(),f.stem,r,mode)
     except Exception as e:r['issue']=repr(e)[:190]
     path.write_text(json.dumps(r))
     print(f.stem,mode,r.get('pass'),r.get('picked'),r.get('issue'),flush=True)
  b.close()
