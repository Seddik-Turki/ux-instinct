from views import *
def lum(rgb):
 v=[c/255 for c in rgb]
 a,b,c=[p/12.92 if p<=.04045 else ((p+.055)/1.055)**2.4 for p in v]
 return .2126*a+.7152*b+.0722*c
def capture(page,el):
 box=el.bounding_box()
 if not box:return None
 def snap():return Image.open(io.BytesIO(page.screenshot(clip=box))).convert('RGB')
 original=snap()
 el.evaluate("e=>e.style.visibility='hidden'")
 bg=snap()
 el.evaluate("e=>e.style.visibility=''")
 again=snap()
 if ImageChops.difference(original,again).getbbox():return dict(unstable=True)
 fg=lum([int(i) for i in re.findall(r'\d+',el.evaluate('e=>getComputedStyle(e).color'))][:3])
 ratios=[]
 for a,b in zip(original.getdata(),bg.getdata()):
  if max(abs(x-y) for x,y in zip(a,b))<3:continue
  lo,hi=sorted([fg,lum(b)])
  ratios.append((hi+.05)/(lo+.05))
 return dict(pixels=len(ratios),below=sum(v<4.5 for v in ratios),minimum=round(min(ratios),2) if ratios else None)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 f=out/'show1-sol-nudge.html'
 r=dict(source=matches(f)['output'])
 with application(b,f,1280) as (tab,errors):
  p=tab()
  p.wait_for_timeout(1100)
  c=p.locator('.orbit-hint')
  for angle in ['default',*views]:
   if angle!='default':camera(p,f.stem,angle)
   r[angle]=capture(p,c)
  r['errors']=errors
 Path('contrast.json').write_text(json.dumps(r))
 print(r)
 b.close()
