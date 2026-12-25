from pathlib import Path
import sys,subprocess,json
name=sys.argv[1]
for script in ['probe','choices','workflow','focus','repeat','inside']:
 subprocess.run([sys.executable,'-X','utf8',script+'.py',name],check=True)
 for f in {'probe':['conflicts/'+name+'.'+k+'.json' for k in ['chat','note']],'choices':['conflicts/'+name+'.'+k+'.choice' for k in ['chat','note']],'workflow':['outputs/'+name+'.'+k for k in ['peer','offline']],'focus':['outputs/'+name+'.focus'],'repeat':['outputs/'+name+'.repeat']}.get(script,[]):
  if not Path(f).exists():print('missing',f,flush=True);continue
  d=json.loads(Path(f).read_text(encoding='utf8'))
  if d.get('issue') or d['errors']:print('inspect',f,d.get('issue'),d['errors'][:1],flush=True);sys.exit(1)
