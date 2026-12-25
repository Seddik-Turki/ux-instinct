from cases import *
import tempfile,subprocess,zipfile,hashlib
archive=next(Path().glob('UX*.zip')).resolve()
def run(*args,prompt=None):
 return subprocess.run([sys.executable,'-X','utf8',*map(str,args)],cwd=work,input=json.dumps({'prompt':prompt}) if prompt else '',capture_output=True,check=True,encoding='utf8',timeout=15).stdout
prompts=[next(cases())[0],'Build a translation studio. Writers revise translations and chat with editors. Include a toggle for working offline.','Create an app to edit a translation request and chat with an agent.','Create a guide explaining how to edit a translation.','Make a translation workspace where authors edit the target text and chat. Include an offline toggle.']
rows=[]
with tempfile.TemporaryDirectory(prefix='Language desk ') as td:
 work=Path(td)/'project'
 work.mkdir()
 package=Path(td)/'release'
 with zipfile.ZipFile(archive) as z:z.extractall(package)
 run(package/'install.py',work)
 for q in prompts:
  answer=json.loads(run('.codex/ux-instinct/route.py',prompt=q) or '{}')
  cue=answer.get('hookSpecificOutput',{}).get('additionalContext','')
  automatic=json.loads(run('.codex/ux-instinct/route.py','hook-inline',prompt=q) or '{}').get('hookSpecificOutput',{}).get('additionalContext','')
  if q==prompts[0]:assert automatic==Path('revised.txt').read_text()
  rows.append(dict(prompt=q,installed=cue,inline=automatic))
  print(len(cue),len(automatic),'Scope undo' in cue,'Scope undo' in automatic)
 run(package/'install.py',work,'--remove')
Path('verify.json').write_text(json.dumps(rows,indent=2))
