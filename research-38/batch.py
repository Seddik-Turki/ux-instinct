"""Run local browser checks on completed raw outputs only, without making inferences."""
from review import *
import subprocess,sys,os
from lab import run as capture
def command(script,*args):
 cp=subprocess.run([sys.executable,'-X','utf8',script+'.py',*args],encoding='utf8',capture_output=True,timeout=300)
 if cp.returncode:
  print('FAILED',script,*args,cp.stderr[-260:],flush=True)
  return False
 return True
def run(base,force=False):
 app=base.split('-')[0]
 results=root/(base+'-actions.json')
 if force or not results.exists():command(app,base)
 if app=='beacon':
  if force or not (root/(base+'-cold.json')).exists():command('reconnect',base)
  if force or not (root/(base+'-keys.json')).exists():command('keys',base)
 elif app=='prism' and (force or not (root/(base+'-retina.json')).exists()):command('retina',base)
 if not all((out/(base+str(w)+'.png')).exists() for w in [390,1280]):
  capture(app,{},filter_names=[base+'.html'])
  (root/(app+'-partial-results.json')).replace(root/(base+'-layout.json'))
 if results.exists():
  data=read(results)
  for w,row in data.items():
   for test,r in row.items():
    if r.get('unclear') or r.get('errors'):print('inspect',base,w,test,r.get('unclear','')[:80],r.get('errors'),flush=True)
 print('checked',base,flush=True)
def main():
 for base in sys.argv[1:]:
  app,model,rr,arm=base.split('-')
  spec=next(s.split() for s in read(root/'plan.json') if s.startswith(app+' ') and s.endswith(model+' '+arm+' '+rr[1:]))
  f=out/(base+'.html')
  checkapp(f,app,spec[1],arm,int(rr[1:]))
  run(base,os.environ.get('RECHECK_PAIR')=='yes')
if __name__=='__main__':main()
