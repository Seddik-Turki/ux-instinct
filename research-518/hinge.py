from stagecheck import *
points={
'show1-astra-control':(118,23,563,23),
'show1-astra-prior':(201,26,471,24),
'show1-astra-nudge':(108,25,578,25),
'show2-astra-control':(182,22,507,18),
'show2-astra-prior':(150,60,526,61),
'show2-astra-nudge':(118,69,554,66)}
def dragtest(b,f,points):
 path=stage/(f.stem+'-hinge.json')
 if path.exists():return
 ref=read(stage/(f.stem+'-680.json'))
 result=dict(source=ref['source'],checks=[])
 for i in [0,1]:
  with application(b,f,680) as (tab,errors):
   p=tab();p.set_viewport_size(dict(width=680,height=360));p.wait_for_timeout(1100)
   for _ in range(ref['controls'][0]['tabs']):p.keyboard.press('Tab')
   p.wait_for_timeout(480)
   x,y=points[i*2:i*2+2];dx=29 if i==0 else -29
   r=dict(i=i,point=[x,y],errors=errors,initial=angles(p))
   result['checks'].append(r)
   r['before']=sha(p.screenshot(path=path.with_suffix('.'+str(i)+'.jpg'),quality=80))
   r['cancel']=move(p,x,y,dx,True);p.wait_for_timeout(350)
   r['next']=angles(p);r['release']=move(p,x,y,dx,False)
   p.wait_for_timeout(350);r['final']=angles(p)
   r['changed']=r['final'][i]!=r['next'][i] and r['final'][1-i]==r['next'][1-i]
   r['escaped']=r['cancel'][0][i]!=r['initial'][i] and r['next']==r['initial']
 path.write_text(json.dumps(result));print(f.stem,[(t['changed'],t['escaped']) for t in result['checks']],flush=True)
if __name__=='__main__':
 with browser() as b:
  for n,_,_,_,f,r in jobs():
   if n==515 and r['valid'] and f.stem in points:dragtest(b,f,points[f.stem])
