from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-98').resolve()))
from probe import *
sites={
'control':[(293,496),(342,499),(294,522),(485,486),(443,431),(536,440),(471,516),(597,569),(609,492),(602,531),(710,547),(260,571)],
'revised':[(330,435),(380,441),(331,468),(489,429),(443,381),(550,384),(478,461),(600,505),(608,416),(603,460),(710,500),(253,519)]}
targets=['keys','right edge','stand','kit','left cymbal','right cymbal','drumhead','body','scroll','neck','clear right','clear left']
def test(p,i,point):
 a=coordinates(p)
 x,y=point
 p.mouse.move(x,y)
 c=p.locator('canvas')
 cursor=c.evaluate('e=>getComputedStyle(e).cursor')
 p.mouse.down()
 p.mouse.move(x+27,y+13,steps=5)
 z=coordinates(p)
 p.mouse.up()
 q=coordinates(p)
 moved=[k for k in range(3) if q[k]!=a[k]]
 expect=[] if i>=10 else [0 if i<3 else 1 if i<7 else 2]
 return dict(target=targets[i],xy=point,cursor=cursor,moved=moved,expect=expect,correct=expect==moved,preview=z==q)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for arm in sys.argv[1:]:
  f=out/('stage1-astra-'+arm+'.html')
  matches(f)
  rows=[]
  with application(b,f,1280) as (tab,errors):
   for i,point in enumerate(sites[arm]):
    p=setup(tab)
    rows.append(test(p,i,point))
    p.close()
   p=setup(tab)
   a=coordinates(p)
   p.get_by_text('Drum kit',exact=True).first.click(timeout=2400)
   p.keyboard.press('ArrowRight')
   after=coordinates(p)
   source=p.evaluate('document.activeElement.tagName')
   p.close()
   r=dict(rows=rows,errors=errors,listStart=a,listEnd=after,focused=source)
   print(arm,[d['target'] for d in rows if not d['correct']],a[1],after[1],errors)
   Path('outputs',arm+'.json').write_text(json.dumps(r))
 b.close()
