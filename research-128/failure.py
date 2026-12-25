from pathlib import Path
def update(n,x,y):
 p=Path(n+'.py')
 s=p.read_text(encoding='utf8')
 assert x in s
 p.write_text(s.replace(x,y),encoding='utf8')
for n in ['probe','movement','rapid','twotabs']:update(n,' for name in cfg:'," for name in cfg:\n  if cfg[name].get('startupError'):continue")
update('samples','def samples(f):',"""def samples(f):
 if read(f.with_suffix('.dom'))['1280']['errors'] and f.stem=='show1-sol-nudge':
  return {key:[['Startup error','Unavailable']]*4 for key in ['keyboard','native','tabs','recipe','queue','arrows']}""")
update('report',' for label,test in tests.items():',""" if cfg[f.stem].get('startupError'):
  row['editor']='startup failure'
  for label in tests:row[label]=0 if label=='Combined behavior' else ''
  rows.append(row)
  continue
 for label,test in tests.items():""")
update('live',' r=dict(name=name,width=w)',""" r=dict(name=name,width=w)
 if cfg[name].get('startupError'):
  r['startupError']=True
  return r""")
update('live_send','  r=dict(name=name)',"""  r=dict(name=name)
  if cfg[name].get('startupError'):
   rows.append(dict(name=name,startupError=True))
   p.close()
   continue""")
update('compare','Try Up and Down on the quantity.', 'A startup error is a failed original build. Try Up and Down on the quantity.')
update('compare','Use the recorded tests to check undo and recovery.', 'Use the recorded tests to check undo and recovery.')
update('report','Modal-only editors are excluded','The startup failure counts against combined success and is excluded from individual behavior rates. Modal-only editors are excluded')
import json
p=Path('selectors.json')
cfg=json.loads(p.read_text())
cfg['show1-sol-nudge']={'startupError':True}
p.write_text(json.dumps(cfg,indent=2))
