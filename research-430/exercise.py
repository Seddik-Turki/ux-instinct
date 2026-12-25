from make import *
import check
from check import application,angles,ready,show,gesture,grips,browser,read,insert,readall
def run(b,k):
 f=here/'cases'/(k+'.html')
 assert sha(f.read_bytes())==read(f.with_suffix('.json'))['output']
 folder=here/'shots';folder.mkdir(exist_ok=True)
 path=folder/(k+'.json')
 if path.exists():return
 with application(b,f,1280) as (tab,errors):
  r=dict(errors=errors,source=sha(f.read_bytes()))
  def openpage():
   p=tab();p.bring_to_front();p.wait_for_timeout(700);show(p,name,'label');ready(p);return p
  def snap(p,step):
   p.wait_for_timeout(450)
   r[step]=dict(angles=angles(p,name),values=readall(p,name),image=sha(p.screenshot(path=folder/(k+'.'+step+'.jpg'),quality=80)))
  def front(p):
   p.bring_to_front();p.wait_for_timeout(440)
  a=openpage();c=openpage();front(a);snap(a,'start')
  insert(a,name,'label','Story 71. ');snap(a,'story')
  front(c);snap(c,'before');insert(c,name,'essay','Notes 82. ');snap(c,'notes')
  front(a);snap(a,'return')
  for key,step in [('Control+z','undo'),('Control+Shift+z','redo')]:
   a.keyboard.press(key);snap(a,step)
  front(c);snap(c,'peer')
  c.close();a.close();q=openpage();snap(q,'reopen')
  assert not errors,errors
  def bits(t):
   return [int(marker in text) for marker,text in zip(['Story 71.','Notes 82.'],r[t]['values'])]
  steps='start story before notes return undo redo peer reopen'.split()
  trace=[bits(t) for t in steps]
  r['full']=trace==[[0,0],[1,0],[1,0],[1,1],[1,1],[0,1],[1,1],[1,1],[1,1]]
  print(k,trace,r['full'],flush=True)
  path.write_text(json.dumps(r));assert k=='initial' or r['full']
with browser() as b:
 for k in ['initial','split']:run(b,k)
