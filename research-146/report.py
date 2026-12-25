from samples import *
import zipfile
table=['| After focus changes | Without | With 2.17.18 |','|---|---:|---:|']
for mode,label,prop in [('frame','Drag cancelled and stayed cancelled','cancelled'),('key','No additional movement on key repeat','stable')]:
 row=[]
 for arm in ['control','nudge']:
  group=[]
  for f in out.glob('stage*-'+arm+'.html'):
   samples(f)
   d=read(Path(f.stem+'.'+mode+'.json'))
   assert all(any(v[0]==k and v[1] for v in d['trace']) for k in ['focus','blur'])
   group.append(d[prop])
  assert len(group)==4
  row.append(str(sum(group))+'/4')
 table.append('| '+label+' | '+' | '.join(row)+' |')
assert len(read(Path('sequence.json')))==192
live=read(Path('focusLiveReview.json'))
assert len(live)==8 and all(r['status']=='Focus changed and returned' and r['right'] and r['undo']==r['app'].endswith('nudge') for r in live)
arrows=read(Path('liveReview.json'))
assert len(arrows)==16
Path('README.md').write_text("""# Bayline · Focus interruption

[Blind review](http://127.0.0.1:48731/146/Review). Open the task, select Interrupt drag, move the blue kiln and keep holding as focus returns. Drag a bit more and release. Re-arm the test for each attempt. The keyboard recording follows a separate trial.

"""+'\n'.join(table)+"""

Two Astra 6.3 and two Sol 6.2 runs per arm from study 117. New interactions on old files, not a test of the latest release. The mouse case expects an unfinished drag to be cancelled. The keyboard case keeps the first three Right steps and checks for unintended additional steps after returning, clicking the same kiln and receiving two repeat keydowns before keyup. These are explicit interaction policies.

All 16 trials registered trusted window blur and focus events using a temporary frame inside a visible document. This is a focus change, not OS backgrounding. A separate headless tab switch produced no blur and was excluded. An early event log shadowed a function named trace in one app. Both affected trials were rerun with a distinct variable. Invalid logs are retained.

Checked all 192 replay rows across two widths. The live desktop Interrupt drag control produced the expected browser focus event and the recorded outcome in 8/8 panels. A separate keyboard smoke check moved the kiln in """+str(sum(r['right'] for r in arrows))+"""/16 panels. Browser timing and input focus can affect that live check. Ballot tests used disposable votes. Scripts rely on adjacent studies.
""",encoding='utf8')
with zipfile.ZipFile('Focus-146.zip','w',8) as z:
 for p in Path('.').iterdir():
  if p.is_file() and p.suffix not in ('.zip',):z.write(p)
 for f in out.glob('stage*.html'):
  if 'prior' not in f.stem:z.write(f,'original/'+f.name)
assert not zipfile.ZipFile('Focus-146.zip').testzip()
print(*table,sep='\n')
