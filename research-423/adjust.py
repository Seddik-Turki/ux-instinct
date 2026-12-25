from pathlib import Path
import sys,json
n=sys.argv[1];side=sys.argv[2]
file=Path('grips.json')
g=json.loads(file.read_text())
d=Path('calibration')/(n+'-'+side+'-initial')
d.mkdir(parents=True,exist_ok=False)
(d/'grip.json').write_text(json.dumps(g[n][side]))
for m in (['right','escape','blur'] if side=='right' else ['left','restore','undo']):
 for p in Path('checks').glob(n+'.'+m+'.*'):
  p.rename(d/p.name)
g[n][side][2:]=list(map(int,sys.argv[3:5]))
file.write_text(json.dumps(g,indent=2))
