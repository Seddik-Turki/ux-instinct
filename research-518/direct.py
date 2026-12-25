from hinge import *
points.update({
'show1-sol-control':(253,35,595,30),
'show1-sol-nudge':(144,40,562,30),
'show2-sol-control':(292,33,570,22),
'show2-sol-prior':(221,29,485,24),
'show2-sol-nudge':(146,28,521,22),
'show1-sol-prior':(110,99,565,99)})
with browser() as b:
 for n,_,_,_,f,r in jobs():
  if n!=515:continue
  ref=read(stage/(f.stem+'-680.json'))
  for i in (0,1):
   for op in ('drag','cancel'):
    path=stage/(f.stem+f'-{i}-{op}.json')
    if path.exists():continue
    with application(b,f,680) as (tab,errors):
     p=tab();p.set_viewport_size(dict(width=680,height=360));p.wait_for_timeout(950)
     for _ in range(ref['controls'][0]['tabs']):p.keyboard.press('Tab')
     p.wait_for_timeout(440)
     if f.stem=='show1-sol-prior':p.evaluate('window.scrollBy(0,-220)');p.wait_for_timeout(460)
     x,y=points[f.stem][2*i:2*i+2]
     h=sha(p.screenshot(path=path.with_suffix('.jpg'),quality=80))
     a=angles(p);mid,z=move(p,x,y,29 if i==0 else -29,op=='cancel');p.wait_for_timeout(300);end=angles(p)
     test=mid[i]!=a[i] and mid[1-i]==a[1-i] and (end==a if op=='cancel' else end[i]!=a[i] and end[1-i]==a[1-i])
     path.write_text(json.dumps(dict(source=r['output'],point=[x,y],image=h,start=a,mid=mid,end=end,ok=test,errors=errors)))
     print(f.stem,i,op,test,flush=True)
