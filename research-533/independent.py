from motion import *
with browser() as b:
 for i,f in enumerate(files):
  with application(b,f,1280) as (tab,errors):
   p=tab();p.wait_for_timeout(690)
   a=pose(p)
   x1,x2,y,bgx=[round(t*2.5) for t in points[i]]
   d={'sha':sha(f.read_bytes()),'initial':a,'errors':errors}
   for j,x in enumerate([x1,x2]):
    d[str(j)]=[pose(p),*drag(p,x,y,28 if not j else -28,False)]
   Path(f'{i}-independent.json').write_text(json.dumps(d))
   print(i,d['0'],d['1'],flush=True)
