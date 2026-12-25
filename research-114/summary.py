from pathlib import Path
import json
for f in sorted(Path('outputs').glob('*.html')):
 print(f.stem)
 for p in sorted(f.parent.glob(f.stem+'.*')):
  if p.suffix in ['.json','.attempt','.html','.jpg','.390','.1280']:continue
  d=json.loads(p.read_text())
  if d.get('issue') or d.get('errors'):print(p.suffix,d.get('issue'),d.get('errors'));continue
  if 'layout' in p.suffix:
   for view in ['perspective','top']:
    if view not in d: print('absent',view);continue
    r=d[view]
    if r['warnings'] or r['cut'] or r.get('ink') or r['overflow']:print(p.suffix,view,r['warnings'][:3],r['cut'][:3],[(a['text'],len(a['hits'])) for a in r.get('ink',[])],r['overflow'])
  else:
   flags=[k for k,v in d.items() if v is False]
   if flags:print(p.suffix,flags)
