from pathlib import Path
import json,sys
def read(f):return json.loads(f.read_text())
out=Path('outputs')
for f in sorted(out.glob('*.json')):
 name=f.stem
 print(name,end=' ')
 for path in [*[f.with_suffix('.'+s) for s in ['handoff','handoff2','handoff3','handoffWait','sentkeys','chatfirst']],Path('pending')/(name+'.offline'),Path('pending')/(name+'.online')]:
  if not path.exists():print('·',end=' ');continue
  t=read(path)
  if t.get('issue') or t['errors']:print('ERR',end=' ');continue
  print('Y' if t['pass'] else 'N',end=' ')
 print()

