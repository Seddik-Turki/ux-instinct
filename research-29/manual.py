from pathlib import Path
import json,re,hashlib,gzip
root=Path(__file__).resolve().parent
index=json.loads((root.parent/'research-28/language/guide-index.local.json').read_text(encoding='utf8'))
def extract(n):
 x=index[n]
 with gzip.open(root.parent/'collection/raw'/x['family']/x['file']) as f:
  line=next(line for j,line in enumerate(f) if j==x['row'])
 assert hashlib.sha256(line).hexdigest()==x['digest']
 r=json.loads(line)
 assert r['url']==x['url']
 return re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',r['text']))
if __name__=='__main__':
 for n in [18,27,31,32,34,68,173,177,201,215,223]:
  s=extract(n)
  print(n,[x[:145] for x in re.findall(r'[^.!?]{0,32}(?:undo|redo|offline|failed|retry|draft|unsent|hidden|visible|instance|selectable|hover|history|enter key)[^.!?]{0,112}',s,re.I) if 'author' not in x.lower()][:2])

