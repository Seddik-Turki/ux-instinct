from pathlib import Path
import sys,os
lab=Path.cwd()
src=lab.parent/'research-284'
sys.path.insert(0,str(src))
os.chdir(src)
from legibility import *
def red(p):
 c=p.locator('canvas:visible').first
 b=c.bounding_box()
 im=Image.open(io.BytesIO(p.screenshot())).convert('RGB')
 pixels=[]
 for x in range(max(int(b['x']),0),min(int(b['x']+b['width']),im.width),2):
  for y in range(max(int(b['y']),0),min(int(b['y']+b['height']),im.height),2):
   a,g,v=im.getpixel((x,y))
   if a>g+55 and a>v+48 and a>100:pixels.append((x,y))
 if len(pixels)<40:return None
 return [sorted(pt[i] for pt in pixels)[len(pixels)//2] for i in [0,1]]+[len(pixels)]
def act(p,f,r):
 p.add_init_script(probe)
 p.reload(timeout=18000)
 p.wait_for_timeout(810)
 control(p,f.stem,'Front').click()
 p.wait_for_timeout(1300)
 c=p.locator('canvas:visible').first
 r['start']=coords(p,f.stem)
 blue=locate(p)
 chair=red(p)
 r.update(blue=blue,chair=chair)
 if not blue or not chair:return
 def snap(k):
  p.wait_for_timeout(440)
  d=p.evaluate('currentLabels()')
  d.update(p.evaluate(check))
  d['mixed']=p.evaluate(scan)['mixed']
  r[k]=d
  p.screenshot(path=lab/(f.stem+'.'+k+'.jpg'),quality=90)
 snap('before')
 x,y=blue[:2]
 # Align in projection while keeping original depth.
 p.mouse.move(x,y)
 p.mouse.down()
 p.mouse.move(chair[0],y,steps=14)
 p.mouse.up()
 r['end']=coords(p,f.stem)
 r['moved']=change(r['start'],r['end'],1)
 r['gap']=abs(r['end'][0][0]-r['end'][1][0])
 snap('adjacent')
 p.set_viewport_size(dict(width=390,height=860))
 p.wait_for_timeout(570)
 c.scroll_into_view_if_needed()
 snap('phone')
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('*.html')):
  dest=lab/(f.stem+'.json')
  if dest.exists() or not f.with_suffix('.title').exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(source=matches(f)['output'],errors=errors)
   try:act(tab(),f,r)
   except Exception as e:r['issue']=repr(e)[:190]
   dest.write_text(json.dumps(r))
   print(f.stem,r.get('gap'),r.get('moved'),[(k,len(r[k]['pairs']),len(r[k]['hits']),len(r[k]['mixed'])) for k in ['before','adjacent','phone'] if k in r],r.get('issue'),flush=True)
 b.close()
