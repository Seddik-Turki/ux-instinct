from samples import *
import zipfile
modes=['End','Cancel','touchEnd','touchCancel']
pairs=[('End','Mouse with a second touch'),('Cancel','Mouse with touch cancelled'),('touchEnd','Two fingers released'),('touchCancel','Both touches cancelled')]
table=['| Test | Without | With |','|---|---:|---:|']
for mode,label in pairs:
 rows=[]
 for arm in ['control','nudge']:
  rr=[read(f) for f in Path('.').glob('stage*-'+arm+'.'+mode+'.json')]
  assert len(rr)==4 and all(r['valid'] and not r['errors'] for r in rr)
  rows.append(rr)
 for field,title in [('ignored','Second pointer leaves object still'),('owner','Continued drag and correct final pose'),('history','Final pose plus Undo and Redo')]:
  if mode=='touchCancel' and field=='history':continue
  table.append('| '+label+' · '+title+' | '+' | '.join(str(sum(r[field] for r in rr))+'/4' for rr in rows)+' |')
assert len(read(Path('sequence.json')))==448
live=read(Path('liveReview.json'))
assert len(live)==16 and all(not r.get('issue') for r in live)
print(*table,sep='\n')
Path('README.md').write_text("""# Bayline · Competing pointers

[Open the blind review](http://127.0.0.1:48731/133/Review). Rate design first. Step through recorded kiln coordinates for two fingers or a mouse plus a touch. The live app supports direct interaction. Submit stores votes on the local machine.

This experiment uses the original study 117 builds. Two runs per model and condition with 2.17.18. These are new interactions on old apps. The measurements do not test the new Inkroom wording.

"""+'\n'.join(table)+"""

Edge received browser-generated touch and mouse events on the canvas. The first pointer dragged the blue kiln, the second touched the moving object and moved independently, then the first continued. The mixed tests end or cancel only the touch before the mouse releases. The two-touch tests release or cancel both together. Final pose requires the other equipment to stay still. Undo and Redo check the entire set of displayed coordinates. A cancelled two-touch drag is scored by restoration, since there was no prior edit to undo. This tests browser input emulation, not hardware-specific palm rejection.

Checked 448 replay rows across two widths. The live keyboard smoke test moved the kiln in """+str(sum(r['right'] for r in live))+""" of 16 panels. This check is separate from the recorded pointer evidence. Gallery controls also permit independent interruption experiments. Code uses adjacent studies in the original workspace. No votes included.
""",encoding='utf8')
with zipfile.ZipFile('Pointers-133.zip','w',8) as z:
 for p in Path('.').iterdir():
  if p.is_file() and p.suffix in ['.py','.json','.md','.js','.html','.png']:z.write(p)
 for p in Path('.').glob('stage*.End.json'):
  f=out/(p.name.split('.')[0]+'.html')
  assert sha(f.read_bytes())==read(p)['sha']
  z.write(f,'original/'+f.name)
assert not zipfile.ZipFile('Pointers-133.zip').testzip()
