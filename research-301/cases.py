from pathlib import Path
import json,sys,importlib.util
def load(n):
 path=Path(f'../research-{n}/release/package/route.py')
 spec=importlib.util.spec_from_file_location('route'+str(n),path)
 mod=importlib.util.module_from_spec(spec)
 spec.loader.exec_module(mod)
 return mod
q=Path('../research-257/brief.txt').read_text().strip()
marker="a scenery inventory showing live X and Z coordinates in metres"
assert marker in q
cases=[]
for noun in ['scenery','prop','stage equipment','furniture','object','obstacle','exhibit','set piece']:
 for end in ['showing live X and Z coordinates in metres','with positions']:
  cases.append((f'a {noun} inventory {end}',True))
 for neg in ['static','non-interactive','read-only']:
  cases.append((f'a {neg} {noun} inventory showing live X and Z coordinates',False))
for extra in ['scenery inventory with stock counts','inventory of materials and shelf locations','price inventory with X and Z coordinates','equipment inventory with supplier locations','scenery inventory with warehouse locations','obstacle inventory with geographic coordinates of suppliers','camera inventory with GPS coordinates','sound inventory with positions','scenery inventory with thumbnail images','lighting preset inventory with positions','static inventory showing live object positions','prop inventory displaying stock locations','scenery inventory with live object prices','inventory of costumes','prop inventory showing camera locations','scenery inventory without coordinates']:
 cases.append((extra,False))
if __name__=='__main__':
 for n in sys.argv[1:]:
  route=load(n)
  rows=[]
  for phrase,expected in cases:
   p=q.replace(marker,phrase)
   h=route.guidance(p,True)
   actual='Arrow keys nudge selection' in h
   assert (not expected or 'On canvas shift/resize' in h) and len(h)<=1450
   rows.append(dict(phrase=phrase,want=expected,got=actual,chars=len(h)))
  print(n,len(rows),sum(r['want'] and r['got'] for r in rows),sum(not r['want'] and r['got'] for r in rows))
  print([r['phrase'] for r in rows if r['want']!=r['got']][:4])
  Path('cases-'+n+'.json').write_text(json.dumps(rows,indent=2))





