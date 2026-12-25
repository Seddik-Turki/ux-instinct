"""Stage a candidate in the disposable upstream checkout, verify, restore."""
from experiment import *
import shutil
repo=root.resolve()
def build(tag):
 output=Path('artifacts')/tag
 output.mkdir(exist_ok=True,parents=True)
 base=tag.removesuffix('-large')
 sources={file:Path('variants/'+base+'.tsx')}
 if tag.endswith('-large'):sources['src/features/tasks/data/tasks.ts']=Path('support.ts')
 if base=='final':
  for p in Path('fix').rglob('*.tsx'):sources[p.relative_to('fix').as_posix()]=p
 previous={p:(root/p).read_bytes() for p in sources}
 assert all(previous[p].decode('utf8').replace('\r\n','\n')==original(p) for p in sources)
 try:
  for p,s in sources.items():(root/p).write_bytes(s.read_bytes())
  summary={}
  for name,cmd in [('bundle',['node','node_modules/vite/bin/vite.js','build','--outDir','dist-'+tag]),('types',['node','node_modules/typescript/bin/tsc','-b','--pretty','false'])]:
   r=subprocess.run(cmd,cwd=root,encoding='utf8',errors='replace',stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=240)
   summary[name]=r.returncode
   (output/(name+'.log')).write_text(r.stdout,encoding='utf8')
   print(tag,name,r.returncode,r.stdout[-450:] if r.returncode else '',flush=True)
  (output/'build.json').write_text(json.dumps(dict(results=summary,sources={p:sha(s.read_text(encoding='utf8')) for p,s in sources.items()})))
 finally:
  for p,b in previous.items():(root/p).write_bytes(b)
if __name__=='__main__':
 for tag in sys.argv[1:]:build(tag)
