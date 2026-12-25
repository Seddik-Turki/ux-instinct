from samples import *
import zipfile
rows=[]
for f in sorted(out.glob('stage*.html')):
 matches(f)
 samples(f)
 for mode in ['escape','blur','commit','hold']:
  r=read(Path(f.stem+'.'+mode+'.json'))
  assert r['picked'] and (mode!='blur' or True in r['blur'])
  rows.append(dict(app=f.stem,arm=f.stem.split('-')[-1],mode=mode,ready=r['ready'],rolled=r['rolled'],passed=r['pass']))
with open('results.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
assert len(rows)==48 and len(read(Path('sequence.json')))==1024
live=[r for p in ['Review','Revision'] for r in read(Path('historyLive'+p+'.json'))]
assert len(live)==16
print([(x.get('app'),x.get('issue'),x.get('picked')) for x in live if not x.get('picked') or not x.get('right')])
for mode in ['escape','blur','commit','hold']:
 print(mode,[(arm,*(sum(r[k] for r in rows if r['arm']==arm and r['mode']==mode) for k in ['ready','rolled','passed'])) for arm in ['control','prior','nudge']])
if Path('README.md').exists():
 with zipfile.ZipFile('Bayline-164.zip','w',8) as z:
  for f in Path('.').iterdir():
   if f.is_file() and f.suffix!='.zip':z.write(f)
 assert not zipfile.ZipFile('Bayline-164.zip').testzip()
