from publishing import *
from hashlib import sha256
rows=[]
old,new=map(load,[380,383])
for f in sorted(Path('..').glob('research-*/brief.txt')):
 if not f.parent.name[9:].isdigit():continue
 n=int(f.parent.name[9:])
 if n>382:continue
 q=f.read_text(encoding='utf-8-sig').strip()
 a,b=[m.guidance(q,True) for m in [old,new]]
 rows.append(dict(study=n,source=sha256(q.encode()).hexdigest(),same=a==b,old=len(a),new=len(b),ok=len(b)<=1450))
print(len(rows),[r['study'] for r in rows if not r['same']],[r['study'] for r in rows if not r['ok']])
Path('expanded-history.json').write_text(json.dumps(rows,indent=2))


