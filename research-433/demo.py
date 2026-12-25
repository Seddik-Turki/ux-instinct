from make import *
from check import application,angles,gesture,grips,ready,show,browser,insert,readall
folder=here/'shots';folder.mkdir(exist_ok=True)
with browser() as b:
 for k in ['split','initial']:
  f=here/'cases'/(k+'.html')
  with application(b,f,1280) as (tab,errors):
   p=tab();p.wait_for_timeout(900)
   r=dict(source=sha(f.read_bytes()),errors=errors)
   def snap(step):
    p.wait_for_timeout(460)
    assert not errors,errors
    r[step]=dict(image=sha(p.screenshot(path=folder/(k+'.'+step+'.jpg'),quality=88)),angles=angles(p,name),values=readall(p,name))
   snap('start')
   insert(p,name,'label','Check 71. ');ready(p)
   for part in ['left','right']:
    gesture(p,grips[name][part]);snap(part)
   p.keyboard.press('Control+z');snap('undo')
   p.keyboard.press('Control+Shift+z');snap('redo')
   for i,dx in enumerate([130,125,125,-280,-100]):
    gesture(p,[145 if dx>0 else 710,352,dx,0]);snap('turn'+str(i))
   p.close();p=tab();snap('reopen')
   (folder/(k+'.json')).write_text(json.dumps(r))
   print(k,[v['angles'] for v in r.values() if type(v)==dict])
