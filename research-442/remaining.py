from check import *
import types
n='show2-astra-control'
assert cfg[n]['blockedChat'] and read(here/'blocked.json')['hidden']
with browser() as b:
 for name in ['arrows','vertical','motion']:
  src=get(here/(name+'.py')).replace("insert(p,n,'chat','Quiet 72.');","").replace("zip(fields,","zip(fields[:2],").replace("if cfg[n].get('lazy'):show(p,n,'chat')","if False:pass")
  mod=types.ModuleType(name)
  mod.__file__=str(here/(name+'.py'))
  exec(src,vars(mod))
  if name=='motion':
   for m in ['escape','blur']:mod.capture(b,n,m)
  else:mod.test(b,n)
