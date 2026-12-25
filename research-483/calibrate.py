import press,press_score,probe
from check import *
n='show1-astra-prior'
probe.cfg[n]=read(root.parent/'research-475/selectors.json')[n]
with browser() as b:
 for kind in ['original','guard']:
  f=root.parent/'research-481'/kind/(n+'.html')
  press.folder=press_score.folder=root/'calibration'/kind
  press.folder.mkdir(exist_ok=True,parents=True)
  press.source=press_score.source=lambda key:f
  old=read(f.with_suffix('.json'))['output']
  def validate(path):
   assert sha(path.read_bytes())==old
   return dict(output=old,arm=kind)
  press.matches=press_score.matches=validate
  for m in press.modes:
   press.run_case(b,n,m)
   r=press_score.inspect_case(n,m)[1]
   print(kind,m,r,flush=True)
   assert r['pass']==(kind=='guard' or m=='idle')
   assert r['unintended']==int(kind=='original' and m=='change')
