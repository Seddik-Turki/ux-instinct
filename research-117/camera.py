from probe import *
from pathlib import Path
src=get(root/'scout.py')
find=src.split("d['points']=c.evaluate(")[1].split('"""')[1]
def camera(tab,r,f):
 p=setup(tab)
 c=p.locator('canvas').first
 x,y=points(f)
 a=r['initial']=coordinates(p)
 move(p,x,y)
 p.mouse.up()
 b=r['placed']=coordinates(p)
 r['placedAlone']=isolated(a,b)
 thumb=sha(c.screenshot())
 def button(value):
  p.locator('button,[role=button]').filter(has_text=re.compile(value,re.I)).first.click(timeout=2200)
  p.wait_for_timeout(900)
 button('top')
 top=r['top']=coordinates(p)
 r['changed']=sha(c.screenshot())!=thumb
 r['switch']=r['placedAlone'] and b==top and r['changed']
 r['cameraUndo']=False
 if r['placedAlone']:
  state=key(p,'Control+z')
  if state==a:
   r['cameraUndo']=key(p,'Control+Shift+z')==b
  elif state!=b:raise AssertionError(state)
 c.scroll_into_view_if_needed()
 p.wait_for_timeout(200)
 pt=r['topPoint']=c.evaluate(find)[0]
 if pt is None and f.stem=='stage2-sol-guided':
  pt=r['topPoint']=[529,469]
 x,y=pt[:2]
 move(p,x,y,-38,21)
 p.mouse.up()
 d=r['moved']=coordinates(p)
 r['topDrag']=isolated(b,d)
 if r['topDrag']:
  x,y=(c.evaluate(find)[0] or [x-38,y+21])[:2]
  p.mouse.move(x,y)
  p.mouse.down()
  p.mouse.move(1265,14,steps=12)
  p.mouse.up()
  e=r['outer']=coordinates(p)
  center=any(x<0 or z<0 for x,z in a)
  lo,hi=((-4,-2.5),(4,2.5)) if center else ((0,0),(8,5))
  r['bounds']=isolated(d,e) and all(lo[j]<=e[1][j]<=hi[j] for j in [0,1])
 else:e=d
 button('perspective')
 r['returnView']=coordinates(p)==e
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in out.glob('stage*.html'):
   dest=f.with_suffix('.camera')
   if dest.exists() and 'issue' in read(dest):
    dest.with_suffix('.firstCamera').write_bytes(dest.read_bytes())
   elif dest.exists() or not f.with_suffix('.1280').exists():continue
   matches(f)
   with application(b,f,1280) as (tab,errors):
    r=dict(errors=errors)
    try:camera(tab,r,f)
    except Exception as e:r['issue']=repr(e)[:120]
    print(f.stem,{k:v for k,v in r.items() if type(v)==bool or k in ['issue','errors']},flush=True)
    dest.write_text(json.dumps(r))
  b.close()

