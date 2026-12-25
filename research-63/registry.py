from discover import *
import os,threading,queue,time
def check(location,clean=True):
 with tempfile.TemporaryDirectory(prefix='local-study-') as td:
  p=Path(td)/'demo'
  p.mkdir()
  setup(p,location is not None)
  if location and location!='.agents':
   shutil.copytree(p/'.agents',p/location)
   (p/'.agents/skills/ux-instinct/SKILL.md').rename(p/'.agents/skills/ux-instinct/NOT_ACTIVE.md')
  env=os.environ.copy()
  if clean:
   home=Path(td)/'home'
   home.mkdir()
   env['CODEX_HOME']=str(home)
  proc=subprocess.Popen([shutil.which('codex'),'app-server','--listen','stdio://'],cwd=p,env=env,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,encoding='utf8',errors='replace')
  q=queue.Queue()
  def listen():
   for line in proc.stdout:
    try:o=json.loads(line)
    except:continue
    if 'id' in o:q.put(o)
  threading.Thread(target=listen,daemon=True).start()
  def send(key,params,idx):
   row=dict(method=key,params=params)
   if idx is not None:row['id']=idx
   proc.stdin.write(json.dumps(row)+'\n')
   proc.stdin.flush()
   if idx is None:return
   while True:
    o=q.get(timeout=24)
    if o['id']==idx:
     if 'error' in o:raise ValueError(key,o['error'].get('code'))
     return o['result']
  try:
   send('initialize',dict(clientInfo=dict(name='local-study',title='Study',version='1.0')),1)
   send('initialized',{},None)
   res=send('skills/list',dict(cwds=[str(p)],forceReload=True),2)
   data=res['data'][0]
   hits=[s for s in data['skills'] if s['name']=='ux-instinct']
   result=dict(location=location,clean=clean,total=len(data['skills']),found=len(hits),errors=sum('ux-instinct' in str(e) for e in data['errors']),matching=[dict(enabled=s['enabled'],scope=s['scope'],local='demo' in s.get('path',''),has_description=bool(s.get('description')),short=(s.get('interface') or {}).get('shortDescription')=='Add intuitive behavior after the design is in place') for s in hits])
   print(result,flush=True)
   return result
  finally:
   proc.stdin.close()
   try:proc.wait(timeout=5)
   except subprocess.TimeoutExpired:proc.terminate();proc.wait(5)
   time.sleep(2)
if __name__=='__main__':
 results=[check(k) for k in ['.agents',None,'.codex']]+[check('.agents',False)]
 (root/'registry.json').write_text(json.dumps(results,indent=2))
