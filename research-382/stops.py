from rotate import *
from check import angles
prior=root.parent/'research-370'
reports=root/'limits'
reports.mkdir(exist_ok=True)
def trial(tab,f,stem,over):
 n=f.stem;c=cfg[n]
 p=tab();p.wait_for_timeout(780);top(p,n)
 p.evaluate("""()=>{window.gestureLog=[];for(const k of ['pointerdown','pointerup','pointercancel'])document.addEventListener(k,e=>gestureLog.push([e.type,e.isTrusted,e.clientX,e.clientY]),true)}""")
 pivot=c['pivot'];grip=c['grip'];sign=c.get('swing',1)
 def readangle():
  v=view(p,n,'read',None)
  return angles(f,v)
 def arc(start,degrees):
  steps=max(1,math.ceil(abs(degrees)/2))
  for i in range(1,steps+1):p.mouse.move(*stroke(pivot,start,sign*degrees*i/steps))
 def save(k):
  p.wait_for_timeout(200)
  r[k]=readangle()
  if over in [24,132]:p.screenshot(path=reports/(stem+('.upper' if over==132 else '')+'.'+k+'.jpg'),quality=80)
 initial=readangle()
 if not 23<=initial[0]<=37:
  p.mouse.move(*grip);p.mouse.down()
  arc(grip,30-initial[0]);p.mouse.up();p.wait_for_timeout(460)
  actual=readangle()
  grip=stroke(pivot,grip,actual[0]-initial[0])
 r=dict(source=matches(f)['output'],initial=initial,pivot=pivot,grip=grip,beyond=over)
 save('start')
 a=r['start']
 assert len(a)==3,a
 p.mouse.move(*grip);p.mouse.down();save('grab')
 amount=a[0]-132 if over==132 else a[0]+over if over else 12
 arc(grip,-amount);save('out')
 count=math.ceil(abs(amount)/2)
 for i in range(count-1,-1,-1):
  p.mouse.move(*stroke(pivot,grip,-sign*amount*i/count))
  if i==count-3:save('reverse')
 save('return');p.mouse.up();save('release')
 r['events']=p.evaluate('gestureLog')
 assert r['events'][-2:]==[['pointerdown',True,*grip],['pointerup',True,*grip]],r['events']
 r['quiet']=all(r[k][1:]==a[1:] for k in ['grab','out','reverse','return','release'])
 r['reached']=abs(r['out'][0]-120)<=1 if over==132 else abs(r['out'][0])<=1 if over else 3<r['out'][0]<a[0]-3
 r['error']=max(abs(a[0]-r[k][0]) for k in ['return','release'])
 r['held']=not over or abs(r['reverse'][0]-(120 if over==132 else 0))<=1
 r['passed']=r['reached'] and r['quiet'] and r['error']<=1 and abs(a[0]-r['grab'][0])<=1
 return r
if __name__=='__main__':
 old=False
 if old:cfg.update(read(prior/'selectors.json'))
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for n,c in cfg.items():
   if old and n.endswith('control'):continue
   if c.get('fatal') or c.get('broken') or c.get('noPlan'):continue
   if len(sys.argv)>1 and not old and n not in sys.argv[1:]:continue
   f=(prior/'outputs' if old else out)/(n+'.html')
   stem=('old-' if old else '')+n
   for over in [24,132,12,0]:
    dest=reports/(stem+'.'+str(over)+'.json')
    if dest.exists():continue
    with application(b,f,1280) as (tab,errors):
     try:r=trial(tab,f,stem,over)
     except Exception as e:r=dict(issue=str(e)[:180])
     r['errors']=errors
     dest.write_text(json.dumps(r,indent=2))
     print(stem,over,[r[k][0] for k in ('start','out','reverse','return','release') if k in r],r.get('passed'),errors,r.get('issue'),flush=True)
  b.close()
