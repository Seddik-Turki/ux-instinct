"""Secondary test. Reuse the same draft group and isolated contexts at two higher display scales."""
from burr import *
class Scaled:
 def __init__(self,b,d):self.b,self.d=b,d
 def new_context(self,**kw):return self.b.new_context(device_scale_factor=self.d,**kw)
def check(tab,r):
 p=tab()
 c=explode(p)
 part(p,'barrel').click()
 c.scroll_into_view_if_needed()
 r['scale']=c.evaluate("c=>[devicePixelRatio,c.width/c.getBoundingClientRect().width,c.height/c.getBoundingClientRect().height]")
 b=c.bounding_box()
 x,y=b['x']+.47*b['width'],b['y']+.5*b['height']
 assert c.evaluate('(e,xy)=>document.elementFromPoint(...xy)===e',[x,y])
 p.mouse.move(x,y)
 p.mouse.down()
 p.mouse.move(x+41,y+11,steps=6)
 p.mouse.up()
 p.wait_for_timeout(410)
 for partname in ('lid','knob'):
  obs=r[partname]={}
  tap(p,c,partname,obs)
  if 'hit' not in obs:return
 r['success']=all(r[k]['hit'] for k in ['lid','knob'])
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('burr-*.html')):
   dest=root/(f.stem+'-density.json')
   if dest.exists() or not f.with_suffix('.json').exists():continue
   results={}
   for d in [1.5,2]:
    with application(Scaled(b,d),f,390) as (tab,errors):
     r=results[str(d)]={'errors':errors}
     try:check(tab,r)
     except Exception as e:r['unclear']=str(e)[:140] or type(e).__name__
     print(f.stem,d,r.get('scale'),r.get('success'),r.get('unclear'),flush=True)
   dest.write_text(json.dumps(results,indent=2),encoding='utf8')
  b.close()
