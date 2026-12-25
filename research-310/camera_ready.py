from pathlib import Path
import sys,time
base=Path('camera.py').read_text()
for k in range(140):
 files=[f for f in Path('outputs').glob('*-nudge.html') if f.with_suffix('.json').exists() and not Path('camera',f.stem+'.Left.json').exists()]
 for f in files:
  exec(base.replace("sorted(out.glob('*.html'))",'[Path('+repr(str(f))+')]').replace("  if not f.with_suffix('.1280').exists():continue",""))
 if len(list(Path('camera').glob('*-nudge.*.json')))==16:break
 time.sleep(5)
