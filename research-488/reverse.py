from pathlib import Path
import sys
lab=Path(__file__).resolve().parent

from check import *
folder=lab/'reverse';folder.mkdir(exist_ok=True)
modes={'before':'Specs before Undo','after':'Specs after Undo'}
prefix='Coastal. '
note='Matte finish. '
titles={'start':'1 · Synopsis','edit':'1 · Add opening','notes':'2 · Print specifications','remote':'2 · Change finish','return':'1 · Return','undo':'1 · Undo','redo':'1 · Redo','wall':'Reopen synopsis','saved':'Reopen production notes'}
def order(m):
 return ['start','edit']+(['undo'] if m=='after' else [])+['notes','remote','return']+(['undo'] if m=='before' else [])+['redo','wall','saved']
def trial(b,n,m):
 f=out/(n+'.html');path=folder/f'{n}.{m}.json'
 if path.exists():return
 row=dict(source=matches(f)['output'],mode=m)
 with application(b,f,1280) as (tab,errors):
  row['errors']=errors
  def visit():
   p=tab();p.bring_to_front();p.wait_for_timeout(1060);p.set_default_timeout(7200)
   return p
  def snap(p,k):
   p.wait_for_timeout(620)
   field='essay' if k in ['notes','remote','saved'] else 'label'
   t=locate(p,n,field)
   row[k]=dict(text=val(t),visible=t.is_visible(),focus=t.evaluate('e=>e.ownerDocument.activeElement===e&&e.ownerDocument.hasFocus()'),active=p.evaluate('!document.hidden'),image=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=76)))
  try:
   a=visit();c=visit();show(c,n,'essay').wait_for(state='visible')
   a.bring_to_front()
   t=show(a,n,'label');t.click();t.press('Control+Home');snap(a,'start')
   a.keyboard.insert_text(prefix);snap(a,'edit')
   if m=='after':a.keyboard.press('Control+z');snap(a,'undo')
   c.bring_to_front();snap(c,'notes')
   row['hidden']=a.evaluate('document.hidden')
   insert(c,n,'essay',note);snap(c,'remote')
   a.bring_to_front();snap(a,'return')
   if m=='before':a.keyboard.press('Control+z');snap(a,'undo')
   a.keyboard.press('Control+Shift+z');snap(a,'redo')
   a.close();c.close()
   p=visit();show(p,n,'label').wait_for(state='visible');snap(p,'wall')
   show(p,n,'essay').wait_for(state='visible');snap(p,'saved');p.close()
  except Exception as e:row['issue']=str(e)[:380] or type(e).__name__
 path.with_suffix('.issue' if 'issue' in row else '.json').write_text(json.dumps(row))
 print(n,m,row.get('issue') or [row[k]['text'][:9] for k in order(m)],flush=True)
if __name__=='__main__':
 with browser() as b:
  for n in sys.argv[1:] or cfg:
   for m in modes:trial(b,n,m)


