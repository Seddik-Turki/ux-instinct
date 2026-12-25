from pathlib import Path
import zipfile,subprocess,sys,json
assert not Path('freeze.json').exists()
s=Path('../research-350/host.py').read_text().replace('349/UX-Instinct-v2.17.87','354/UX-Instinct-v2.17.88').replace('2fe46c6282086c3dbdf2630d89cc88832b08bf45d97b8782d7711287bf9ae46d','ffcaa52f2831e8be131a19fe2180aa016d18d485099b280d7683295658f00ec9')
Path('host.py').write_text(s)
from study import *
Path('fix').mkdir(exist_ok=True)
with zipfile.ZipFile(archive) as z:
 for k in ['route.py','library.json']:Path('fix',k).write_bytes(z.read('package/'+k))
event=subprocess.check_output([sys.executable,'route.py','hook-inline'],input=json.dumps(dict(prompt=prompt('show1'))),encoding='utf8',cwd='fix')
cue=json.loads(event or '{}').get('hookSpecificOutput',{}).get('additionalContext','')
Path('revised.txt').write_text(cue,encoding='utf8')
Path('freeze.json').write_text(json.dumps(sign(),indent=2))
print(len(cue),cue[:140],cue[-100:])
