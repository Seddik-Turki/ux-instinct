from rotate import *
from check import angles
trials=root/'tips'
trials.mkdir(exist_ok=True)
def check_pair(tab,f,index,target,r,path):
 p=tab();p.wait_for_timeout(700);top(p,f.stem)
 c=cfg[f.stem]
 pivot,tip=c['weights'][index]
 def snap(step):
  v=view(p,f.stem,step,trials/(path+'.'+step+'.jpg'))
  r[step]=angles(f,v)
 def stroke_to(degrees):
  xy=stroke(pivot,tip,degrees)
  p.mouse.move(*xy)
 r['pivot']=pivot;r['tip']=tip
 p.evaluate("""()=>{window.events=[];for (const k of ['pointerdown','pointercancel','pointerup']) addEventListener(k,e=>events.push([e.type,e.isTrusted,e.clientX,e.clientY]),true)}""")
 snap('start')
 a=r['start']
 r['orientation']=round(signed(heading(tip[0]-pivot[0],tip[1]-pivot[1])-a[index]),2)
 r['surface']=p.evaluate("([x,y])=>document.elementFromPoint(x,y)?.tagName",tip)
 p.mouse.move(*tip);p.mouse.down()
 snap('grab')
 extent=target-a[index]+(12 if target else -12)
 steps=math.ceil(abs(extent)/3)
 for j in range(1,steps+1):stroke_to(extent*j/steps)
 snap('stop')
 for j in range(steps-1,-1,-1):stroke_to(extent*j/steps)
 p.mouse.up()
 snap('drop')
 r['events']=p.evaluate('events')
 assert r['events']==[['pointerdown',True,*tip],['pointerup',True,*tip]],r['events']
 r['quiet']=all(abs(r[k][j]-a[j])<=1 for k in ['grab','stop','drop'] for j in range(3) if j!=index)
 r['error']=abs(r['drop'][index]-a[index])
 r['reached']=abs(r['stop'][index]-target)<=1 and abs(a[index]-target)>=5
 r['passed']=r['reached'] and r['quiet'] and r['error']<=1 and abs(r['grab'][index]-a[index])<=1
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for n,c in cfg.items():
   if 'weights' not in c or (len(sys.argv)>1 and n not in sys.argv[1:]):continue
   f=out/(n+'.html')
   for i in range(3):
    for t in [0,120]:
     path=f'{n}.{i}.{t}';dest=trials/(path+'.json')
     if dest.exists():continue
     with application(b,f,1280) as (tab,errors):
      r=dict(source=matches(f)['output'],errors=errors)
      try:check_pair(tab,f,i,t,r,path)
      except Exception as e:r['issue']=repr(e)[:140]
      dest.write_text(json.dumps(r))
      print(path,r.get('orientation'),r.get('stop'),r.get('drop'),r.get('passed'),r.get('issue'),flush=True)
  b.close()
