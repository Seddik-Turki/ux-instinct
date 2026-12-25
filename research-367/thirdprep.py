from pathlib import Path
s=Path('limit.py').read_text(encoding='utf8')
s=s[:s.index('anchor=')]+"""def adjust(data):
 for old,new in [(b'g.accumulated=clamp(g.accumulated+delta/Math.max(S*g.radius,.25*S)/RAD,0,MAX);',b'g.accumulated+=delta/Math.max(S*g.radius,.25*S)/RAD;'),(b'g.accumulated=clamp(g.accumulated+delta,0,MAX);',b'g.accumulated+=delta;'),(b'angles[g.i]=g.accumulated;',b'angles[g.i]=clamp(g.accumulated,0,MAX);')]:
  assert data.count(old)==1
  data=data.replace(old,new)
 return data
"""+s[s.index('def probe'):]
s=s.replace('s=get(f);assert s.count(anchor)==1','assert f.exists()').replace('show1-sol-nudge','show1-astra-nudge').replace('f.read_bytes().replace(anchor.encode(),replacement.encode())','adjust(f.read_bytes())').replace('.door-card output','.door-card .card-value').replace('290,404','220,471').replace('target=Path(tag',"target=Path('third-'+tag").replace('dy,tag if',"dy,'third-'+tag if")
Path('third.py').write_text(s,encoding='utf8')
