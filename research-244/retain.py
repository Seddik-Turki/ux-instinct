from pathlib import Path
import json,sys
for folder in [Path('.'),Path('outputs'),Path('revisit')]:
 for f in folder.glob(sys.argv[1]+'.*'):
  if f.suffix in {'.html','.jpg','.attempt','.initial'}:continue
  try:r=json.loads(f.read_text())
  except Exception:continue
  if not isinstance(r,dict):continue
  if 'issue' in r or any(isinstance(v,dict) and 'issue' in v for v in r.values()):
   print(f,str(r.get('issue'))[:120])
   if len(sys.argv)>2 and sys.argv[2] in str(r):
    dst=f.with_name(f.name+'.initial')
    assert not dst.exists()
    f.rename(dst)
