from pathlib import Path
import sys,json
sys.path.insert(0,str(Path('../research-526').resolve()))
from narrow import browser,extra,jobs,spacing,sliders,angles,read,sha,folder
names=["show1-astra-control","show1-sol-prior","show2-astra-prior","show2-astra-nudge"]
geometry="""()=>{
const data=[]
for(let el of document.body.querySelectorAll('*')){
 const b=el.getBoundingClientRect(),c=getComputedStyle(el)
 if(b.width<1||b.height<1||el.closest('svg,canvas,template')||b.left<0&&b.right<0)continue
 if(b.right<=innerWidth+0.1&&b.left>=0&&el.scrollWidth<=el.clientWidth+1)continue
 data.push([el.id||el.className||el.tagName,Math.round(b.left),Math.round(b.top),Math.round(b.width),Math.round(b.right),el.scrollWidth-el.clientWidth,c.overflowX])
}
return {overflow:document.documentElement.scrollWidth-innerWidth,data:data.slice(0,32)}
}"""
def each(b):
 for n,_,_,_,f,r in jobs():
  if n!=515 or f.stem not in names:continue
  with extra.application(b,f,320) as (tab,errors):
   p=tab();p.bring_to_front();p.set_viewport_size(dict(width=320,height=640));p.wait_for_timeout(550)
   yield f,p,errors
if __name__=='__main__':
 with browser() as b:
  for f,p,errors in each(b):
   print(f.stem,flush=True)
   p.add_style_tag(content=spacing);p.wait_for_timeout(400)
   print(p.evaluate(geometry),flush=True)
