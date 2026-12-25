from pathlib import Path
import json,csv
root=Path(__file__).resolve().parent
old=root.parent/'research-36'
def read(path):return json.loads(path.read_text(encoding='utf8'))
import sys
sys.path.insert(0,str(root.parent/'research-33'))
from metrics import checks,result
rows=[]
for name,m in [('escapement','sol')]:
 source,criteria=checks[name]
 path=name+'-'+m+'-skill-'+source+'.json'
 pair=[read(d/path) for d in [old,root]]
 for action,key,want in criteria:
  rows.append([name,action]+[result(d[str(w)],key,want) for w in [390,1280] for d in pair])
with (root/'comparison.csv').open('w',encoding='utf8',newline='') as f:
 writer=csv.writer(f)
 writer.writerow(['app','action','2.12.1 phone','2.12.2 phone','2.12.1 desktop','2.12.2 desktop'])
 writer.writerows(rows)
for row in rows:
 if len(set(row[2:]))>1:print(row)
