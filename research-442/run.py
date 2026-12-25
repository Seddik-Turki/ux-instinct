from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from check import *
here=Path(__file__).resolve().parent
folder=here/'trials'
steps='start first inherit second return action peer reopen'.split()
modes=['label','chat','pose']
def exercise(b,n,m,undo):
 f=out/(n+'.html')
 path=folder/(n+'.'+m+('.undo' if undo else '.wait')+'.json')
 if path.exists():return
 r=dict(source=matches(f)['output'],app=n,mode=m,undo=undo,focus=[])
 with application(b,f,1280) as (tab,errors):
  r['errors']=errors
  def front(p):
   p.bring_to_front();p.wait_for_timeout(580)
   r['focus'].append([q.evaluate('document.hidden') for q in p.context.pages])
  def opening():
   p=tab();p.set_default_timeout(6800);front(p)
   if m!='pose':show(p,n,m)
   else:ready(p,n)
   return p
  def snap(p,k):
   p.wait_for_timeout(600)
   t=locate(p,n,m) if m!='pose' else None
   v=val(t) if t else angles(p,n)
   r[k]=dict(value=v,focus=p.evaluate('document.activeElement.tagName+"#"+document.activeElement.id'),image=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=76,timeout=16000)))
  try:
   a=opening();snap(a,'start')
   x,y,_,dy=grips[n]['left']
   if m=='pose':gesture(a,grips[n]['first'])
   else:insert(a,n,m,'Mint 71. ')
   snap(a,'first')
   c=opening();snap(c,'inherit')
   if m=='pose':gesture(c,grips[n]['second'])
   else:
    t=show(c,n,m);t.click();t.press('Control+End');c.keyboard.insert_text(' Amber 82.')
   snap(c,'second');front(a);snap(a,'return')
   if m!='pose':
    t=show(a,n,m);t.click();t.press('Control+End')
   if undo:a.keyboard.press('Control+z')
   snap(a,'action');front(c);snap(c,'peer')
   c.close();a.close()
   q=opening();snap(q,'reopen')
  except Exception as e:r['issue']=str(e)[:240]
 path.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
 print(n,m,undo,r.get('issue') or (r['reopen']['value'] if m=='pose' else r['reopen']['value'][-10:]),errors[:1],flush=True)
if __name__=='__main__':
 with browser() as b:
  for n in sorted(cfg):
   if not n.endswith(sys.argv[1]):continue
   for m in modes:
    for u in [True,False]:exercise(b,n,m,u)

