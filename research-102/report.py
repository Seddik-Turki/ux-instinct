import json,csv,zipfile
from pathlib import Path
rows=[]
for f in sorted(Path('outputs').glob('*.multi')):
 r=json.loads(f.read_text())
 assert r['valid'] and not r['errors'] and sum(t[0]=='pointerup' for t in r['trace'])==2
 rows.append(dict(app=f.stem,**{k:r[k] for k in ['stable','owner','undo','redo']}))
assert len(rows)==12
with open('results.csv','w',newline='') as fp:
 w=csv.DictWriter(fp,fieldnames=rows[0])
 w.writeheader()
 w.writerows(rows)
with zipfile.ZipFile('Two-finger-102.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in ['README.md','results.csv','multi.py','report.py',*Path('outputs').glob('*.multi')]:z.write(f)
 for name in ['Review.html','Revision.html','brief.txt','revised.txt']:z.write(Path('../research-98',name),name)
with zipfile.ZipFile('Two-finger-102.zip') as z:assert not z.testzip()
print(rows)
