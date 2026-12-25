from pathlib import Path
import sys,math
lab=Path.cwd()
rev=sys.argv[1]
sys.path.insert(0,str(lab.parent/('research-'+rev)))
from test import *
def trial(p,f,sign,r):
 n=f.stem
 p.wait_for_timeout(800)
 p.set_default_timeout(5500)
 c=p.locator('canvas:visible').first
 def snap(key):
  p.wait_for_timeout(280)
  patch=locate(p)
  r[key]=dict(pt=patch,coords=coords(p,n))
  p.screenshot(path=lab/(rev+'-'+n+'.'+str(sign)+'.'+key+'.jpg'),quality=86)
  return patch
 start=snap('initial')
 w=c.bounding_box()
 candidates=[(.15 if sign>0 else .85,y) for y in [.24,.32,.65,.56,.4,.78]]+[(.5,.22),(.5,.85)]
 for xx,yy in candidates:
  x=int(w['x']+w['width']*xx);y=int(w['y']+w['height']*yy)
  if c.evaluate('(c,v)=>document.elementFromPoint(...v)===c',[x,y]) and (not start or math.dist(start[:2],[x,y])>90):break
 else:raise ValueError('no open canvas point')
 r['gesture']=[x,y,sign*158,32]
 p.mouse.move(x,y)
 p.mouse.down()
 p.mouse.move(x+sign*158,y+32,steps=14)
 p.mouse.up()
 p.wait_for_timeout(580)
 after=snap('orbit')
 r['turned']=bool(start and after and math.dist(start[:2],after[:2])>=5 and r['initial']['coords']==r['orbit']['coords'])
 if after:p.mouse.click(*after[:2])
 snap('picked')
 for key,cmd in [('right','ArrowRight'),('up','ArrowUp')]:
  for _ in range(5):p.keyboard.press(cmd);p.wait_for_timeout(75)
  snap(key)
 for k,prior in [('right','picked'),('up','right')]:
  a,d=r[prior],r[k]
  moved=change(a['coords'],d['coords'],1)
  check=r[k+'Check']=dict(moved=moved,track=False,ok=False)
  if not a['pt'] or not d['pt']:continue
  x,y,num=a['pt'];u,v,num2=d['pt']
  dx,dy=u-x,v-y
  track=bool(r['turned'] and min(num,num2)>=40 and .55<num2/num<1.8 and r['picked']['coords']==r['orbit']['coords'])
  along,cross=(dx,dy) if k=='right' else (-dy,dx)
  check.update(dx=dx,dy=dy,track=track,ok=track and moved and along>2 and along>abs(cross))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('*.html')):
  if rev=='310' and 'control' in f.stem:continue
  for sign in [-1,1]:
   dest=lab/(rev+'-'+f.stem+'.'+str(sign)+'.json')
   if dest.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(source=matches(f)['output'],name=f.stem,rev=rev,sign=sign,errors=errors)
    try:trial(tab(),f,sign,r)
    except Exception as e:r['issue']=repr(e)[:170]
    dest.write_text(json.dumps(r))
    print(rev,f.stem,sign,r.get('turned'),r.get('rightCheck'),r.get('upCheck'),r.get('issue'),flush=True)
 b.close()
