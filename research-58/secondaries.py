from pathlib import Path
import json,sys,time,subprocess
root=Path(__file__).resolve().parent
def execute(name,*params):
 with (root/(name+'-watch.log')).open('a',encoding='utf8') as f:
  x=subprocess.run([sys.executable,'-X','utf8',name+'.py',*params],cwd=root,stdout=f,stderr=subprocess.STDOUT,timeout=420)
 if x.returncode:print('inspect',name,params,flush=True)
for line in json.loads((root/'plan.json').read_text()):
 app,model,arm,*rr=line.split()
 if not rr:continue
 base=app+'-'+model.split('-')[-1]+'-r'+rr[0]
 stem=base+'-'+arm
 action=root/(stem+'-actions.json')
 end=time.monotonic()+620
 while not action.exists():
  if time.monotonic()>end:sys.exit(24)
  time.sleep(6)
 if app!='press' and not (root/(stem+'-supplement.json')).exists():
  execute('touch' if app=='stage' else 'duplicate',stem)
 if app=='stage' and not (root/(stem+'-reach.json')).exists():execute('reach')
 if all((root/(base+'-'+a+'-actions.json')).exists() for a in ('control','skill')):
  if app=='press' and not (root/(base+'-skill-recovery-1.json')).exists():execute('recover')
  execute('metrics')
  print('ready',base,flush=True)
for name in ['verify','reopen','saved_check','ballot_check','desk']:
 execute(name)

