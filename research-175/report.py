from pathlib import Path
import json,zipfile,csv
read=lambda p:json.loads(Path(p).read_text())
rows=[]
for mode in ['tap','hold']:
 for arm in ['control','prior','nudge']:
  for p in sorted(Path().glob('*-'+arm+'.'+mode+'.json')):
   r=read(p)
   assert not r['errors'] and not r.get('issue')
   rows.append(dict(app=p.name.split('.')[0],mode=mode,arm=arm,**{k:r[k] for k in ['movement','title','scene','redo','pass']}))
assert len(rows)==24
with open('results.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
assert len(read('sequence.json'))==512
live=read('liveReview.json')+read('liveRevision.json')
assert len(live)==32 and all(not r.get('issue') for r in live)
assert all(r['right'] for r in read('soloReview.json'))
Path('README.md').write_text("""# Bayline · Title and movement

[Blind comparison](http://127.0.0.1:48731/175/Review) · [Earlier vs later](http://127.0.0.1:48731/175/Revision)

Append Fine to the layout title. Select the kiln and move Right. Undo in the title first, then on the kiln. Redo in the same order. The title should revert without moving the kiln, and the kiln should return to its exact start on a single Undo.

| Test | Without | 2.17.16 | 2.17.18 |
|---|---:|---:|---:|
| Title Undo leaves movement intact | 4/4 | 4/4 | 4/4 |
| Full cycle after tap | 0/4 | 4/4 | 4/4 |
| Full cycle after five keydowns | 0/4 | 0/4 | 4/4 |

All apps isolated the title Undo. The difference is in movement history. The earlier version required multiple Undo actions for a hold. These are exploratory Edge tests of 12 frozen apps from one older 3D prompt in study 117. They do not measure the current candidate.

The two galleries matched 512 recorded rows and passed disposable vote checks. We tested live movement on 32 panels at 390 and 1280 px. Two side-by-side panels missed movement during the first automated attempt. Both worked in Solo with 250 ms between selection and movement. This retest changes width and timing, so the cause remains unresolved. Use Solo if either side is difficult to operate.

Reproduce using title.py, build.py and compare.py with the neighboring research folders and local hub. The archive contains both pages with embedded apps.
""",encoding='utf8')
with zipfile.ZipFile('Bayline-175.zip','w',8) as z:
 for p in Path().iterdir():
  if p.is_file() and p.suffix!='.zip':z.write(p)
assert not zipfile.ZipFile('Bayline-175.zip').testzip()
