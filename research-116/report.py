import json,zipfile,csv
from pathlib import Path
rows=[]
for f in sorted(Path('.').glob('*.check')):
 study,k,model,arm=f.stem.split('-')
 d=json.loads(f.read_text())
 v=json.loads(f.with_suffix('.direction').read_text())
 assert not any(x.get('errors') or x.get('issue') for x in [v,d])
 rows.append(dict(study=study,model=model,run=k[-1],arm=arm,repeat=d['held'],fullUndo=d['whole'],partialUndo=d['lastOnly'],redo=d['redo'],distinctTaps=d['taps'],direction=all(v[x+'OK'] for x in ['Up','Down','Left','Right']),roundtrip=v['returned'],upDrift=v['UpDrift'],rightDrift=v['RightDrift']))
assert len(rows)==16
with open('keyboard.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0])
 w.writeheader()
 w.writerows(rows)
body=['# Keyboard movement follow-up','', 'These are exploratory probes of the unmodified Soundcheck 2.17.15 and Bayline 2.17.16 comparisons. The 2.17.18 candidate adds a held-key rule in response. The candidate has passed routing and packaging checks only. These figures do not measure how models implement the new rule.','','| Study | Arm | Hold moves | Whole undo | Partial undo | Two taps undo separately | Direction | Return |','|---|---|---|---|---|---|---|---|']
for study in ['113','114']:
 for arm in ['control','nudge']:
  items=[r for r in rows if r['study']==study and r['arm']==arm]
  assert len(items)==4
  body.append('| '+study+' | '+arm+' | '+' | '.join(str(sum(bool(x[k]) for x in items))+'/4' for k in ['repeat','fullUndo','partialUndo','distinctTaps','direction','roundtrip'])+' |')
print(*body[5:],sep='\n')
body+=['','Control is the baseline. Nudge is the skill. After list selection, repeat Right six times without releasing, then release, undo once, redo once and try two separate Left taps. A whole undo returns the object to its starting coordinates. Partial undo changes its coordinates without returning it to the start. The perspective test uses four taps per direction. Movement is measured by the median blue pixel in the canvas, a proxy for the object center. Direction requires movement of the selected item only and more than one pixel along each intended axis. Drift is perpendicular pixel movement divided by movement along the intended axis. It can be affected by camera angle, lighting and occlusion.','', 'The scripts use the sibling studies in the original workspace. No generated apps, live settings or submissions were changed.']
Path('README.md').write_text('\n'.join(body),encoding='utf8')
with zipfile.ZipFile('Keyboard-116.zip','w',8) as z:
 for f in Path('.').glob('*'):
  if f.is_file() and f.name!='Keyboard-116.zip':z.write(f)
assert not zipfile.ZipFile('Keyboard-116.zip').testzip()

