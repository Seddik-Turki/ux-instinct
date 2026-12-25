import sys
sys.path.append('../research-181')
from samples import *
import zipfile
rows=[]
for f in sorted(out.glob('show*.html')):
 samples(f)
 row=dict(app=f.stem,arm=f.stem.split('-')[-1])
 for mode in ['key','escape','blur']:
  r=read(Path(f.stem+'.'+mode))
  if mode!='key':
   assert r['picked']
   row[mode+'Eligible']=int(r['eligible'])
  if mode!='escape':assert r['blur']
  row[mode]=int(r['pass'])
 rows.append(row)
assert len(rows)==12
with open('results.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0])
 w.writeheader()
 w.writerows(rows)
table=['| Interaction | Without | 2.17.35 | 2.17.37 |','|---|---:|---:|---:|']
for key,label in [('key','Focus loss during a held key, tap and undo twice then redo twice'),('escapeEligible','Hold and undo to the original position'),('escape','Undo, drag, Escape, redo then undo'),('blur','Undo, drag, focus loss, redo then undo')]:
 table.append('| '+label+' | '+' | '.join(str(sum(r[key] for r in rows if r['arm']==a))+'/4' for a in ['control','prior','nudge'])+' |')
print(*table,sep='\n')
if 'partial' in sys.argv:sys.exit()
assert len(read(Path('sequence.json')))==768
for page in ['Review','Revision']:
 live=read(Path('live'+page+'.json'))
 assert len(live)==16 and all(x.get('match') for x in live)
Path('README.md').write_text("""# Limelight · Interrupted keyboard and pointer history

[Without vs revised](http://127.0.0.1:48731/188/Review) · [Earlier vs revised](http://127.0.0.1:48731/188/Revision)

Fresh offline Edge probes on the twelve existing apps from 181. Five keydowns represent one held Right. Change focus to an embedded blank frame, verify a trusted blur, release the key, return and tap Right once. Undo the tap, undo the hold and replay both. In separate cases undo the hold first and cancel a new mouse drag by Escape or blur. Check the original position, redo the keyboard move and undo it again.

"""+'\n'.join(table)+"""

If the first Undo fails, the app fails the sequence before we can measure preservation of redo. Do not interpret this as a separate cancellation defect. Measurements use visible prop coordinates. The browser focus change does not simulate OS suspension. Controls are historical, two per model. Replays represent standalone measurements. Live panels simulate storage. The two widths covered 768 replay rows and 32 live panel checks. Use probe.py with each arm name, prepare.py, compare.py, then the QA scripts and report.py with the adjacent study folders present.
""",encoding='utf8')
with zipfile.ZipFile('Limelight-188.zip','w',8) as z:
 for f in Path('.').iterdir():
  if f.is_file() and f.suffix!='.zip':z.write(f)
assert not zipfile.ZipFile('Limelight-188.zip').testzip()
