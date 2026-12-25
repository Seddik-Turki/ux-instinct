import sys
from pathlib import Path
sys.path.insert(0,str(Path('../research-518').resolve()))
from stagecheck import *
def each(b):
 for n,_,_,_,f,r in jobs():
  if n!=515:continue
  d=read(stage/(f.stem+'-680.json'))
  assert d['source']==sha(f.read_bytes())
  with application(b,f,680) as (tab,errors):
   p=tab();p.set_viewport_size(dict(width=680,height=360));p.wait_for_timeout(550)
   yield f.stem,p,d,errors
if __name__=='__main__':
 with browser() as b:
  for name,p,d,errors in each(b):
   print(name,p.evaluate("""()=>{function chain(e){let a=[];for(;e&&e!==document.body;e=e.parentElement){let b=e.getBoundingClientRect();a.push((e.id?'#'+e.id:e.className?'.'+e.className:e.tagName)+':'+[b.y,b.width,b.height].map(Math.round).join('/'))}return a.join(' ')}return [...document.querySelectorAll('canvas,svg,input[type=range]')].filter(e=>e.getBoundingClientRect().width>160).map(chain).join(' | ')}"""),flush=True)
