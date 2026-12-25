from oblique import *
def trial(p,f,dy,r):
 p.wait_for_timeout(740)
 a=view(p,f.stem,'start',None)
 p.mouse.move(209,556);p.mouse.down();p.mouse.move(273,556+dy,steps=15);p.mouse.up()
 p.wait_for_timeout(800)
 d=view(p,f.stem,'orbit',None)
 assert equal(angles(f,a),angles(f,d))
 x,y=d['blue']['grip']
 r['grip']=[x,y]
 p.mouse.move(x,y);p.mouse.down()
 q=[]
 for j in range(13):
  p.mouse.move(x+round(j*43/12),y-round(j*26/12))
  p.wait_for_timeout(60)
  q.append(float(p.locator('#angle-blue').input_value()))
 p.mouse.move(x,y,steps=12);p.mouse.up()
 p.wait_for_timeout(200)
 r['track']=q
 r['net']=signed(q[-1]-q[0])
 r['largest']=max(abs(signed(u-v)) for u,v in zip(q,q[1:]))
 r['back']=float(p.locator('#angle-blue').input_value())
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 f=out/'show1-sol-control.html'
 for dy in [-18,0,28,70]:
  with application(b,f,1280) as (tab,errors):
   r=dict(source=matches(f)['output'],errors=errors)
   trial(tab(),f,dy,r)
   print(dy,r['track'],r['net'],r['largest'],r['back'],flush=True)
   Path('pitch'+str(dy)+'.json').write_text(json.dumps(r))
 b.close()
