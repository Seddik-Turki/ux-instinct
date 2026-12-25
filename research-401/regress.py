import sys,json
from pathlib import Path
sys.path.insert(0,str(Path('../research-383').resolve()))
from cases import load
a,b=[load(Path(p+'/route.py')) for p in ['../research-400/fix','release/package']]
rows=[]
for f in Path('..').glob('research-*/brief.txt'):
 if not f.parent.name[9:].isdigit() or int(f.parent.name[9:])>400:continue
 q=f.read_text(encoding='utf-8-sig').strip()
 x,y=[m.guidance(q,True) for m in (a,b)]
 if f.parent.name=='research-400':
  assert x==Path('../research-400/revised.txt').read_text().strip()
  assert 'shared draft revision ID' in y
  Path('cue.txt').write_text(y)
 rows.append([f.parent.name,len(x),len(y),x==y])
 assert len(y)<=1450
print(len(rows),[r for r in rows if not r[-1]])
Path('diff.json').write_text(json.dumps(rows))

