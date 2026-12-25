from pathlib import Path
import gzip,hashlib,json,re,collections
from urllib.parse import urlsplit
root=Path('../collection/raw')
seen=set();rows=[];counts=collections.Counter()
for k in ['systemdocs','accesspractice','servicepractice','interactionhelp']:
 for p in sorted((root/k).rglob('*.gz')):
  for i,line in enumerate(gzip.open(p,'rb'),1):
   x=json.loads(line);u=urlsplit(x['url']);repo='/'.join(u.path.split('/')[1:3])
   if u.hostname!='github.com' or repo not in ['ONLYOFFICE/web-apps','PrestaShop/user-documentation-v8-en','PrestaShop/user-documentation-en','AdobeDocs/commerce-admin.en','shopware/docs']:continue
   counts[repo]+=1
   s=x.get('text','');key=hashlib.sha256(s.encode()).hexdigest()
   if len(s)<350 or key in seen:continue
   seen.add(key)
   m=list(re.finditer(r'unsaved|automatically sav|auto.?save|save as draft|save and (?:stay|continue|close)|save changes|version history|discard (?:the |your )?changes|save and preview|save a copy|pending changes',s,re.I))
   if not m:continue
   rows.append(dict(repo=repo,url=x['url'],path=str(p.relative_to(root)),line=i,digest=key,hits=len(m)))
print(sum(counts.values()),len(seen),len(rows),collections.Counter(x['repo'] for x in rows))
Path('archive.json').write_text(json.dumps(rows,indent=1))
for j,x in enumerate(rows):
 if x['hits']>=2:print(j,x['url'].split('/')[-1],x['hits'])
