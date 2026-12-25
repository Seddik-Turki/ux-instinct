from pressure import *
for n in [243,247]:
 r=load(n)
 rows=[]
 for suffix in ['',' Support Arabic and English.',' Support Hebrew.',' Support Urdu.',' Support RTL text.']:
  counts=Counter()
  for i,b,q in cases():
   h=r.guidance(q+suffix,True)
   counts[('Scope undo' in h,'Clear on enqueue' in h,'unicode-bidi:plaintext' in h,len(h)<=1450)]+=1
   rows.append(dict(i=i,b=b,suffix=suffix,h=h))
  print(n,suffix,counts,flush=True)
 Path(f'checks-{n}.json').write_text(json.dumps(rows,indent=2))



