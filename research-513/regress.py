from cases_loader import *
import json
old=load(Path('../research-508/release/package/route.py'))
new=load(Path('release/package/route.py'))
rows=[]
for p in sorted(Path('..').glob('research-*/brief.txt')):
 if not p.parent.name[9:].isdigit() or int(p.parent.name[9:])>509:continue
 q=p.read_text(encoding='utf8').strip()
 a,b=[m.guidance(q,True) or '' for m in (old,new)]
 rows.append(dict(study=p.parent.name,changed=a!=b,before=len(a),after=len(b)))
print(len(rows),[r for r in rows if r['changed']],max(r['after'] for r in rows))
Path('regress.json').write_text(json.dumps(rows,indent=2))


















