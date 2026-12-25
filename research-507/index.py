import json,gzip,re,hashlib,collections
from pathlib import Path
root=Path('../collection/raw')
def scan():
 for k in ['systemdocs','accesspractice','servicepractice','interactionhelp']:
  for p in sorted((root/k).rglob('*.gz')):
   for i,l in enumerate(gzip.open(p,'rb'),1):
    r=json.loads(l);url=r['url'];repo='/'.join(url.split('/')[3:5])
    if repo not in ['uswds/uswds-site','w3c/wai-aria-practices','UKHomeOffice/design-system','obsidianmd/obsidian-help','RocketChat/docs','playcanvas/developer-site','AdobeDocs/commerce-admin.en']:continue
    s=r.get('text') or ''
    yield dict(repo=repo,url=url,file=str(p.relative_to(root)),line=i,chars=len(s),digest=hashlib.sha256(s.encode()).hexdigest()),s
if __name__=='__main__':
 seen=set();rows=[];cnt=collections.Counter()
 for r,s in scan():
  row=r.copy();row['state']='short' if len(s)<350 else 'duplicate' if r['digest'] in seen else 'candidate'
  cnt[r['repo'],row['state']]+=1;seen.add(r['digest']);rows.append(row)
 print(cnt)
 Path('index.json').write_text(json.dumps(rows))
 s=Path('../research-504/Review.html').read_text(encoding='utf8')
 Path('shell.txt').write_text(s.split('const records=')[0]+s[s.index('const ballotKey='):],encoding='utf8')

