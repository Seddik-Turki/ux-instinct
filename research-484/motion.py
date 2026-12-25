from pathlib import Path
import sys
lab=Path(__file__).resolve().parent
sys.path.append(str(lab.parent/'research-483'))
from check import *
folder=lab/'motion';folder.mkdir(exist_ok=True)
modes={'solo':'One held arrow','peer':'Other tab adjusts right panel'}
stages={'start':'1 · Focus left slider','hold':'1 · Three Right keydowns','commit':'1 · Key up','right':'Other panel','return':'1 · Return','undo':'1 · Undo','redo':'1 · Redo','reopen':'Reopen'}
def trial(b,n,m):
 f=out/(n+'.html');path=folder/f'{n}.{m}.json'
 if path.exists():return
 row=dict(source=matches(f)['output'],mode=m)
 with application(b,f,1280) as (tab,errors):
  row['errors']=errors
  def visit():
   p=tab();p.bring_to_front();p.wait_for_timeout(1090);p.set_default_timeout(7100)
   p.evaluate("""()=>{window.keyLog484=[];for(let k of ['keydown','keyup','visibilitychange'])addEventListener(k,e=>keyLog484.push([k,e.key,e.repeat,e.isTrusted,document.hidden]),true)}""")
   return p
  def snap(p,k):
   p.wait_for_timeout(530)
   row[k]=dict(angles=angles(p,n),focus=locate(p,n,'left').evaluate('e=>e===document.activeElement'),active=p.evaluate('!document.hidden'),image=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=77)))
  try:
   a=visit();left=locate(a,n,'left')
   left.focus();snap(a,'start')
   for i in range(3):a.keyboard.down('ArrowRight');a.wait_for_timeout(110)
   snap(a,'hold');a.keyboard.up('ArrowRight');snap(a,'commit')
   if m=='peer':
    c=visit();r=locate(c,n,'right');r.focus();row['before']=angles(c,n)
    c.keyboard.press('ArrowRight');snap(c,'right');row['otherKeys']=c.evaluate('keyLog484')
    a.bring_to_front()
   else:snap(a,'right')
   snap(a,'return')
   if not row['return']['focus']:left.focus()
   a.keyboard.press('Control+z');snap(a,'undo')
   a.keyboard.press('Control+Shift+z');snap(a,'redo')
   row['keys']=a.evaluate('keyLog484')
   if m=='peer':c.close()
   a.close();p=visit();snap(p,'reopen');p.close()
  except Exception as e:row['issue']=str(e)[:350] or type(e).__name__
 path.with_suffix('.issue' if 'issue' in row else '.json').write_text(json.dumps(row))
 print(n,m,row.get('issue') or [row[k]['angles'] for k in stages],flush=True)
if __name__=='__main__':
 with browser() as b:
  for n in sys.argv[1:] or cfg:
   for m in modes:trial(b,n,m)

