from prism import *
class Density:
 def __init__(self,b):self.b=b
 def new_context(self,**kwargs):return self.b.new_context(device_scale_factor=2,**kwargs)
def main():
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('prism-*.html')):
   if not f.with_suffix('.json').exists() or len(sys.argv)>1 and not any(x in f.stem for x in sys.argv[1:]):continue
   r={}
   try:
    with application(Density(b),f,390) as (tab,errors):
     p=tab()
     c=p.locator('canvas').first
     for width in (390,920):
      p.set_viewport_size(dict(width=width,height=860))
      p.wait_for_timeout(390)
      r[width]=c.evaluate('e=>({client:e.clientWidth,backing:e.width,dpr:devicePixelRatio})')
     r['errors']=errors
   except Exception as e:r['unclear']=str(e)[:110]
   print(f.stem,r,flush=True)
   (root/(f.stem+'-retina.json')).write_text(json.dumps(r,indent=2))
  b.close()
if __name__=='__main__':main()
