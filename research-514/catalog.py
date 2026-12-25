import json,gzip,collections,urllib.parse
from pathlib import Path
counts=collections.Counter()
for k in ['systemdocs','accesspractice','servicepractice','interactionhelp']:
 for p in sorted((Path('../collection/raw')/k).rglob('*.gz')):
  for l in gzip.open(p,'rb'):
   u=urllib.parse.urlsplit(json.loads(l)['url'])
   if u.hostname=='github.com':counts['/'.join(u.path.split('/')[1:3])]+=1
print(len(counts),counts.most_common(45))
