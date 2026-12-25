import json,subprocess,shutil,sys,tempfile,concurrent.futures as cf,time,hashlib
from pathlib import Path as P
sys.path.insert(0,'release/package')
import route
tasks={
 'studio':'Create an independent radio station’s team chat workspace, Nightshift FM. Producers use three conversations to share show notes, discuss tracks and coordinate the live lineup. Populate it with realistic exchanges between hosts.',
 'glass':'Build a 3D viewer for a studio glass collection called Flux. Curators inspect three sculptural pieces, switch between them, and edit catalog notes. Include original 3D geometry for each object.',
}
base='Build a finished app in index.html with inline CSS and JS, using only synthetic local data. No network calls or external dependencies. Work only in this folder. Keep the final response brief.\n'
out=P('pilot')
out.mkdir(exist_ok=True)
def run(job):
 name,model=job
 key=name+'-'+model.split('-')[-1]
 prompt=base+tasks[name]
 ctx=route.hook(prompt)['hookSpecificOutput']['additionalContext']
 if (out/(key+'.html')).exists():return
 with tempfile.TemporaryDirectory() as tmp:
  d=P(tmp)
  lib=d/'.codex/ux-instinct'
  lib.mkdir(parents=True)
  for f in ['route.py','library.json']:shutil.copyfile(P('release/package')/f,lib/f)
  # Snapshot at lookup time for this pilot only. No changes to responses.
  with (lib/'route.py').open('r+',encoding='utf8') as f:
   src=f.read()
   f.seek(0)
   f.write("""from pathlib import Path
snapshot=Path('draft.snapshot')
if not snapshot.exists():snapshot.write_bytes(Path('index.html').read_bytes() if Path('index.html').is_file() else b'')
"""+src)
  cmd=[shutil.which('codex'),'exec','--ephemeral','--skip-git-repo-check','-s','workspace-write','-C',tmp,'--ignore-user-config','-m',model,'-c','model_reasoning_effort="low"','--json','-']
  c=subprocess.run(cmd,cwd=d,input=ctx+'\n\n'+prompt,encoding='utf8',capture_output=True,errors='replace',timeout=600)
  ev=[json.loads(l) for l in c.stdout.splitlines() if l.startswith('{')]
  log=[(i.get('type'),str(i.get('command',''))[:100] if i.get('type')=='command_execution' else i.get('text','')[:250],i.get('exit_code')) for i in (e['item'] for e in ev if e['type']=='item.completed')]
  for suf,f in [('.html','index.html'),('-before.html','draft.snapshot')]:
   if (d/f).is_file():(out/(key+suf)).write_bytes((d/f).read_bytes())
  print(key,c.returncode,[(p.name,p.stat().st_size) for p in out.glob(key+'*.html')],str([e.get('message') for e in ev if e['type']=='error'])[:150],log[-2:],flush=True)
  (out/(key+'.json')).write_text(json.dumps(dict(model=model,task=prompt,context=ctx,log=log,code=c.returncode),indent=2),encoding='utf8')
if __name__=='__main__':
 with cf.ThreadPoolExecutor(4) as pool:list(pool.map(run,[(k,m) for k in tasks for m in ['gpt-6.2-astra','gpt-6.1-sol']]))

