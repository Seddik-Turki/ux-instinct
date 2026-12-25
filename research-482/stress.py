from cases_loader import *
from itertools import combinations
import json
brief=Path('../research-414/brief.txt').read_text().strip()
extras=['Offline outbox and queued messages.', 'Threaded replies.', 'File attachments.']
def measure(module):
 rows=[]
 for size in range(4):
  for subset in combinations(range(3),size):
   q=brief.replace('Invent',' '.join(extras[i] for i in subset)+' Invent')
   s=module.guidance(q,True)
   tokens=['Restore text editions','Arrow keys','Escape','Send once']+[['durable','reply IDs','file picker'][i] for i in subset]
   if module.__file__.endswith('route.py') and 'research-468' in module.__file__:tokens+=['Clear sent draft on same rev','Test tab content','Keep later edits']
   rows.append(dict(extra=subset,count=len(s),missing=[t for t in tokens if t not in s]))
 return rows
if __name__=='__main__':
 for name,folder in [('before','../research-477/release/package'),('after','candidate')]:
  p=Path(folder)/'route.py'
  if not p.exists():continue
  rows=measure(load(p))
  print(name,[(r['extra'],r['count'],r['missing']) for r in rows])
  Path(name+'.json').write_text(json.dumps(rows,indent=2))













