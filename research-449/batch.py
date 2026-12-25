from exercise import *
import paths_test,carry,resize
def batch(n,part):
 assert n in cfg and n not in read(here/'failures.json')
 meta=matches(out/(n+'.html'))
 assert meta['valid'] and not meta['traces']
 cal=read(here/'calibration'/(n+'.json'))
 assert cal['source']==meta['output'] and all(cal[k]['spec']==grips[n][k] for k in ('first','second','left','right'))
 with browser() as b:
  if part in ['all','delivery']:
   for method in ['click','enter']:paths_test.test(b,n,method)
  if part in ['all','resize']:
   for m in resize.methods:resize.collect(b,n,m)
  if part in ['all','main']:process(b,n,'main')
  if part in ['all','extra']:process(b,n,'extra')
  if part in ['all','pending'] and not n.endswith('control'):
   for m in carry.paths:carry.test(b,n,m)
 if part in ['delivery','all']:
  import subprocess
  subprocess.run([sys.executable,'-X','utf8','preview_check.py',n],check=True)
if __name__=='__main__':
 for n in sys.argv[2:]:batch(n,sys.argv[1])
