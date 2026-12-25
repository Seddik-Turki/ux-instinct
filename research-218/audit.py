from pathlib import Path
import json,sys
def read(f):return json.loads(f.read_text())
out=Path('outputs')
for f in sorted(out.glob('*.json')):
 name=f.stem
 print(name,end=' ')
 for path in [Path(name+'.retarget'),Path(name+'.late'),Path(name+'.blur'),f.with_suffix('.drag'),f.with_suffix('.touch'),f.with_suffix('.views')]:
  if not path.exists():print('·',end=' ');continue
  t=read(path)
  if t.get('issue') or t['errors']:print('ERR',end=' ');continue
  if path.suffix=='.views':print(sum(d['horizontal'] and d['vertical'] for k,d in t.items() if k in ['front','left','right','back']),end=' ')
  else:print('Y' if t['pass'] else 'N',end=' ')
 print()

