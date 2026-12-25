from chatcheck import *
import common,extra
exec(common.source.replace('timeout=16000','timeout=180000'),vars(extra))
with browser() as b:
 for n,_,_,_,f,r in jobs():
  if n!=516:continue
  path=dest/f'{n}-{f.stem}-room.json'
  if not path.exists():continue
  old=read(path)
  if old.get('Seed Exchange')==one and old.get('Food Court')=='':continue
  with extra.application(b,f,1280) as (tab,errors):
   p=tab();p.bring_to_front();p.wait_for_timeout(1000);typein(p,one)
   result=dict(key=f.stem,study=n,kind='room',source=r['output'],errors=errors)
   for i,target in enumerate(['Food Court','Seed Exchange']):
    p.screenshot(path=path.with_suffix('.room'+str(i)+'.jpg'),quality=78)
    opts=p.evaluate("""s=>[...document.querySelectorAll('button,[role=button],a,li,span,div')].filter(e=>e.innerText?.includes(s)&&e.innerText.length<60&&e.getBoundingClientRect().width>0&&e.getBoundingClientRect().left<300).map(e=>{let r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2,e.tagName,e.className]})""",target)
    print(f.stem,target,opts[:3],flush=True)
    x,y,*_=next((o for o in opts if o[2]=='BUTTON'),opts[-1])
    p.mouse.click(x,y);p.wait_for_timeout(1450);result[target]=value(p)
   p.screenshot(path=path.with_suffix('.room2.jpg'),quality=75)
   print(result,flush=True)
   path.with_suffix('.manual').write_text(json.dumps(result))
