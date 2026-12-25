from common import *
from PIL import Image,ImageChops
import io
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 data={}
 for f in sorted(out.glob('*.html')):
  if '<text ' not in get(f):continue
  for width in (390,1280):
   with application(b,f,width) as (tab,errors):
    p=tab()
    p.wait_for_timeout(720)
    present=p.evaluate("""()=>{window.groups=[['NIGHT','SIDE','WILD'],['BUS','STREETS','WATER']].map(words=>[...document.querySelectorAll('svg text')].filter(el=>words.includes(el.textContent.trim().toUpperCase())&&el.getBoundingClientRect().width>0));return groups.map(g=>g.length)}""")
    if min(present)==0:continue
    def snap(i,color):
     p.evaluate("""([idx,color])=>groups.forEach((g,k)=>g.forEach(el=>{el.style.setProperty('fill',color,'important');el.style.opacity=idx===k?'1':'0'}))""",[i,color])
     return Image.open(io.BytesIO(p.screenshot(animations='disabled'))).convert('RGB')
    masks=[]
    for i in range(2):
     dark=snap(i,'black')
     light=snap(i,'white')
     dark2=snap(i,'black')
     delta=ImageChops.difference(dark,light).convert('L')
     noise=ImageChops.difference(dark,dark2).convert('L')
     masks.append(ImageChops.subtract(delta,noise).point(lambda x:255 if x>64 else 0))
    cross=ImageChops.multiply(*masks)
    r=dict(source=matches(f)['output'],errors=errors,counts=present,pixels=[m.histogram()[255] for m in masks],shared=cross.histogram()[255],bounds=cross.getbbox())
    data[f.stem+'-'+str(width)]=r
    print(f.stem,width,r['pixels'],r['shared'],r['bounds'],flush=True)
    Path('svg.json').write_text(json.dumps(data))
 b.close()
