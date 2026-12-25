from test import *
from PIL import ImageChops,ImageStat
views=['front','right','back','left']
def camera(p,name,view):
 c=settings(name)
 if 'viewSelect' in c:
  p.locator(c['viewSelect']).first.select_option(label=c.get(view,view.title()))
 elif view in c:p.locator(c[view]).first.click()
 else:
  rx=re.compile(r'\b'+('(?:back|rear)' if view=='back' else view)+r'\b',re.I)
  for loc in [p.get_by_role('button',name=rx),p.get_by_role('tab',name=rx),p.get_by_role('radio',name=rx),p.get_by_text(rx)]:
   if loc.count() and loc.first.is_visible():
    loc.first.click()
    break
  else:raise ValueError('missing camera '+view)
 p.wait_for_timeout(1170)
def center(im,name):
 r,g,b=im.split()
 mask=ImageChops.multiply(ImageChops.subtract(b,r).point(lambda v:255 if v>39 else 0),ImageChops.subtract(b,g).point(lambda v:255 if v>18 else 0))
 pixels=mask.load()
 vals=[(i,j) for j in range(0,im.height,2) for i in range(0,im.width,2) if pixels[i,j]]
 if settings(name).get('excludeViolet'):
  vals=[(x,y) for x,y in vals if im.getpixel((x,y))[1]>im.getpixel((x,y))[0]+6]
 bright=[(x,y) for x,y in vals if im.getpixel((x,y))[2]>145]
 if len(bright)>=40:vals=bright
 if len(vals)<40:return None
 return [sorted(t[k] for t in vals)[len(vals)//2] for k in [0,1]]+[len(vals)]
def delta(a,b):
 if not a['pos'] or not b['pos']:return None
 return [v-u for u,v in zip(a['pos'][:2],b['pos'][:2])]
def trial(p,f,r):
 name=f.stem
 p.set_default_timeout(6200)
 p.wait_for_timeout(950)
 c=p.locator('canvas:visible').first
 previous=None
 for view in views:
  camera(p,name,view)
  pick(p,name,'capsule')
  c.scroll_into_view_if_needed()
  p.mouse.move(0,0)
  p.wait_for_timeout(350)
  steps=[]
  for j,key in enumerate(['','Right','Left','Up','Down']):
   if key:
    for _ in range(4):p.keyboard.press('Arrow'+key)
   v=coords(p,name)
   p.wait_for_timeout(320)
   path=f.with_suffix('.'+view+str(j)+'.jpg')
   raw=c.screenshot(path=path,type='jpeg',quality=77,timeout=7000)
   im=Image.open(io.BytesIO(raw)).convert('RGB')
   if j==0:
    diff=ImageStat.Stat(ImageChops.difference(im,previous)).mean if previous and previous.size==im.size else None
    previous=im
   steps.append(dict(key=key,v=v,pos=center(im,name),size=im.size,shot=sha(raw)))
  a,b,d,e,g=steps
  x=delta(a,b)
  y=delta(d,e)
  changed=diff is None or max(diff)>2
  moved=change(a['v'],b['v'],1)
  right=bool(x and x[0]>=4 and abs(x[0])>abs(x[1]))
  up=bool(y and y[1]<=-4 and abs(y[1])>abs(y[0]))
  def returns(a,b):
   v=delta(a,b)
   return bool(v and max(map(abs,v))<=4 and a['v']==b['v'])
  r[view]=dict(steps=steps,change=diff,changed=changed,moved=moved,dx=x,dy=y,right=right,up=up,horizontal=changed and moved and right and returns(a,d),vertical=changed and change(d['v'],e['v'],1) and up and returns(d,g))
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('show*.html')):
   if sys.argv[1] not in f.stem:continue
   path=f.with_suffix('.views')
   if path.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(errors=errors,source=matches(f)['output'])
    try:trial(tab(),f,r)
    except Exception as e:r['issue']=repr(e)[:260]
    path.write_text(json.dumps(r))
    print(f.stem,r.get('issue'),[(k,r[k]['dx'],r[k]['dy']) for k in views if k in r],flush=True)
  b.close()
