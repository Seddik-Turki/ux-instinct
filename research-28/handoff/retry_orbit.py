"""Compare the visible selected and unselected canvas at each fixed camera pose."""
from lab import *
from museum import pixels
def measure(p,fr):
 c=fr.locator('canvas')
 names=fr.locator('.name')
 eyes=fr.locator('.eye')
 def pick(i):
  names.nth(i).click()
  p.wait_for_timeout(210)
 def diff(start=False):
  return c.evaluate("""(e,start)=>{
  const g=e.getContext('2d'),w=e.width,h=e.height,d=g.getImageData(0,0,w,h).data;
  if(start){e.before=d;return}
  let deltas=[];
  for(let i=0;i<d.length;i+=4){
   const a=e.before;
   if(a[i+2]>a[i]*1.28&&a[i+1]>a[i]*1.19&&a[i+2]>a[i+1]&&a[i]>28&&a[i+3]>190)
    deltas.push(Math.max(Math.abs(d[i]-a[i]),Math.abs(d[i+1]-a[i+1]),Math.abs(d[i+2]-a[i+2])))
  }
  deltas.sort((a,b)=>a-b);
  return {n:deltas.length,median:deltas[Math.floor(deltas.length/2)],max:deltas.at(-1),changed:deltas.filter(x=>x>0).length,strong:deltas.filter(x=>x>16).length}
  }""",start)
 rows=[]
 for j in range(3):
  if j:
   for _ in range(4):c.press('ArrowRight')
  pick(2)
  diff(True)
  blue=pixels(c)
  pick(3)
  d=diff()
  d['blue_center']=None if not blue else [round(blue[k],3) for k in ('x','y')]
  if w==390 and j==1:c.screenshot(path=root/('selected-'+path.name+'.png'))
  rows.append(d)
 eyes.nth(3).click()
 p.wait_for_timeout(300)
 diff(True)
 pick(2)
 return dict(views=rows,hidden_difference=diff())
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  results={}
  for path in [root.parent/'labels',root]:
   for w in [390,1280]:
    with load(b,path/'pilot'/('museum-astra-skill-retry.html' if path==root else 'museum-astra-skill.html'),w,touch=True) as (p,fr,errors):
     r=measure(p,fr)
     r['errors']=errors
     results[path.name+str(w)]=r
     print(path.name,w,r,flush=True)
  b.close()
  (root/'orbit.json').write_text(json.dumps(results,indent=2))


