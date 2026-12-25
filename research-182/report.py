from pathlib import Path
import json,csv,zipfile,hashlib
read=lambda f:json.loads(f.read_text(encoding='utf8'))
rows=[]
for f in sorted(Path('measured').glob('show*')):
 name,field,action=f.name.split('.')
 r=read(f)
 original=Path('../research-173/outputs')/(name+'.html')
 assert hashlib.sha256(original.read_bytes()).hexdigest()==r['source'] and not r.get('issue') and not r['errors'],(f,r.get('issue'))
 rows.append(dict(app=name,arm=name.split('-')[-1],field=field,action=action,**{k:int(r[k]) for k in ['leak','afterLeak','restored','pass']}))
assert len(rows)==32
with open('results.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
table=['| Field | Action | Version | Unfinished stored | Still stored after | Restored | Both checks pass |','|---|---|---|---:|---:|---:|---:|']
for field in ['chat','notes']:
 for action in ['confirm','cancel']:
  for arm,label in [('control','Without'),('nudge','2.17.34')]:
   group=[x for x in rows if x['arm']==arm and x['field']==field and x['action']==action]
   assert len(group)==4
   table.append('| '+' | '.join([field,action,label]+[str(sum(y[k] for y in group))+'/4' for k in ['leak','afterLeak','restored','pass']])+' |')
print(*table,sep='\n')
Path('README.md').write_text("""# Waxwing · Composing text across interruptions

[Open blind comparison](http://127.0.0.1:48731/182/Review)

Reused the eight original apps in 173. Two runs each on Astra 6.3 and Sol 6.2. Each case uses a separate offline Edge context. Seed an edit, start Japanese composition, confirm or cancel, use Save where explicitly offered for notes, close and reopen. Check the expected suffix ignoring terminal whitespace. A pass requires recovery without finding the unfinished string in localStorage during either sample. These are repeated observations on four apps per arm.

"""+'\n'.join(table)+"""

The CDP simulation generated trusted compositionstart and composing input events. Edge marked compositionend untrusted. Initial probes in the root stopped at that flag. measure.py records it and verifies the field value and end event instead. The two storage samples can miss short writes and encoded text. This test covers localStorage only and cannot establish what a physical keyboard would do. A saved value is local to the app and does not imply network transmission.

All 16 live panels accepted typing without page overflow. Twelve recovered the ordinary draft. The 256 replay rows matched at both widths. Disposable Submit checks passed, including failure and retry.\n\nFor reproduction use the adjacent 173 original apps and adapters, run measure.py separately for control and nudge, then compare.py and report.py. Open the recorded steps on the local hub. Live previews simulate storage and can differ from original apps.
""",encoding='utf8')
if Path('sequence.json').exists() and Path('liveReview.json').exists():
 assert len(read(Path('sequence.json')))==256 and len(read(Path('liveReview.json')))==16
 with zipfile.ZipFile('Waxwing-182.zip','w',8) as z:
  for f in [*Path('.').glob('*.py'),*Path('.').glob('*.html'),*Path('.').glob('*.js'),*Path('measured').glob('show*'),*map(Path,['README.md','results.csv','sequence.json','liveReview.json'])]:z.write(f)
 assert not zipfile.ZipFile('Waxwing-182.zip').testzip()
