from pathlib import Path
import gzip,collections,hashlib,json,re
from urllib.parse import urlsplit
root=Path('../collection/raw');counts=collections.Counter()
seen=set();rows=[];total=0
for k in 'govpractice govmanualpages govarchive govmanuals systemdocs servicepractice accesspractice interactionhelp componentguides spatialdocs productguides'.split():
 for f in sorted((root/k).rglob('*.gz')):
  for i,raw in enumerate(gzip.open(f,'rb'),1):
   x=json.loads(raw);total+=1
   u=urlsplit(x.get('url') or '');owner=u.hostname or ''
   if owner=='github.com':
    owner=u.path.split('/')[1]
    if owner.lower() not in ['w3c','uswds','microsoft','mozilla','nhsuk','alphagov','govau','adobedocs','mdn','carbon-design-system','google','canada-ca','digitalgovnz','scottishgovernment','gds','accessibleweb','microsoftedge','hmrc','ministryofjustice','dfedigital']:continue
   elif not owner.endswith(('.gov','.gov.au','.gov.uk','.govt.nz','.gc.ca','.gov.scot','.nhs.uk','.w3.org')):continue
   s=x.get('text') or '';d=hashlib.sha256(s.encode()).hexdigest()
   if d in seen or len(s)<180:continue
   seen.add(d);counts[owner]+=1
   hits=list(re.finditer(r"(?:tabs?|navigation|toolbar|actions?|header|controls?).{0,85}(?:wrap|narrow|mobile|overflow|scroll horizontally|smaller screen|small screen)|(?:wrap|narrow|mobile|overflow|scroll horizontally|smaller screen|small screen).{0,85}(?:tabs?|navigation|toolbar|actions?|header|controls?)",s,re.I))
   if hits:rows.append(dict(path=str(f.relative_to(root)),line=i,sha=d,owner=owner,url=x['url'],at=hits[0].start(),terms=sorted(set(h[0].lower() for h in hits)),n=len(hits)))
print(total,len(seen),len(rows),counts.most_common(12))
rows.sort(key=lambda r:-r['n'])
Path('sources.json').write_text(json.dumps(rows,indent=2))
for i,x in enumerate(rows[:40]):print(i,x['owner'],x['url'].split('/')[-1][:60],x['n'],' '.join(x['terms'])[:75])

