import sys
from pathlib import Path
sys.path.insert(0,str(Path('../research-518').resolve()))
from stagecheck import *
import common,extra
exec(common.source.replace('timeout=16000','timeout=180000'),vars(extra))
from test import spacing,box,check
out=Path('narrow');out.mkdir(exist_ok=True)
def probe(b,n,file,r):
 name=f'{n}-{file.stem}'
 path=out/(name+'.json')
 if path.exists():return
 result={'source':r['output']}
 with extra.application(b,file,320) as (tab,errors):
  p=tab();p.bring_to_front();p.set_viewport_size(dict(width=320,height=640));p.wait_for_timeout(650)
  p.set_default_timeout(4200)
  for state in ['original','spaced']:
   if state=='spaced':p.add_style_tag(content=spacing);p.wait_for_timeout(390)
   g=p.evaluate(box);d=p.evaluate(check)
   d.update(overflow=g['overflow'],overlap=g['total'],image=sha(p.screenshot(path=out/(name+'-'+state+'.jpg'),quality=88)))
   result[state]=d
  try:
   if n==515:
    reached=[]
    for _ in range(48):
     p.keyboard.press('Tab')
     i=sliders(p).evaluate_all('es=>es.indexOf(document.activeElement)')
     if i<0:continue
     if i in reached:break
     reached.append(i)
     t=sliders(p).nth(i);p.wait_for_timeout(240)
     before=angles(p)
     p.keyboard.press('ArrowRight');p.wait_for_timeout(240)
     now=angles(p)
     hit=t.evaluate("e=>{let r=e.getBoundingClientRect();return [.1,.5,.9].every(x=>e.contains(document.elementFromPoint(r.left+x*r.width,r.top+r.height/2)))}")
     p.screenshot(path=out/(name+f'-angle{i}.jpg'),quality=89)
     p.keyboard.press('ArrowLeft');p.wait_for_timeout(190)
     result['angle'+str(i)]=dict(before=before,now=now,restore=angles(p),hit=hit)
     if len(reached)>=2:break
   else:
    t=field(p)
    p.mouse.click(*center(t))
    p.keyboard.insert_text(draft);p.wait_for_timeout(530)
    btn=button(p)
    result['draft']=value(p)==draft
    result['hit']=btn.evaluate("e=>{let r=e.getBoundingClientRect();return [.15,.5,.85].every(x=>[.2,.5,.8].every(y=>e.contains(document.elementFromPoint(r.left+x*r.width,r.top+y*r.height))))}")
    result['gap']=t.evaluate("e=>e.scrollHeight-e.clientHeight-e.scrollTop")
    p.screenshot(path=out/(name+'-typed.jpg'),quality=89)
    if result['draft']:
     p.mouse.click(*center(btn));p.wait_for_timeout(520)
     result['sent']=[value(p)=='',p.locator('body').inner_text().count('Bring two stands')]
  except Exception as e:result['issue']=str(e)[:100]
  result['errors']=errors
 path.write_text(json.dumps(result))
 print(name,result['original']['overflow'],result['spaced']['overflow'],result.get('issue',''),result.get('sent'),result.get('hit'),result.get('gap'),[result.get('angle'+str(i),{}).get('hit') for i in range(2)],flush=True)
if __name__=='__main__':
 with browser() as b:
  for n,_,_,_,f,r in jobs():probe(b,n,f,r)
