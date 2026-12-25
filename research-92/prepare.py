from pathlib import Path
import zipfile
prev=Path('../research-91')
s=(prev/'host.py').read_text().replace('89/UX-Instinct-v2.17.2','91/UX-Instinct-v2.17.3').replace('c4c66a66de022240bb92d10d6fb8aa7fbffe735f8009c355f60da7c2100ceb68','2a421a27c25cf6f33e938e2ff3c5257df0454f11b1b8bee1c250a843824cabe0')
Path('host.py').write_text(s)
from host import *
with zipfile.ZipFile(archive) as z:
 p=Path('candidate')
 p.mkdir(exist_ok=True)
 for f in ['library.json','route.py']:(p/f).write_bytes(z.read('package/'+f))
s=(prev/'study.py').read_text().replace("'radio'","'cue'").replace("plan=[(k,m,'recovery') for k in tasks for m in models]","plan=[(k,m,a) for k in tasks for i,m in enumerate(models) for a in (['candidate','control'] if i==0 else ['control','candidate'])]")
Path('study.py').write_text(s)
sys.path.insert(0,'candidate')
import route
q=Path('brief.txt').read_text().strip()
h=route.guidance(q,True)
Path('proposed.txt').write_text(h,encoding='utf8')
print(route.select(q)[0],h)
