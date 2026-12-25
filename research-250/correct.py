from pathlib import Path
import json,shutil
raw=Path('initial')
raw.mkdir(exist_ok=True)
for f in Path('direct').glob('*.narrow'):
 for ext in ['.fixed','.narrow']:
  d=json.loads(f.with_suffix(ext).read_text())
  assert not d['errors'] and d['trusted']
  name=f.with_suffix(ext).name
  prev=raw/name if (raw/name).exists() else Path('227',name)
  old=json.loads(prev.read_text())
  assert old['source']==d['source']
  for k in ['selected','preview','resized','tiny','release']:assert old[k]==d['parsed'+k]
 for item in Path('direct').glob(f.stem+'.*'):
  dest=Path('227',item.name)
  if not (raw/item.name).exists():shutil.copy2(dest,raw/item.name)
  shutil.copy2(item,dest)
