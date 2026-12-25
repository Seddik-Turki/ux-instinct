from pathlib import Path
import subprocess,sys,json,zipfile
src=Path('../research-303')
for f in ['host.py','study.py','costs.py']:
 Path(f).write_text((src/f).read_text().replace('research-301','research-318').replace('2.17.70','2.17.74').replace('00afa25019605597e1156eb6f45f8be62c49f2e277930aea6577c9d0b4399482','ffd6468f6ace369248bc428ea0bd658625865fc291e6f4223b425a8201856032'),encoding='utf8')
from study import *
target=root/'fix'
target.mkdir()
with zipfile.ZipFile(archive) as z:
 for n in ['library.json','route.py']:(target/n).write_bytes(z.read('package/'+n))
hint=json.loads(subprocess.check_output([sys.executable,str(target/'route.py'),'hook-inline'],input=json.dumps(dict(prompt=prompt('show1'))),encoding='utf8'))['hookSpecificOutput']['additionalContext']
(root/'revised.txt').write_text(hint,encoding='utf8')
(root/'freeze.json').write_text(json.dumps(sign(),indent=2))
print(len(hint),'Sync clean' in hint)

