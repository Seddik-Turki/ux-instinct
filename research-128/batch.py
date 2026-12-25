from study import *
import time
done=set()
while len(done)<4:
 candidates=[k for k in read(root/'selectors.json') if sys.argv[1] in k and k not in done]
 if not candidates:
  time.sleep(5)
  continue
 name=candidates[0]
 for script in ['probe','movement','twotabs','rapid']:
  subprocess.run([sys.executable,'-X','utf8',script+'.py',name],check=True)
 done.add(name)
 print('Completed',name,flush=True)
