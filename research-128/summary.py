from study import *
for p in sorted(out.glob('*.html')):
 print(p.stem)
 for k in ['history','native','cross','recover','send','queue','scale','empty','traverse','ime']:
  f=p.with_suffix('.'+k)
  if not f.exists():continue
  data=read(f)
  if data.get('errors') or 'issue' in data:print(k,data.get('errors'),data.get('issue'))
  elif any(v is False for v in data.values()):print(k,[key for key,v in data.items() if v is False])


