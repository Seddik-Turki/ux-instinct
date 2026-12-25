from pathlib import Path
import sys,inspect
lab=Path.cwd()
n=int(sys.argv[1])
sys.path.insert(0,str(lab.parent/f'research-{n}'))
from workflow import *
import inspect
folder=lab/str(n)
folder.mkdir(exist_ok=True)
def make(edit,close):
 s=inspect.getsource(run)
 if edit=='notes':
  a=s.index(' write(a,field')
  b=s.index(' if peer:',a)
  c=s.index('  snap(b',b)
  d=s.index('  a.close()',c)
  # Sample both tabs immediately after their own last change.
  s=s[:a]+s[b:d]+'  a.bring_to_front()\n  a.wait_for_timeout(470)\n'+s[a:b]+' if peer:\n'+s[d:]
 if close=='notes':
  s=s.replace('  a.close()\n  b.wait_for_timeout(450)\n  b.close()', '  b.close()\n  a.wait_for_timeout(450)\n  a.close()')
 scope=dict(globals())
 exec(s,scope)
 return scope['run']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for edit,close in [('chat','notes'),('notes','chat'),('notes','notes')]:
  for name in sorted(cfg):
   if n==280 and name.endswith('control'):continue
   f=out/(name+'.html')
   dest=folder/(name+'.'+edit+'-'+close+'.json')
   if dest.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(source=matches(f)['output'],errors=errors,editedFirst=edit,closedFirst=close)
    try:make(edit,close)(tab,name,r,True)
    except Exception as e:r['issue']=repr(e)[:180]
    dest.write_text(json.dumps(r))
    print(name,edit,close,r.get('setup'),r.get('ok'),r.get('issue'),flush=True)
 b.close()
