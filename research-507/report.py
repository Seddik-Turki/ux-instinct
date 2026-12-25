from pathlib import Path
import collections,json,csv,hashlib,gzip
read=lambda p:json.loads(Path(p).read_text())
rows=read('index.json')
assert len(rows)==2270
for item in read('citations.json'):
 with gzip.open(Path('../collection/raw')/item['file'],'rb') as f:
  r=json.loads(next(line for i,line in enumerate(f,1) if i==item['line']))
  assert r['url']==item['url'] and hashlib.sha256(r['text'].encode()).hexdigest()==item['digest']
counts=collections.Counter((x['repo'],x['state']) for x in rows)
with open('coverage.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['Repository','Records','Short','Duplicate','Candidates','Reviewed references'])
 for repo in sorted(set(x['repo'] for x in rows)):
  w.writerow([repo,sum(x['repo']==repo for x in rows),counts[repo,'short'],counts[repo,'duplicate'],counts[repo,'candidate'],sum(x['repo']==repo for x in read('citations.json'))])
data=[read(f) for f in sorted(Path('checks').glob('*.json'))]
print(len(data),'opening views',sum('expanded' in x for x in data),'expanded drafts')
for d in data:
 if d.get('failed') or d['errors'] or not d.get('accepted',True):print('CHECK',d['app'],d['w'],d.get('failed'))
for s in ['488','497','504']:
 for assisted in (False,True):
  group=[x for x in data if x['study']==s and (not x['app'].endswith('control'))==assisted]
  for stage in ['open','expanded']:
   part=[x[stage] for x in group if stage in x]
   if part:print(s,assisted,stage,len(part),'flagged',sum(x['hits']>0 for x in part),'overflow',sum(x['overflow']>0 for x in part))
if len(data)==72:
 assert len({(x['study'],x['app'],x['w']) for x in data})==72
 assert all(not x['errors'] and x.get('accepted',True) and 'failed' not in x for x in data)
 assert sum('expanded' in x for x in data)==48
 with open('geometry.csv','w',newline='') as f:
  w=csv.writer(f);w.writerow(['Study','App','Width','State','Overlaps','Horizontal overflow','Text runs','Visible controls'])
  for x in data:
   for k in ['open','expanded']:
    if k in x:w.writerow([x['study'],x['app'],x['w'],k,*[x[k][v] for v in ['hits','overflow','labels','controls']]])

