from motion import *
n=sys.argv[1];side=sys.argv[2];i=int(side=='right')
x,y,_,_=grips[n][side]
folder=root/'calibration';folder.mkdir(exist_ok=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for dx,dy in [(0,-52),(0,52),(-52,0),(52,0),(-36,-36),(36,36)]:
  path=folder/f'{n}-{side}-{dx}-{dy}.json'
  if path.exists():continue
  with application(b,out/(n+'.html'),1280) as (tab,errors):
   p=tab();p.wait_for_timeout(720)
   a=angles(p,n);gesture(p,[x,y,dx,dy],False);p.wait_for_timeout(350);v=angles(p,n);p.mouse.up()
   path.write_text(json.dumps(dict(before=a,after=v,errors=errors)))
   print(dx,dy,a,v,flush=True)
   if abs(v[i]-a[i])>=10 and abs(v[1-i]-a[1-i])<0.05:break
