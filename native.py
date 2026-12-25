"""Probe Codex skill discovery with a project-scoped skill. No global installation."""
import sys,subprocess as sp,tempfile,json,re,shutil,time
from pathlib import Path
sys.path.insert(0,'bench')
import run
from playwright.sync_api import sync_playwright
root=Path('native')
jobs=[('viewer','both',False),('editor','both',False),('landing','both',False),('viewer','both',True),('viewer','impeccable',False),('viewer','vercel',False),('dashboard','both',False)]
def generate(task,arm,explicit):
 name=task+'-'+arm+('-explicit' if explicit else '-auto')
 dest=root/(name+'.json')
 if dest.exists():return
 guide='\n\n'.join(run.context(task,arm).values())
 prompt=run.dashboard.prompt() if task=='dashboard' else run.transfer.prompt(task)
 prompt=prompt.replace('Do not use tools.','').replace('No tools, libraries, network, files or external dependencies.','No libraries, network or external dependencies.')
 prompt='Apply relevant supplied reference material. Tools may only read local skill instructions. Do not write files or run the code. Provide only the requested script in the final answer.\n'+guide+'\nFINAL TASK\n'+('$ux-instinct\n' if explicit else '')+prompt
 t=time.monotonic()
 with tempfile.TemporaryDirectory(dir='.') as tmp:
  d=str(Path(tmp).resolve())
  sp.run(['git','init','-q'],cwd=d,check=True)
  shutil.copytree(run.S,Path(d)/'.agents/skills/ux-instinct')
  r=sp.run(['codex','exec','--ephemeral','-s','read-only','-C',d,'--ignore-user-config','-m',run.MODEL,'-c','model_reasoning_effort="low"','--json','-'],cwd=d,input=prompt,encoding='utf8',errors='replace',capture_output=True,timeout=300)
  events=[json.loads(l) for l in r.stdout.splitlines() if l.startswith('{')]
  items=[e['item'] for e in events if e['type']=='item.completed']
  cmds=[{'cmd':i.get('command','').replace(d,'<temp>'),'status':i.get('exit_code'),'chars':len(i.get('aggregated_output',''))} for i in items if i['type']=='command_execution']
  text=next((i['text'] for i in reversed(items) if i['type']=='agent_message'),'')
  if r.returncode or not text:raise RuntimeError(str(events[-1])[:200])
  m=re.search(r'\x60{3}(?:js|javascript)?\s*([\s\S]*?)\x60{3}',text,re.I)
  js=m[1] if m else text
  (root/(name+'.js')).write_text(js,encoding='utf8')
  info=dict(task=task,host=arm,explicit=explicit,seconds=round(time.monotonic()-t,2),commands=cmds,items=[x['type'] for x in items],usage=events[-1].get('usage',{}),prompt_sha256=run.digest(prompt.encode()))
 with sync_playwright() as p:
  b=p.chromium.launch(channel='chrome')
  info['score']=run.dashboard.grade(b,js) if task=='dashboard' else run.transfer.grade(b,task,js)
  b.close()
 dest.write_text(json.dumps(info,indent=2))
 print(name,len(cmds),sum(map(all,info['score']['pairs'].values())),flush=True)
if __name__=='__main__':
 root.mkdir(exist_ok=True)
 for job in jobs:generate(*job)
