from review import *
import sys,subprocess,time
from lab import run as capture
def invoke(name,*args):
 r=subprocess.run([sys.executable,'-X','utf8',name+'.py',*args],encoding='utf8',capture_output=True,timeout=340)
 if r.returncode:print(name,r.stderr[-320:],flush=True)
for spec in read(root/'plan.json'):
 app,m,arm,*rr=spec.split()
 stem=app+'-'+m.split('-')[-1]+('-r'+rr[0] if rr else '')+'-'+arm
 f=out/(stem+'.html')
 end=time.monotonic()+520
 while not f.with_suffix('.json').exists():
  if time.monotonic()>end:sys.exit(24)
  time.sleep(5)
 checkapp(f,app,m,arm,int(rr[0]) if rr else 0)
 if not (root/(stem+'-layout.json')).exists():
  capture(app,{},filter_names=[f.name])
  (root/(app+'-partial-results.json')).replace(root/(stem+'-layout.json'))
 build()
 if (root/(app+'.py')).exists() and not (root/(stem+'-actions.json')).exists():invoke(app,stem)
 if (root/(stem+'-actions.json')).exists():
  for width,tests in read(root/(stem+'-actions.json')).items():
   for k,v in tests.items():
    if 'unclear' in v or v.get('errors'):print(stem,width,k,str(v)[:130],flush=True)
 if arm=='skill':
  invoke('collision')
  invoke('conflict_review')
  invoke('report')
 print('checked',stem,flush=True)
