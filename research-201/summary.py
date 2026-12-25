from branch import *
import csv
rows=[]
for f in sorted(out.glob('show*.html')):
 for mode in modes:
  d=read(base/(f.stem+'.'+mode))
  assert not d.get('issue') and not d['errors'] and matches(f)['output']==d['source']
  assert mode=='idle' or change(d['undo'],d['preview'],1)
  assert d['verified'] and (mode!='capture' or d['captured'])
  rows.append(dict(build=f.stem,arm=f.stem.split('-')[-1],mode=mode,ready=d['ready'],passed=d['pass'],persist=d['saved'] and d['pass'],restored=d['opened']==d['again']))
assert len(rows)==40 and len(read(base/'sequence.json'))==1952
panels=read(base/'liveReview.json')
assert len(panels)==16 and all(d['match'] for d in panels)
with open('results.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0])
 w.writeheader()
 w.writerows(rows)
for mode in modes:
 print(mode,[sum(t['passed'] for t in rows if t['mode']==mode and t['arm']==arm) for arm in ['control','nudge']])
