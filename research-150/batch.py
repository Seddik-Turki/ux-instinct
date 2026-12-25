from study import *
import time
done=set()
for _ in range(1100):
 if len(done)==1:break
 try:configs=read(root/'selectors.json')
 except ValueError:
  time.sleep(2)
  continue
 names=[n for n in configs if sys.argv[1] in n and n.endswith('nudge') and n not in done]
 if not names:
  time.sleep(4)
  continue
 name=names[0]
 if not configs[name].get('startupError'):
  for script in ['continuity','stale','chat_history','sequential','probe','movement','twotabs','ime_trace','hitDraft','recheck','retire','roundtrip','interrupt']:
   proc=subprocess.run([sys.executable,'-X','utf8',script+'.py',name],capture_output=True,encoding='utf8')
   with open(name+'.log','a',encoding='utf8') as lg:print(script,proc.returncode,proc.stdout,proc.stderr,file=lg)
   if proc.returncode:print(name,script,proc.stderr[-120:],flush=True)
 done.add(name)
 print('Finished',name,flush=True)


