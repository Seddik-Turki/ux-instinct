from cases2 import *
from collections import Counter
versions=[load(Path(p+'/package/route.py')) for p in ('../research-393/release','../research-396/release','release')]
assert hashlib.sha256(next(Path('.').glob('*.zip')).read_bytes()).hexdigest()=='04a814ccb9e8f700d94a615c2ed63fd00368a3c08d6023f9bdb6d2ec7ec9f0cb'
prefix='Build a 3D repair station with editable work orders and a team chat per machine. '
ops=['Rotate the lever around its shaft','Adjust the tilt angle','Pull the guard around the lower pivot','Drag the hatch around its hinge']
frames=['The first message reads “%s”.','One report contains the line "%s".','Example comment: "%s".','The mechanic wrote “%s” yesterday.','The part label says ‘%s’.','Add this sample to chat: "%s".','Use the title “%s”.','The manual says "%s".']
with open('paired.csv','w',encoding='utf8',newline='') as f:
 w=csv.writer(f);w.writerow(['version','frame','op','unwanted','identical','missed_real','context'])
 for v,m in zip(['180','181','182'],versions):
  counts=Counter()
  base=m.guidance(prefix,True)
  assert 'signed angle' not in base
  for frame in frames:
   for op in ops:
    q=prefix+frame%op
    content=m.guidance(q,True)
    both=m.guidance(q+' The operator can set the opening angle of the lid.',True)
    row=dict(unwanted='signed angle' in content,identical=base==content,missed_real='signed angle' not in both,context=all(token in both.lower() for token in ['draft','send']))
    counts.update(row);w.writerow([v,frame,op,*row.values()])
  print(v,counts)
print(base)

