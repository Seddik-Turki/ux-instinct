from pathlib import Path
import gzip,json,hashlib,re,collections
from urllib.parse import urlsplit
root=Path('../collection/raw')
seen=set();rows=[];sources=collections.Counter();total=0
for k in ['systemdocs','accesspractice','servicepractice','interactionhelp','componentguides']:
 for p in sorted((root/k).rglob('*.gz')):
  for i,line in enumerate(gzip.open(p,'rb'),1):
   x=json.loads(line);u=urlsplit(x.get('url',''));total+=1
   if u.hostname!='github.com':continue
   repo='/'.join(u.path.split('/')[1:3])
   s=x.get('text','') or ''
   if not re.search(r'text\s*area|multiline|multi-line|caret|insertion point',s,re.I):continue
   if not re.search(r'resiz|scroll|expan|reflow|auto.?grow|viewport',s,re.I):continue
   key=hashlib.sha256(s.encode()).hexdigest()
   if key in seen:continue
   seen.add(key);sources[repo]+=1
   rows.append(dict(repo=repo,url=x['url'],path=str(p.relative_to(root)),line=i,digest=key))
print(total,len(rows),sources.most_common(20))
Path('archive.json').write_text(json.dumps(rows,indent=1))
for j,x in enumerate(rows):
 if re.search(r'text.?area|multiline|text.?field|text.?input|reflow',x['url'],re.I):print(j,x['url'])
