from samples import *
import zipfile
table=['| Behavior | Without | 2.17.18 |','|---|---:|---:|']
for mode in ['plain','right','undo','escape']:
 groups=[]
 for arm in ['control','nudge']:
  rows=[]
  for f in sorted(out.glob('stage*-'+arm+'.html')):
   samples(f)
   r=read(Path(f.stem+'.'+mode+'.json'))
   plain=read(Path(f.stem+'.plain.json'))
   r['same']=r['owner'] and r['drop']==plain['drop']
   r['full']=r['same'] and r['history']
   rows.append(r)
  assert len(rows)==4
  groups.append(rows)
 for label,k in ([('Restored and stayed cancelled','cancelled')] if mode=='escape' else [('Uninterrupted path and endpoint','same'),('Plus Undo and Redo','full'),('Clean cancellation','cancelled')]):
  table.append('| '+mode.title()+' · '+label+' | '+' | '.join(str(sum(r[k] for r in g))+'/4' for g in groups)+' |')
print(*table,sep='\n')
if 'partial' in sys.argv:sys.exit()
assert len(read(Path('sequence.json')))==448
live=read(Path('liveReview.json'))
assert len(live)==16 and all(not r.get('issue') for r in live)
Path('README.md').write_text("""# Bayline · Keyboard input during a drag

[Blind comparison](http://127.0.0.1:48731/136/Review). Pick a design first. Expand the task to replay measured coordinates and try dragging. Submit saves votes locally.

A new test of the original eight builds from 117, two per condition on Astra 6.3 and Sol 6.2. The assisted group used 2.17.18. These results do not measure the latest candidate.

"""+'\n'.join(table)+"""

Each trial starts with empty history. Drag the kiln, press a key with the button held, keep dragging, release, undo once and redo once. Compare the displayed coordinates of every object with the same drag without a key. A clean cancellation restores all objects and leaves no trace after Redo. During a drag, Ctrl+Z may reasonably cancel or be ignored. Both outcomes are listed. A clean cancellation is expected for Escape.

"""+get(Path('notes.md'))+f"""

Verified 448 replay rows at two widths. The separate live arrow check moved the kiln in {sum(r['right'] for r in live)}/16 panels. The preview has additional interruption controls. The measurements used the original apps. Scripts depend on adjacent studies. No ballots included.
""",encoding='utf8')
with zipfile.ZipFile('Keys-136.zip','w',8) as z:
 for p in Path('.').iterdir():
  if p.is_file() and p.suffix in ['.py','.json','.md','.js','.html','.png']:z.write(p)
 for p in Path('.').glob('stage*.plain.json'):
  f=out/(p.name.split('.')[0]+'.html')
  assert sha(f.read_bytes())==read(p)['sha']
  z.write(f,'original/'+f.name)
assert not zipfile.ZipFile('Keys-136.zip').testzip()
