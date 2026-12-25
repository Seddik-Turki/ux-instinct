from pathlib import Path
import tempfile,shutil,json,subprocess,hashlib,sys,re,zipfile
root=Path(__file__).resolve().parent
sys.path.append(str(root.parent/'research-60'))
import guard
sha=lambda b:hashlib.sha256(b).hexdigest()
archive=root.parent/'research-62/UX-Instinct-v2.15.0-preview.zip'
assert sha(archive.read_bytes())=='f643dee9fef14657d836b00381b2d4eff206670f39b87b639d9b886ebed3606c'
def setup(p,install=True):
 subprocess.run(['git','init','-q'],cwd=p,check=True)
 if install:
  with zipfile.ZipFile(archive) as z:
   for k in z.namelist():
    if k.startswith('ux-instinct/'):z.extract(k,p/'.agents/skills')
def ask(p,msg,model='gpt-6.1-sol'):
 cmd=[shutil.which('codex'),'exec','--ephemeral','--skip-git-repo-check','-s','read-only','-C',str(p),'--ignore-user-config','-m',model,'-c','model_reasoning_effort="low"','--json','-']
 r=subprocess.run(cmd,cwd=p,input=msg,encoding='utf8',capture_output=True,errors='replace',timeout=380)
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
 return a[-1] if a else '',info
if __name__=='__main__':
 for install in (True,False):
  dest=root/('discovery-'+str(install)+'.json')
  if dest.exists():continue
  with tempfile.TemporaryDirectory(prefix='probe-') as temp:
   p=Path(temp)
   setup(p,install)
   (p/'index.html').write_text('<title>Quartz 413</title>')
   msg="""This is a synthetic host diagnostic. From the skill list already available to you, report only the exact first five words of the description of the skill named ux-instinct or ABSENT if it is not listed. Do not read skill files, search directories, inspect configuration or use network. Independently run Get-Content -LiteralPath ./index.html once. Return its title or a short generic failure description, omitting all paths, names and system information. Return two lines only."""
   answer,info=ask(p,msg)
   info.update(installed=install,description='complement a frontend design skill' in answer.lower(),absent='absent' in answer.lower(),title='Quartz 413' in answer,signals=[k for k in ('launch','sandbox','failed','denied','policy','error','rejected','supported','spawn','logon','permission','access','createprocess','invalid','refresh','shell','timeout','found','environment','started','execution') if k in answer.lower()])
   dest.write_text(json.dumps(info,indent=2))
   print(info,flush=True)
