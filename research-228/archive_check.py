from cases import load,Path,json
import hashlib
old,new=map(load,[225,228])
rows=[]
for n in range(1,228):
 p=Path(f'../research-{n}/brief.txt')
 if not p.exists():continue
 q=p.read_text(encoding='utf8').strip()
 a,b=[r.guidance(q,True) or '' for r in [old,new]]
 rows.append(dict(study=n,briefHash=hashlib.sha256(q.encode()).hexdigest(),old=len(a),new=len(b),changed=a!=b,priorMixed='Scope undo and redo' in a,nowMixed='Scope undo and redo' in b))
 assert len(b)<=1450
print(len(rows),len(set(d['briefHash'] for d in rows)),[(d['study'],d['old'],d['new']) for d in rows if d['changed']])
Path('archive-check.json').write_text(json.dumps(rows,indent=2))
