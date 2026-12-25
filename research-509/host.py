from pathlib import Path
import tempfile,shutil,json,subprocess,hashlib,sys,re,zipfile
root=Path(__file__).resolve().parent
import os,time
sha=lambda b:hashlib.sha256(b).hexdigest()
archive=root.parent/'research-508/UX-Instinct-v2.18.32-candidate.zip'
assert sha(archive.read_bytes())=='83a5383eb8bb83bf1d58f25a3be9356c3f2989e0bf664588b4ef3e3e801fbcc9'
def setup(p,install=True):
 subprocess.run(['git','init','-q'],cwd=p,check=True)
 if install:
  with zipfile.ZipFile(archive) as z:
   for k in z.namelist():
    if k.startswith('ux-instinct/'):z.extract(k,p/'.agents/skills')
def ask(p,msg,model):

 cmd=[shutil.which('codex'),'exec','--ephemeral','--skip-git-repo-check','-s','read-only','-C',str(p),'--ignore-user-config','-m',model,'-c','model_reasoning_effort="medium"','--json','-']
 r=subprocess.run(cmd,cwd=p,input=msg,encoding='utf8',capture_output=True,errors='replace',timeout=1500)
 events=[json.loads(s) for s in r.stdout.splitlines() if s.startswith('{')]
 items=[e['item'] for e in events if e['type']=='item.completed']
 traces=[]
 for i in items:
  if i['type']!='command_execution':continue
  t=i.get('command','').lower()
  m=re.search(r'\bchecks\s+([a-z][a-z -]*)',t)
  traces.append(dict(status=i.get('status'),exit=i.get('exit_code'),index='index.html' in t,skill='skill.md' in t,ux='ux-instinct' in t,route='route.py' in t,checks=m[1].split() if m else []))
 a=[i['text'] for i in items if i['type']=='agent_message']
 info=dict(rc=r.returncode,traces=traces,usage=[e['usage'] for e in events if e['type']=='turn.completed'],diagnostics=[k for k in ('sandbox','windows','failed','denied','policy','error','rejected','not supported','warning','spawn','logon','permission','access','createprocess','invalid','refresh') if k in r.stderr.lower()])
 if not a:
  summary=' '.join(str(e) for e in events if e['type'] in ['error','turn.failed']).lower()
  info['errors']=[t for t in ['usage limit','rate limit','credits','quota','unavailable','model','login','expired','not supported','sandbox','connection','failed'] if t in summary]
 return a[-1] if a else '',info

































