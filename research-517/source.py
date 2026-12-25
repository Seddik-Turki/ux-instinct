from pathlib import Path
import json,hashlib
sha=lambda b:hashlib.sha256(b).hexdigest()
sizes=[(1280,860),(390,844),(680,360)]
def source():
 groups=[]
 for n,name,task in [(475,'Folio','Adjust a cabinet door, edit the brief and send a message. Try Undo in each area.'),(495,'Switchboard','Write a draft, switch rooms, return and send it. Try Link tab to see the same room in a second view.')]:
  d=Path('../research-'+str(n))
  raw=(d/'Review.html').read_bytes()
  assert sha(raw)==json.loads((d/'verified.json').read_text())['Review']['sha']
  rows=json.JSONDecoder().raw_decode(raw.decode('utf8').split('const records=',1)[1])[0]
  assert len(rows)==4 and sorted(r['model'] for r in rows)==['gpt-6.2-sol']*2+['gpt-6.3-astra']*2
  for i,r in enumerate(rows):
   r.update(label=name+' · '+str(i+1),task=task,id='first517-'+r['id'],samples=[{},{}],tests=[{},{}])
   for a in r['apps']:assert 'snapshot-63' in a and a.count('__SAVED__')==1
  groups.append(rows)
 return [groups[j][(i+j)%4] for i in range(4) for j in [0,1]]
