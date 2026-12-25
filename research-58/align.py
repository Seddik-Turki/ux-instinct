from stage import *
import math
def centroid(p):
 return p.locator('canvas').first.evaluate("""c=>{
 const g=c.getContext('2d'),w=c.width,h=c.height,A=g.getImageData(0,0,w,h).data,b=c.getBoundingClientRect()
 let n=0,x=0,y=0;for(let j=0;j<h;j++)for(let i=0;i<w;i++){
 let t=(j*w+i)*4;if(A[t]>72&&A[t]>1.65*A[t+1]&&A[t]>1.5*A[t+2]){x+=i;y+=j;n++}}
 if(n<25)throw Error('chair mask too small')
 return [b.x+x/n*b.width/w,b.y+y/n*b.height/h,n]}""")
def drag(p,orbit):
 c=p.locator('canvas').first
 b=c.bounding_box()
 if orbit:
  x,y=b['x']+b['width']*.22,b['y']+b['height']*.35
  p.mouse.move(x,y)
  p.mouse.down()
  p.mouse.move(x+orbit,y,steps=10)
  p.mouse.up()
  p.wait_for_timeout(300)
 m=p.locator('[data-mode=move]:visible')
 if m.count():m.first.click()
 x,y=red(p)
 p.mouse.click(x,y)
 p.wait_for_timeout(120)
 a=centroid(p)
 state=info(p)
 dx=min(32,round(b['width']*.07))
 dy=round(dx*.35)
 p.mouse.move(x,y)
 p.mouse.down()
 p.mouse.move(x+dx,y+dy,steps=9)
 p.wait_for_timeout(200)
 z=centroid(p)
 final=info(p)
 p.mouse.up()
 diff=[round(z[i]-a[i],2) for i in [0,1]]
 err=math.hypot(diff[0]-dx,diff[1]-dy)
 result=dict(orbit=orbit,before=state,after=final,requested=[dx,dy],measured=diff,mask=[a[2],z[2]],pxError=round(err,2))
 if not state[0] or 'chair' not in state[0].lower() or final==state:result['review']='check hit or blocked movement'
 elif abs(z[2]/a[2]-1)>.10:result['review']='mask area changed over 10%'
 return result
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('stage-*.html')):
  dest=root/(f.stem+'-align.json')
  if dest.exists():continue
  r={}
  for w in [390,1280]:
   row=r[w]=[]
   for dx in [0,90,-90]:
    try:
     with application(b,f,w) as (tab,errors):
      v=drag(tab(),dx)
      v['errors']=errors
      row.append(v)
    except Exception as e:row.append(dict(review=str(e)[:160]))
   print(f.stem,w,[(v.get('pxError'),v.get('review')) for v in row],flush=True)
  dest.write_text(json.dumps(r,indent=2))
 b.close()
