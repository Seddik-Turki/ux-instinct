from pathlib import Path
import json,sys
name=sys.argv[1]
for root in [Path('.'),Path('outputs')]:
 for f in root.glob(name+'.*'):
  if f.suffix in ['.jpg','.html','.initial','.attempt']:continue
  try:r=json.loads(f.read_text())
  except Exception:continue
  if '[[3.2, 0.95], [1.8, 1.8], [1.1, 0.9]]' in str(r):
   print(f.name)
   dest=f.with_name(f.name+'.initial')
   assert not dest.exists()
   f.rename(dest)
