import zipfile,hashlib
from pathlib import Path
files=[Path(f) for f in 'README.md REPLAY.md Report.html builds.csv behavior.csv disagreement.csv protocol.md lock.json scorer-lock.json generate.py score.py monitor.py analyze.py verify.py template.html stress.py explore.py adjusted.py correction.py confirm.py confirm.json exploratory.csv EXPLORATORY.md frozen.zip'.split()]
for folder in ['results','replay','runs','stress','corrected']:
 files.extend(sorted(Path(folder).glob('*.json')))
# Generated code stays in the local study folder. The bundle is for inspecting evidence.
with zipfile.ZipFile('Blind-results.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in files:z.write(p,p.as_posix())
with zipfile.ZipFile('Blind-results.zip') as z:
 assert z.testzip() is None
 assert all(z.read(p.as_posix())==p.read_bytes() for p in files)
print(len(files),'items verified')



