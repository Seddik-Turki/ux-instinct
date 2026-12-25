from pathlib import Path
import zipfile,sys,json,subprocess,shutil
base=Path('../research-365')
assert not Path('freeze.json').exists()
from study import *
Path('fix').mkdir()
with zipfile.ZipFile(archive) as z:
 for name in ['route.py','library.json']:Path('fix',name).write_bytes(z.read('package/'+name))
event=subprocess.check_output([sys.executable,'fix/route.py','hook-inline'],input=json.dumps(dict(prompt=prompt('show1'))),encoding='utf8')
hint=json.loads(event or '{}').get('hookSpecificOutput',{}).get('additionalContext','')
Path('revised.txt').write_text(hint,encoding='utf8')
assert hint==get(Path('../research-375/foldline.txt')).strip()
for name,val in [('allowed',[]),('selectors',{}),('freeze',sign())]:Path(name+'.json').write_text(json.dumps(val,indent=2))
print(len(hint),sha(guide))