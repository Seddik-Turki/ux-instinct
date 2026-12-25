from derive import *
import chat,typing_test
from natural import browser
with browser() as b:
 for name in ['original','rebind']:
  for module in [chat,typing_test]:
   module.out=lab/name;module.folder=lab/(name+'-'+module.__name__)
   module.folder.mkdir(exist_ok=True)
   module.run_case(b,n)
   r=read(module.folder/(n+'.json'))
   print(name,module.__name__,[r[k]['text'] for k in module.stages],r['errors'],flush=True)
