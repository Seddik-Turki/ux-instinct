from pathlib import Path
import zipfile,hashlib
files=[p for p in Path('release').rglob('*') if p.is_file() and '__pycache__' not in p.parts]
with zipfile.ZipFile('UX-Instinct-Cross.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in files:z.write(p,p.relative_to('release'))
with zipfile.ZipFile('UX-Instinct-Cross.zip') as z:
 assert z.testzip() is None
 assert all(z.read(p.relative_to('release').as_posix())==p.read_bytes() for p in files)
print(len(files),'release files verified')
for p in Path('hosts').glob('*.md'):print(p,hashlib.sha256(p.read_bytes()).hexdigest())
