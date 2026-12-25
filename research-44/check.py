import json,sys
from pathlib import Path
root=Path(__file__).resolve().parent
before=len(sys.argv)==1
base=root.parent/'research-42' if before else root
sys.path.insert(0,str(base/'release/package'))
import route
cases=json.loads((root/'cases.json').read_text(encoding='utf8'))
cases.append([json.loads((root.parent/'research-43/briefs.json').read_text(encoding='utf8'))['liner'],True,False])
rows=[]
for i,(q,review,complete) in enumerate(cases):
 ids,s=route.select(q)
 good=('reviewedits' in ids)==review and (complete is None or ('suggestions' in ids)==complete)
 if not good:print(i+1,ids)
 assert len(s)<=1450
 rows.append(dict(index=i+1,expected=[review,complete],actual=ids,passed=good,chars=len(s)))
(root/('before.json' if before else 'after.json')).write_text(json.dumps(rows,indent=2))
print(sum(r['passed'] for r in rows),len(rows),rows[-1])
