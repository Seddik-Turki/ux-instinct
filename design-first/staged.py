from pilot import *
from pathlib import Path as P
import re
target=P('pilot')
fence=chr(96)*3
wrapper='Return one complete working single-file HTML app with inline CSS and JavaScript in a fenced html block. No tools, file operations, external dependencies, network calls or explanations. Only synthetic data. LocalStorage available.\n'
def generate(prompt,model,path):
 if path.exists():return
 with tempfile.TemporaryDirectory() as tmp:
  cmd=[shutil.which('codex'),'exec','--ephemeral','--skip-git-repo-check','-s','read-only','-C',tmp,'--ignore-user-config','-m',model,'-c','model_reasoning_effort="low"','--json','-']
  c=subprocess.run(cmd,cwd=tmp,input=prompt,encoding='utf8',capture_output=True,errors='replace',timeout=600)
  ev=[json.loads(l) for l in c.stdout.splitlines() if l.startswith('{')]
  answers=[e['item']['text'] for e in ev if e['type']=='item.completed' and e['item']['type']=='agent_message']
  if not answers:raise RuntimeError(str([e.get('message') for e in ev if e['type']=='error'])[:200])
  m=re.search(fence+r'(?:html)?\s*([\s\S]*?)'+fence,answers[-1],re.I)
  code=(m[1] if m else answers[-1]).strip()
  if '<script' not in code or '<style' not in code:raise ValueError(code[:100])
  path.write_text(code,encoding='utf8')
  print(path,len(code),flush=True)
def staged(job):
 name,model=job
 key=name+'-'+model.split('-')[-1]
 task=tasks[name]
 before=target/(key+'-before.html')
 after=target/(key+'.html')
 generate(wrapper+task,model,before)
 ctx=route.hook(task)['hookSpecificOutput']['additionalContext']
 args=ctx.split(' checks ')[-1].split(chr(96))[0].split()
 text=subprocess.check_output([sys.executable,'release/package/route.py','checks',*args],encoding='utf8').strip()
 assert text==route.select(task)[1]
 prompt=wrapper+'Revise the existing draft for this brief.\n'+task+'\nExisting draft\n'+fence+'html\n'+before.read_text(encoding='utf8')+'\n'+fence+'\nInteraction pass\n'+text
 generate(prompt,model,after)
 (target/(key+'.json')).write_text(json.dumps(dict(model=model,task=task,context=ctx,checks=text,mode='two read-only calls'),indent=2),encoding='utf8')
if __name__=='__main__':
 with cf.ThreadPoolExecutor(4) as pool:list(pool.map(staged,[(k,m) for k in tasks for m in ['gpt-6.2-astra','gpt-6.1-sol']]))

