from pathlib import Path
import csv,json,zipfile
files=list(Path('outputs').glob('*.capture'))
assert len(files)==12
with open('results.csv','w',newline='') as fp:
 w=csv.writer(fp)
 w.writerow(['app','captureLostBeforeRelease','rollback','nextDrag','undo','secondLost','redo'])
 for f in sorted(files):
  d=json.loads(f.read_text())
  assert not d['errors'] and d['valid']
  w.writerow([f.stem,d['valid'],d['rollback'],*[d.get(k) for k in ('nextDrag','undo','secondLost','redo')]])
for f in ['qaReview.json','qaRevision.json']:assert len(json.loads(Path(f).read_text()))==64
with zipfile.ZipFile('Interrupted-drag-109.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in [*files,'results.csv','live.json','live.py','Review.html','Revision.html','README.md','capture.py','build.py','qa.py','ballot_test.py','qaReview.json','qaRevision.json','pack.py']:z.write(f)
with zipfile.ZipFile('Interrupted-drag-109.zip') as z:assert not z.testzip()

