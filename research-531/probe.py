import sys
from pathlib import Path
sys.path.insert(0,str(Path('../research-530').resolve()))
from directed import *
def each(b):
 for file in sorted((root/'outputs').glob('wardrobe-*.html')):
  with application(b,file,390) as (tab,errors):
   p=tab();p.wait_for_timeout(600)
   yield file.stem[9:],p
def rotate(p):
 typein(p,draft)
 for w,h in [(390,430),(680,360)]:
  p.set_viewport_size(dict(width=w,height=h));p.wait_for_timeout(560)
if __name__=='__main__':
 with browser() as b:
  for k,p in each(b):
   rotate(p)
   print(k,field(p).evaluate("""e=>{let a=[];while(e){let r=e.getBoundingClientRect();a.push([e.className||e.id||e.tagName,Math.round(r.y),Math.round(r.height),e.scrollHeight,getComputedStyle(e).minHeight]);e=e.parentElement}return a}"""),flush=True)
