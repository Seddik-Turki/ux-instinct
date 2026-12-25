from check import *
import wheels,actions462,writing
for n in sys.argv[1:]:
 assert n in cfg and n in grips and n not in read(root/'failures.json')
 assert not (root/'preview-checks'/(n+'.issue')).exists()
 subprocess.run([sys.executable,'-X','utf8','preview_check.py',n],check=True)
 with browser() as b:
  for k in ['hover','focus']:wheels.run_case(b,n,k)
  for k in ['grip','keys','draft']:actions462.run_case(b,n,k)
  for k in ['label','chat']:writing.run_case(b,n,k)
 print(n,'done',flush=True)
