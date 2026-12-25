from pathlib import Path
import json
for f in sorted(Path('outputs').glob('*.1280')):
 print(f.stem,end=' ')
 for mode in 'switch same drag escape blur title reload touch two orbit views tab1280 tab607 tab390'.split():
  p=f.with_suffix('.'+mode)
  if not p.exists():print('.',end='');continue
  r=json.loads(p.read_text())
  if r.get('issue') or r.get('errors') or not r.get('picked',True) or not r.get('trusted',True) or not r.get('two',True):print(mode,r.get('issue'),r.get('errors'),r.get('picked'))
  if mode=='views':
   for v in ['front','right','back','left']:
    print('HV'[0] if r.get(v,{}).get('horizontal') else '-', 'V' if r.get(v,{}).get('vertical') else '-',sep='',end='')
  else:print('+' if r.get('pass') else '-',end='')
  if any(x.get('hits') for x in [r.get('enterLayout',{}),r.get('arrowLayout',{})]):print('collision',mode)
 print()
