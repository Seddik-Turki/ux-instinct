from rotate import *
from check import angles,delta,equal
def run_oblique(p,f,r):
 n=f.stem;c=cfg[n]
 p.wait_for_timeout(750)
 def snap(k):
  d=view(p,n,k,out/(n+'.oblique.'+k+'.jpg'))
  r[k]=d
  d['angles']=angles(f,d)
  return d
 first=snap('initial')
 l,t,x2,y2=first['bounds']
 w=x2-l;h=y2-t
 x,y=c.get('orbitFrom',[round(l+.19*w),round(t+.68*h)])
 hit="([x,y])=>!!document.elementFromPoint(x,y)?.matches('#stage[role=application],#elevation-view,#installation-view') || !!document.elementFromPoint(x,y)?.closest('canvas,svg,[data-uxscene]')"
 assert p.evaluate(hit,[x,y]),'orbit point covered'
 p.evaluate("""()=>{window.touches=[];for(let k of ['pointerdown','pointermove','pointerup','pointercancel','lostpointercapture'])window.addEventListener(k,e=>touches.push([k,e.isTrusted,e.clientX,e.clientY,e.buttons]),true)}""")
 p.mouse.move(x,y);p.mouse.down()
 p.mouse.move(x+64,y-18,steps=15);p.mouse.up()
 p.wait_for_timeout(1000)
 a=snap('orbit')
 assert equal(a['angles'],first['angles']),'orbit moved an object'
 assert first['blue'] and a['blue'],'missing blue'
 r['centerShift']=round(math.dist(a['blue']['center'],first['blue']['center']),2)
 r['orbited']=r['centerShift']>=4 or delta(first['blue']['axis'],a['blue']['axis'])>4
 x,y=c.get('obliqueGrip',a['blue']['grip'])
 if 'obliqueGrip' not in c:
  blue=a['blue']
  angle=math.radians(blue['axis'])
  radius=min(45,max(12,math.sqrt(blue['count'])*.65))
  x=round(blue['center'][0]+radius*math.cos(angle))
  y=round(blue['center'][1]+radius*math.sin(angle))
 r['grip']=[x,y]
 assert p.evaluate(hit,[x,y]),'object point covered'
 dx,dy=c.get('obliqueDelta',[43,-26])
 p.mouse.move(x,y);p.mouse.down()
 grabbed=snap('picked')
 p.mouse.move(x+dx,y+dy,steps=12)
 mid=snap('away')
 p.mouse.move(x+dx-14,y+dy+22,steps=6)
 p.mouse.move(x,y,steps=12)
 back=snap('back')
 p.mouse.up()
 drop=snap('drop')
 r['events']=p.evaluate('touches')
 r['grabDelta']=delta(a['angles'][0],grabbed['angles'][0])
 r['movement']=delta(mid['angles'][0],a['angles'][0])
 r['isolated']=all(equal(z['angles'][1:],a['angles'][1:]) for z in [grabbed,mid,back,drop])
 r['returnError']=max(delta(z['angles'][0],a['angles'][0]) for z in [back,drop])
 r['drift']=round(math.dist(a['blue']['center'],drop['blue']['center']),2) if drop['blue'] else None
 r['pass']=bool(r['orbited'] and r['movement']>2 and r['isolated'] and r['grabDelta']<=1 and r['returnError']<=1 and r['drift'] is not None and r['drift']<=4)
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for n,c in cfg.items():
   f=out/(n+'.html')
   dest=f.with_suffix('.oblique')
   if c.get('broken') or dest.exists() or (len(sys.argv)>1 and not any(x in n for x in sys.argv[1:])):continue
   with application(b,f,1280) as (tab,errors):
    r=dict(source=matches(f)['output'],errors=errors)
    try:run_oblique(tab(),f,r)
    except Exception as e:r['issue']=str(e)[:150] or type(e).__name__
    dest.write_text(json.dumps(r))
    print(n,{k:v for k,v in r.items() if k not in ('events','source') and type(v)!=dict},flush=True)
  b.close()
