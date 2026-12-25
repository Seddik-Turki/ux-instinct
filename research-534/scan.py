import sys
from pathlib import Path
sys.path.insert(0,str(Path('../research-530').resolve()))
from directed import *
files=sorted((root/'outputs').glob('wardrobe-*.html'))
selector='.messages,.thread,.feed'
reaction='button.reaction,button.react'
js="""()=>{const scroll=[...document.querySelectorAll('.messages,.thread,.feed')].filter(e=>e.clientHeight).sort((a,b)=>(b.scrollHeight-b.clientHeight)-(a.scrollHeight-a.clientHeight))[0]
if(!scroll)return null
let frame=scroll.getBoundingClientRect()
let rows=[]
for(let [i,e] of [...scroll.querySelectorAll('button.reaction,button.react')].entries()){
 let r=e.getBoundingClientRect(),x=r.x+r.width/2,y=r.y+r.height/2
 if(!r.width||!r.height||y<Math.max(0,frame.top)||y>=Math.min(innerHeight,frame.bottom))continue
 let t=document.elementFromPoint(x,y)
 rows.push([i,Math.round(x),Math.round(y),e.contains(t),e.contains(t)?'':(t?.closest('button')?.className||t?.className||t?.tagName||'other')])
}
return {rows,top:scroll.scrollTop,height:frame.height,bottom:frame.bottom,range:scroll.scrollHeight-scroll.clientHeight}
}"""
def start(b,f):
 return application(b,f,390)
def run(b,i,f):
 with start(b,f) as (tab,errors):
  p=tab();p.set_default_timeout(4000);p.wait_for_timeout(760)
  d={'source':sha(f.read_bytes()),'errors':errors,'states':[]}
  p.evaluate("""()=>{window.testScroll=[...document.querySelectorAll('.messages,.thread,.feed')].filter(e=>e.clientHeight).sort((a,b)=>(b.scrollHeight-b.clientHeight)-(a.scrollHeight-a.clientHeight))[0]}""")
  for j in range(13):
   p.evaluate('j=>testScroll.scrollTo({top:(testScroll.scrollHeight-testScroll.clientHeight)*j/12,behavior:"instant"})',j)
   p.wait_for_timeout(280)
   g=p.evaluate(js)
   d['states'].append(g)
   if j==0 or any(not a[3] for a in g['rows']):p.screenshot(path=f'{i}-{j}.jpg',quality=87)
   if j==0:d['tools']=p.evaluate("""()=>[...document.querySelectorAll('button')].filter(e=>{let r=e.getBoundingClientRect();return r.x>=0&&r.right<=innerWidth&&r.y>=0&&r.bottom<=innerHeight}).map(e=>[e.id,e.className,e.getAttribute('aria-label')||e.title||e.innerText.slice(0,18)])""")
  Path(f'{i}.json').write_text(json.dumps(d))
  print(i,len([a for g in d['states'] for a in g['rows']]),sum(not a[3] for g in d['states'] for a in g['rows']),flush=True)
if __name__=='__main__':
 with browser() as b:
  for i,f in enumerate(files):
   try:run(b,i,f)
   except Exception as e:print(i,str(e)[:120],flush=True)
