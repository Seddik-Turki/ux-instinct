from pathlib import Path
import json
for f in sorted(Path('outputs').glob('*.html')):
 print(f.stem,end=' ')
 for p in [f.with_suffix('.handoff'),Path(f.stem+'.boundary')]+[Path(f.stem+'.'+r+'.'+m) for r in ['one','two'] for m in ['chatkeys','prosekeys','chatbrowser','prosebrowser']]:
  if not p.exists(): print('.',end=' ');continue
  d=json.loads(p.read_text())
  print(str(d.get('issue') or d.get('errors'))[:110] if d.get('issue') or d.get('errors') else 'ok' if d.get('pass') else ''.join(k[:2] for k in ['history','focus','first','second','private','once','typing','survived','valid','empty'] if not d.get(k,True)) or '-',end=' ')
 print()
