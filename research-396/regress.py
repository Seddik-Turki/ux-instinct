from pathlib import Path
import json,sys,hashlib,csv
sys.path.insert(0,str(Path('../research-383').resolve()))
from cases import load,cases
base=Path('../research-383')
old=load(Path('../research-392/fix/route.py'))
new=load(Path('candidate/route.py'))
rows=[]
for f in sorted(Path('..').glob('research-*/brief.txt')):
 if not f.parent.name[9:].isdigit():continue
 n=int(f.parent.name[9:])
 if n>392:continue
 q=f.read_text(encoding='utf-8-sig').strip()
 a,b=[m.guidance(q,True) for m in [old,new]]
 rows.append(dict(study=n,source=hashlib.sha256(q.encode()).hexdigest(),same=a==b,old=len(a),new=len(b),ok=len(b)<=1450))
print(len(rows),[r['study'] for r in rows if not r['same']],[r['study'] for r in rows if not r['ok']])
Path('history.json').write_text(json.dumps(rows,indent=2))
tests=[(want,q) for _,want,q in cases()]
s=(base/'transfer.py').read_text()
exec(s[s.index('prompts='):s.index('for name in')])
tests.extend((want,'Create a 3D workshop. '+q) for want,q in prompts)
tests.extend((row['expected']=='True','Build a 3D workshop. '+row['prompt']) for row in csv.DictReader((base/'challenge.csv').open(encoding='utf8')))
print(len(tests),[q for want,q in tests if ('signed angle' in new.guidance(q,True))!=want])


