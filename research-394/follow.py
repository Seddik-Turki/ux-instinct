from study import *
import time
prev=root.parent/'research-392'
assert (prev/'brief.txt').read_bytes()==(root/'brief.txt').read_bytes()
for j in range(600):
 if len(list((prev/'outputs').glob('*.json')))==8:break
 time.sleep(4)
else:raise RuntimeError('first round incomplete')
for k,m,a in plan:
 name=f"{k}-{m.split('-')[-1]}-{a}"
 meta=read(prev/'outputs'/(name+'.json'))
 assert meta['valid'] and meta['prompt']==sha(prompt(k).encode()) and meta['model']==m and meta['arm']==a
 if a=='control':
  assert not meta['hint'] and sha((prev/'outputs'/(name+'.html')).read_bytes())==meta['output']
  for ext in ['.json','.html']:
   assert not (out/(name+ext)).exists()
   shutil.copyfile(prev/'outputs'/(name+ext),out/(name+ext))
subprocess.run([sys.executable,'-u','launch.py'],check=True)

