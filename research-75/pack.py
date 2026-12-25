import zipfile
from pathlib import Path
with zipfile.ZipFile('Study75.zip','w',zipfile.ZIP_DEFLATED) as z:
 for k in ['Start.html','README.md','Block.html','results.csv','UX-Instinct-v2.16.3-preview.zip','coverage.json','cases.json','unseen.json','fresh.json','unit.log','install.log']:z.write(k)
with zipfile.ZipFile('Study75.zip') as z:
 assert z.testzip() is None and all(z.read(k)==Path(k).read_bytes() for k in z.namelist())
