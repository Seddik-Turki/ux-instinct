from pathlib import Path
import json
for prefix in ['','second-','third-']:
 raw,fix=[json.loads(Path(prefix+k+'.json').read_text()) for k in ['raw','fix']]
 assert raw['source']==raw['output']==fix['source']
 assert len(raw['tests'])==len(fix['tests'])==5
 before=[];after=[]
 for a,b in zip(raw['tests'],fix['tests']):
  assert a['points']==b['points'] and not a['errors'] and not b['errors']
  u,v=a['angles'],b['angles']
  assert u['start']==v['start']==v['back']==v['drop']
  assert u['away']==v['away']
  assert all(z[1:]==u['start'][1:] for z in [*u.values(),*v.values()])
  before.append(abs(u['drop'][0]-u['start'][0]))
  after.append(abs(v['drop'][0]-v['start'][0]))
 print(prefix or 'first-',before,after)
