from pathlib import Path
import zipfile,subprocess,sys,json
assert not Path('freeze.json').exists()
s=Path('../research-350/host.py').read_text().replace('349/UX-Instinct-v2.17.87','358/UX-Instinct-v2.17.90').replace('2fe46c6282086c3dbdf2630d89cc88832b08bf45d97b8782d7711287bf9ae46d','c16b020eda0c3e18fe64974f3b537fcd95b0735eca9f5383488b86f1aceba32a')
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
