from views import *
def distance(a,b):
 if a.size!=b.size:return 0
 return max(ImageStat.Stat(ImageChops.difference(a,b)).mean)
def trial(p,f,r):
 p.set_default_timeout(6300)
 p.wait_for_timeout(900)
 name=f.stem
 pick(p,name,'capsule')
 c=p.locator('canvas:visible').first
 c.scroll_into_view_if_needed()
 p.wait_for_timeout(600)
 bounds=c.bounding_box()
 x,y=settings(name).get('orbit',[.34,.24])
 x,y=bounds['x']+x*bounds['width'],bounds['y']+y*bounds['height']
 r['target']=p.evaluate('([x,y])=>document.elementFromPoint(x,y)?.tagName',[x,y])
 r['point']=[x,y]
 r['targetCanvas']=r['target']=='CANVAS'
 r['start']=coords(p,name)
 p.mouse.move(x,y)
 def snap(k):
  raw=c.screenshot(path=f.with_suffix('.orbit'+k+'.jpg'),type='jpeg',quality=77)
  im=Image.open(io.BytesIO(raw)).convert('RGB')
  r[k]=dict(pos=center(im,name),shot=sha(raw))
  return im
 initial=snap('initial')
 p.mouse.down(button=settings(name).get('orbitButton','left'))
 p.mouse.move(x+.37*bounds['width'],y+.03*bounds['height'],steps=22)
 p.mouse.up(button=settings(name).get('orbitButton','left'))
 p.mouse.move(0,0)
 p.wait_for_timeout(1200)
 r['after']=coords(p,name)
 pick(p,name,'capsule')
 p.wait_for_timeout(490)
 after=snap('rotated')
 r['difference']=distance(initial,after)
 r['orbit']=r['difference']>3 and r['start']==r['after'] and r['targetCanvas']
 for _ in range(4):p.keyboard.press('ArrowRight')
 r['moved']=coords(p,name)
 p.wait_for_timeout(280)
 snap('right')
 for _ in range(4):p.keyboard.press('ArrowLeft')
 r['end']=coords(p,name)
 p.wait_for_timeout(280)
 snap('back')
 d=r['delta']=delta(r['rotated'],r['right'])
 b=delta(r['rotated'],r['back'])
 r['pass']=bool(r['orbit'] and change(r['after'],r['moved'],1) and d and d[0]>=4 and d[0]>abs(d[1]) and b and max(map(abs,b))<=4 and r['end']==r['after'])
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('show*.html')):
  if sys.argv[1] not in f.stem:continue
  dest=f.with_suffix('.orbit')
  if dest.exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(source=matches(f)['output'],errors=errors)
   try:trial(tab(),f,r)
   except Exception as e:r['issue']=repr(e)[:175]
   dest.write_text(json.dumps(r))
   print(f.stem,r.get('orbit'),r.get('delta'),r.get('pass'),r.get('issue'),flush=True)
 b.close()
