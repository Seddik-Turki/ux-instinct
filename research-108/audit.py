from pathlib import Path
import json
for f in sorted(Path('outputs').glob('cue-*.html')):
 print(f.stem)
 for fn in sorted(f.parent.glob(f.stem+'.*')):
  if fn.suffix in ['.html','.jpg','.attempt','.timeout','.json','.390','.1280']:continue
  d=json.loads(fn.read_text())
  if d.get('issue') or d.get('errors'):print(fn.suffix,d.get('issue'),d.get('errors'));continue
  flags=[k for k,v in d.items() if type(v)==bool and v==(k in ['injected','overflow'])]
  if flags:print(fn.suffix,flags)
  if fn.suffix=='.intervene':print('held',d['during'][0][1],d['moon'][1:],d['valid'])
  if fn.suffix=='.click':print('click',d['before'],d['moon'][1:])

