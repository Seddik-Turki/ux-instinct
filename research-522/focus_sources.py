import gzip,re,json,hashlib,collections
from pathlib import Path
from urllib.parse import urlsplit
root=Path('../collection/raw')
rows=[];seen=set();count=0
for k in ['systemdocs','accesspractice','servicepractice','interactionhelp','componentguides','spatialdocs','productguides']:
 for p in sorted((root/k).rglob('*.gz')):
  for i,l in enumerate(gzip.open(p,'rb'),1):
   x=json.loads(l);u=urlsplit(x.get('url',''));count+=1
   repo='/'.join(u.path.split('/')[1:3])
   if u.hostname!='github.com' or repo.split('/')[0].lower() not in ['w3c','w3c-ccg','adobedocs','apple','microsoft','google','playcanvas','babylonjs','f3d-app','uswds','nhsuk','carbon-design-system','mozilla','onlyoffice','mdn']:continue
   s=x.get('text') or '';key=hashlib.sha256(s.encode()).hexdigest()
   if key in seen:continue
   seen.add(key)
   terms=list(re.finditer(r'(?:focus|active (?:option|item|element)|selected item|slider).{0,120}(?:scroll|in view|obscur|fully visible|visible in|visibility)|(?:scroll|obscur|in view|fully visible).{0,120}(?:focus|selected item|active (?:option|item|element)|slider)',s,re.I))
   if terms:rows.append(dict(repo=repo,url=x['url'],path=str(p.relative_to(root)),line=i,sha=key,hits=len(terms),at=terms[0].start()))
print(count,len(seen),len(rows),collections.Counter(r['repo'] for r in rows))
Path('sources.json').write_text(json.dumps(rows,indent=2))
for j,r in enumerate(rows):
 print(j,r['repo'],r['url'].split('/')[-1],r['hits'])
