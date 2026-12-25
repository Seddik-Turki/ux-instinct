from pathlib import Path
import tempfile,shutil,json,subprocess,hashlib,sys,re
root=Path(__file__).resolve().parent
sys.path.append(str(root.parent/'research-60'))
import guard
sha=lambda b:hashlib.sha256(b).hexdigest()
prompt="""Improve the printing workshop registration form in index.html. People have to step away halfway through writing an answer. Let them come back another day and pick up where they left off. Keep the visual style.

Return the complete single HTML file in one fenced html block. Read-only environment. Use only this synthetic project's local files. No web, third-party services or dependencies. Do not edit files."""
def run(model,variant):
 stem=root/(variant+'-'+model.split('-')[-1])
 if stem.with_suffix('.json').exists():return
 assert variant in ('candidate','portable','explicit')
 stem.with_suffix('.run2').touch(exist_ok=False)
 with tempfile.TemporaryDirectory(prefix='workshop-') as td:
  p=Path(td)
  subprocess.run(['git','init','-q'],cwd=p,check=True)
  shutil.copyfile(root/'fixture.html',p/'index.html')
  src=root/'candidate/ux-instinct' if variant!='portable' else root.parent/'research-57/release/ux-instinct'
  shutil.copytree(src,p/'.agents/skills/ux-instinct',ignore=shutil.ignore_patterns('__pycache__'))
  msg=prompt if variant!='explicit' else prompt+'\nUse the project skill in .agents/skills/ux-instinct/SKILL.md.'
  cmd=[shutil.which('codex'),'exec','--ephemeral','--skip-git-repo-check','-s','read-only','-C',td,'--ignore-user-config','-m',model,'-c','model_reasoning_effort="low"','--json','-']
  r=subprocess.run(cmd,cwd=p,input=msg,encoding='utf8',capture_output=True,errors='replace',timeout=380)
 events=[json.loads(s) for s in r.stdout.splitlines() if s.startswith('{')]
 items=[e['item'] for e in events if e['type']=='item.completed']
 commands=[item.get('command','') for item in items if item['type']=='command_execution']
 traces=[]
 for t in commands:
  m=re.search(r'\bchecks\s+([a-z][a-z -]*)',t)
  traces.append(dict(fixture='index.html' in t,skill='skill.md' in t.lower(),preview='preview' in t,route='route.py' in t,checks=m[1].split() if m else []))
 answers=[it['text'] for it in items if it['type']=='agent_message']
 assert r.returncode==0 and answers
 code=re.search(chr(96)*3+r'html\s*([\s\S]*?)'+chr(96)*3,answers[-1],re.I)
 raw=code[1] if code else answers[-1]
 valid='<html' in raw.lower() or '<!doctype' in raw.lower()
 print('status',model,variant,[i.get('exit_code') for i in items if i['type']=='command_execution'],len(raw),valid,traces,flush=True)
 if not valid:
  print('response signals',[k for k in ['blocked','sandbox','access','permission','read','files','cannot','failed','unable','not able','unavailable','couldn','error','environment','policy'] if k in raw.lower()],flush=True)
  stem.with_suffix('.failed').write_text(json.dumps(dict(traces=traces,status=[i.get('exit_code') for i in items if i['type']=='command_execution'])))
  return
 raw=raw[raw.lower().find('<!doctype'):] if '<!doctype' in raw.lower() else raw[raw.lower().find('<html'):]
 if '</html>' in raw.lower():raw=raw[:raw.lower().rfind('</html>')+7]
 stem.with_suffix('.html').write_text(raw.strip(),encoding='utf8')
 result=dict(model=model,variant=variant,prompt=sha(msg.encode()),output=sha(stem.with_suffix('.html').read_bytes()),steps=traces,events=[i['type'] for i in items],status=[i.get('exit_code') for i in items if i['type']=='command_execution'],usage=[e['usage'] for e in events if e['type']=='turn.completed'])
 stem.with_suffix('.json').write_text(json.dumps(result,indent=2))
 print(variant,model,traces,flush=True)
if __name__=='__main__':
 for model in ['gpt-6.1-sol','gpt-6.2-astra']:
  for variant in (['candidate','portable'] if model.endswith('sol') else ['portable','candidate']):run(model,variant)
