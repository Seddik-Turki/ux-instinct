from study import *
from time import sleep,monotonic
stem=sys.argv[1]
start=monotonic()
while not (out/(stem+'.owner')).exists():
 if monotonic()-start>130:raise TimeoutError
 sleep(2)
cases='navigation drag capture camera touch text blur other owner'.split()
for case in cases+['repeat','tab','enter','canvasKeys']:
 p=out/(stem+'.'+case)
 if p.exists():
  assert not p.with_suffix('.dimensions'+case).exists()
  p.rename(p.with_suffix('.dimensions'+case))
subprocess.run([sys.executable,'-X','utf8','measure_build.py',stem,*cases],check=True)
subprocess.run([sys.executable,'-X','utf8','repeat.py'],check=True)

