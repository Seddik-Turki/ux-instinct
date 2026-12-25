from pathlib import Path
import sys
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'research-449'))
from check import *
folder=base/'records';folder.mkdir(exist_ok=True)
markers=['Maple 71','Cedar 82']
steps=['local','inherit','edit','visible','click','peer','first','second']
def run_trial(b,n,i):
 f=out/(n+'.html')
 path=folder/f'{n}.{i}.json'
 if path.exists():return
 r=dict(source=matches(f)['output'],app=n,run=i)
 with application(b,f,1280) as (tab,errors):
  r['errors']=errors
  def visit():
   p=tab();p.set_default_timeout(5200);p.bring_to_front();p.wait_for_timeout(800)
   show(p,n,'chat').wait_for(state='visible')
   return p
  def snap(p,k):
   p.wait_for_timeout(650)
   draft=locate(p,n,'chat')
   thread=locate(p,n,'log').inner_text()
   r[k]=dict(image=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=78)),text=val(draft),copies=[thread.count(m) for m in markers],buttons=[s[:80] for s in p.locator('button:visible').all_inner_texts() if re.search('shared|draft|recover|other',s,re.I)])
  try:
   a=visit();insert(a,n,'chat',markers[0]);snap(a,'local')
   c=visit();snap(c,'inherit')
   t=show(c,n,'chat');t.click();t.press('Control+a');c.keyboard.insert_text(markers[1]);snap(c,'edit')
   a.bring_to_front();snap(a,'visible')
   r['disabled']=locate(a,n,'send').is_disabled()
   if not r['disabled']:click(a,n,'send')
   snap(a,'click')
   c.bring_to_front();snap(c,'peer')
   c.close();a.close()
   for k in ['first','second']:
    p=visit();snap(p,k);p.close()
   assert r['local']['text']==markers[0] and r['edit']['text']==markers[1]
   assert not errors
  except Exception as e:r['issue']=str(e)[:420] or type(e).__name__
 path.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
 print(n,i,r.get('issue') or [(r[k]['text'],r[k]['copies']) for k in ['visible','click','peer','second']],flush=True)
if __name__=='__main__':
 with browser() as b:
  for i in [1,2]:
   for n in sys.argv[1:] or cfg:run_trial(b,n,i)
