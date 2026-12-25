from pathlib import Path
import json,zipfile
def read(f):return json.loads(Path(f).read_text())
rows=[read(p) for p in Path('.').glob('stage*.json')]
assert len(rows)==20 and all(not r['errors'] and not r.get('issue') for r in rows)
assert sum(r.get('pass',False) for r in rows)==16
assert all(not r['eligible'] for r in rows if 'control' in r['model'])
assert len(read('sequence.json'))==448
live=read('liveReview.json')
assert len(live)==16 and all(not r.get('issue') for r in live)
print('Right, undo, horizontal scroll',*[sum(bool(r.get(k)) for r in live) for k in ['right','undo','scroll']])
Path('README.md').write_text("""# Bayline · Drag cancellation after Undo

[Blind review](http://127.0.0.1:48731/127/Review). Choose a design first. Expand the task for the seven-step coordinate replays. Submit stores your choices locally.

This is a new experiment on the eight original no-skill and 2.17.18 builds in study 117. Two runs each on Astra 6.3 and Sol 6.2. No new generations. The older builds do not measure current model performance or the latest candidate.

Select the kiln, tap Right, undo, then drag. In independent runs cancel with Escape, release real pointer capture, dispatch a simulated window blur, or drop normally. After cancellation Redo must restore the keyboard move. After a drop it must leave the new position alone. In both cases the next Undo must restore all starting coordinates. The probe verifies only the kiln moved and compares displayed coordinates, not internal precision.

All four skill builds passed each branch. All four controls failed the common prerequisite of undoing Right. The harness stops there. Dashes are untested states. The other three modes reuse the same failed prefix for controls. Sixteen branch successes represent four apps.

Checked all 448 replay rows at 390 and 1280 pixels. Live arrow movement occurred in %d of 16 panels. This live check uses held keys, separately from the recorded trials. One desktop control missed the held Right in the initial run. All six fresh trials for that pair passed movement with focus on the list entry on both sides. The first miss remains unexplained. The live preview includes an interruption listener and isolated memory storage. Tests run against original app HTML. Scripts use the adjacent workspace. No votes or account data included.
"""%sum(r.get('right',False) for r in live),encoding='utf8')
with zipfile.ZipFile('Bayline-127.zip','w',8) as z:
 for f in Path('.').iterdir():
  if f.is_file() and f.suffix in ['.md','.html','.js','.json','.py','.png']:z.write(f)
 for r in rows:
  if r['mode']=='escape':
   f=Path('../research-117/outputs')/(r['model']+'.html')
   z.write(f,'original/'+f.name)
assert not zipfile.ZipFile('Bayline-127.zip').testzip()

