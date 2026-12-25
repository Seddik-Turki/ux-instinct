from make import *
from check import browser,application,insert,show,val,angles,click,ready,gesture,grips,readall
folder=here/'shots';folder.mkdir(exist_ok=True)
steps='start first inherit second return undo peer redo both final reopen'.split()
def run(b,k,m):
 f=here/'cases'/(k+'.html');path=folder/(k+'.'+m+'.json')
 if path.exists():return
 r=dict(source=sha(f.read_bytes()))
 with application(b,f,1280) as (tab,errors):
  r['errors']=errors
  def front(p):
   p.bring_to_front();p.wait_for_timeout(540)
  def openpage():
   p=tab();front(p);return p
  def snap(p,step):
   p.wait_for_timeout(550)
   t=show(p,name,'label')
   r[step]=dict(value=val(t),angles=angles(p,name),image=sha(p.screenshot(path=path.with_suffix('.'+step+'.jpg'),quality=78)))
  a=openpage();snap(a,'start')
  if m=='suffix':insert(a,name,'label','Mint 71. ')
  else:
   t=show(a,name,'label');t.click();t.press('Control+End');a.keyboard.insert_text(' Mint 71.')
  snap(a,'first')
  c=openpage();snap(c,'inherit')
  t=show(c,name,'label')
  if m=='suffix':
   t.click();t.press('Control+End');c.keyboard.insert_text(' Amber 82.')
  elif m=='prefix':insert(c,name,'label','Amber 82. ')
  elif m=='replace':
   t.click();t.press('Control+a');c.keyboard.insert_text('Amber 82.')
  snap(c,'second');front(a);snap(a,'return')
  t=show(a,name,'label');t.click();t.press('Control+End')
  a.keyboard.press('Control+z');snap(a,'undo')
  front(c);snap(c,'peer')
  front(a);a.keyboard.press('Control+Shift+z');snap(a,'redo')
  front(c);snap(c,'both')
  front(a);a.keyboard.press('Control+z');snap(a,'final')
  c.close();a.close();q=openpage();snap(q,'reopen')
  assert not errors,errors
 vals=[r[t]['value'] for t in steps]
 assert vals[1]==vals[2] and vals[3]==vals[4] and 'Amber 82.' in vals[3]
 print(k,m,[''.join(ch for ch,s in [('M','Mint 71.'),('A','Amber 82.')] if s in v) for v in vals],flush=True)
 path.write_text(json.dumps(r))
 if k=='split':
  expected=vals[3].replace('Mint 71. ','').removesuffix(' Mint 71.')
  assert vals[5:]==[expected,expected,vals[3],vals[3],expected,expected]
if __name__=='__main__':
 with browser() as b:
  for m in ['suffix','prefix','replace']:
   for k in ['split','initial']:run(b,k,m)
