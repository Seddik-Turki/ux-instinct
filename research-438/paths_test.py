from pathlib import Path
import sys
home=Path(__file__).resolve().parent
sys.path.insert(0,str(home.parent/'research-437'))
from check import *
def test(b,n,method):
 f=out/(n+'.html')
 path=home/(n+'.'+method+'.json')
 if path.exists():return
 r=dict(app=n,method=method,source=matches(f)['output'],console=[])
 with application(b,f,1280) as (tab,errors):
  r['errors']=errors
  def visit():
   p=tab()
   p.set_default_timeout(6500)
   p.on('console',lambda x:r['console'].append(x.text[:190]) if x.type=='error' else None)
   p.wait_for_timeout(860)
   show(p,n,'chat').wait_for(state='visible')
   return p
  def snap(k):
   p.wait_for_timeout(650)
   t=locate(p,n,'chat')
   r[k]=dict(value=val(t),count=locate(p,n,'log').text_content().count('Order 84'),image=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=74)))
  try:
   p=visit()
   r['type']=locate(p,n,'chat').evaluate('e=>e.tagName')
   insert(p,n,'chat','Order 84')
   snap('typed')
   p.close();p=visit();snap('restore')
   if r['restore']['value']=='Order 84':
    t=locate(p,n,'chat')
    if method=='click':
     if locate(p,n,'send').is_enabled():locate(p,n,'send').click()
     else:r['disabled']=True
    else:t.click();t.press('End');t.press('Enter')
    snap('send')
    if r['send']['count']==1 and r['send']['value']=='':
     insert(p,n,'chat','Next 95');snap('later')
     for k,key in [('undo','Control+z'),('again','Control+z'),('redo','Control+Shift+z')]:
      p.keyboard.press(key);snap(k)
   p.close();p=visit();snap('reopen')
  except Exception as e:r['issue']=str(e)[:320]
 path.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
 print(n,method,r.get('issue') or [r.get(k,{}).get('value') for k in ['restore','send','undo','again','redo','reopen']],flush=True)
if __name__=='__main__':
 with browser() as b:
  for n in sys.argv[1:] or cfg:
   for method in ['click','enter']:test(b,n,method)

