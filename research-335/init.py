from pathlib import Path
import json,sys,subprocess
from zipfile import ZipFile
base=Path('../research-319')
def copy(name):
 return (base/name).read_text(encoding='utf8')
def put(name,s):
 Path(name).write_text(s,encoding='utf8')
put('host.py',copy('host.py').replace('318/UX-Instinct-v2.17.74','334/UX-Instinct-v2.17.80').replace('ffd6468f6ace369248bc428ea0bd658625865fc291e6f4223b425a8201856032','cbe72674329afc04e2a11fcb2c77ca72da122ac21ba2d73883df79c1ee52dd27'))
from host import archive
Path('fix').mkdir(exist_ok=True)
with ZipFile(archive) as z:
 for k in ['route.py','library.json']:
  Path('fix',k).write_bytes(z.read('package/'+k))
q=Path('brief.txt').read_text().strip()
res=subprocess.check_output([sys.executable,str(Path('fix/route.py').resolve()),'hook-inline'],input=json.dumps(dict(prompt=q)),encoding='utf8',cwd='fix')
h=json.loads(res or '{}').get('hookSpecificOutput',{}).get('additionalContext','')
put('revised.txt',h)
put('study.py',copy('study.py'))
print(len(h),'Also on remote Send.' in h)
