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
   p=tab();p.bring_to_front();p.wait_for_timeout(700);show(p,name,'chat');ready(p);return p
  def snap(p,step):
   p.wait_for_timeout(450)
   r[step]=dict(angles=angles(p,name),values=readall(p,name),image=sha(p.screenshot(path=folder/(k+'.'+step+'.jpg'),quality=80)))
  def front(p):
   p.bring_to_front();p.wait_for_timeout(440)
  a=openpage();insert(a,name,'chat','Draft 15');ready(a)
  c=openpage();front(a);snap(a,'start')
  gesture(a,grips[name]['left']);snap(a,'left')
  front(c);snap(c,'before');gesture(c,grips[name]['right']);snap(c,'right')
  front(a);snap(a,'return')
  for key,step in [('Control+z','undo'),('Control+Shift+z','redo')]:
   a.keyboard.press(key);snap(a,step)
  front(c);snap(c,'peer')
  c.close();a.close();q=openpage();snap(q,'reopen')
  assert not errors,errors
  initial=r['start']['angles'];left=r['left']['angles'];right=r['right']['angles'];combined=[left[0],right[1]]
  assert abs(initial[0]-left[0])>5 and abs(initial[1]-right[1])>5
  r['full']=r['before']['angles']==left and all(r[t]['angles']==combined for t in ('right','return','redo','reopen','peer')) and r['undo']['angles']==[initial[0],right[1]]
  print(k,[d['angles'] for d in r.values() if type(d)==dict],r['full'],flush=True)
  path.write_text(json.dumps(r));assert k=='initial' or r['full']
with browser() as b:
 for k in ['initial','split']:run(b,k)

