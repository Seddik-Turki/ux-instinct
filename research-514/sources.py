import collections,json,gzip,re,hashlib
from pathlib import Path
from urllib.parse import urlsplit
root=Path('../collection/raw')
seen=set();rows=[]
for k in ['systemdocs','accesspractice','servicepractice','interactionhelp']:
 for p in sorted((root/k).rglob('*.gz')):
  for i,l in enumerate(gzip.open(p,'rb'),1):
   x=json.loads(l);u=urlsplit(x['url'])
   repo='/'.join(u.path.split('/')[1:3])
   if u.hostname!='github.com' or repo not in ('BabylonJS/Documentation','f3d-app/f3d','playcanvas/developer-site'):continue
   body=x.get('text','');digest=hashlib.sha256(body.encode()).hexdigest()
   if len(body)<350 or digest in seen:continue
   seen.add(digest)
   m=list(re.finditer(r'fit (?:the )?(?:view|camera|screen|scene|object|model)|frame (?:the )?(?:selection|object|scene|mesh)|focus (?:the |on )?(?:selection|camera|object|model|mesh)|auto.?frame|framingbehavior|bounding (?:box|sphere)|camera (?:reset|controls)|aspect ratio|fitto(view|screen)',body,re.I))
   if not m:continue
   rows.append(dict(url=x['url'],source=str(p.relative_to(root)),line=i,digest=digest,hits=len(m),repo=repo))
   if repo!='playcanvas/developer-site':
    print(len(rows)-1,u.path.split('/')[-1],body[max(0,m[0].start()-38):m[0].end()+94].replace('\n',' '))
Path('camera.json').write_text(json.dumps(rows,indent=1))
print(len(seen),len(rows),collections.Counter(x['repo'] for x in rows))
