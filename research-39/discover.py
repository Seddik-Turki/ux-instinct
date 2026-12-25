"""Expand the pinned product manual index. Keep source references only."""
from pathlib import Path
import sys,re,json,gzip,hashlib,collections
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'research-28/language'))
import manuals
signal={
 'send':('enter|return','ctrl|cmd|send|line break|new line'),
 'restore':('draft|unsaved|work|snapshot|change|editing|version','recover|reopen|restore|crash|lost|overwrite|conflict|closed|discard'),
 'reply':('reply|thread|quote','original|link|context|navigate|jump'),
 'review':('accept|reject','change|correction|suggestion|edit|revision'),
 '3d':('select|zoom|orbit|pick','pivot|invisible|hidden|focus|depth|locked|behind|center|occluded|overlap')}
def pattern(a,b):
 return re.compile(r'\b(?:'+a+r').{0,48}\b(?:'+b+r')|\b(?:'+b+r').{0,48}\b(?:'+a+r')',re.I)
patterns={k:pattern(*v) for k,v in signal.items()}
def norm(s):return re.sub(r'\s+',' ',re.sub(r'<[^>]*>|[\x60*]',' ',s))
def records():
 for family in ('manualtext','interactionhelp'):
  for f in sorted((root.parent/'collection/raw'/family).glob('*.gz')):
   with gzip.open(f) as stream:
    for i,line in enumerate(stream):
     r=json.loads(line)
     repo=(r.get('repo') or r.get('repository') or '').removeprefix('https://github.com/')
     if repo not in manuals.patterns:continue
     path=r.get('path') or r.get('source_path') or ''
     if not re.search(r'\.(?:mdx?|rst|html?)$',path,re.I):continue
     if re.search(r'(?:^|/)(?:locales?|po|translations?|contributors|people|(?!en/)[a-z]{2}(?:-[a-zA-Z]{2})?)(?:/|$)',path,re.I):continue
     url=r.get('url','')
     if not url.startswith('https://github.com/'+repo+'/blob/'):continue
     yield dict(family=family,file=f.name,row=i,repo=repo,path=path,url=url,digest=hashlib.sha256(line).hexdigest()),norm(r.get('text') or '')
if __name__=='__main__':
 seen=set()
 hits=[]
 for entry,s in records():
  if entry['url'] in seen:continue
  seen.add(entry['url'])
  counts={k:sum(1 for _ in pat.finditer(s)) for k,pat in patterns.items()}
  if any(counts.values()):hits.append(dict(**entry,counts=counts))
 (root/'index.local.json').write_text(json.dumps(hits,indent=2))
 print(len(seen),len(hits),collections.Counter(h['repo'] for h in hits))
 for k in patterns:print(k,sum(e['counts'][k]>0 for e in hits))
