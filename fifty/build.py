from pathlib import Path
import json,re,shutil,sys
from generate import prompt,cases
root=Path('release/package')
entries=[]
for line in Path('rules.txt').read_text(encoding='utf-8-sig').splitlines():
 k,s=line.split('|',1)
 pattern,text=s.rsplit('|',1)
 re.compile(pattern)
 entries.append(dict(id=k,pattern=pattern,text=text))
assert [e['id'] for e in entries]==list(cases)
(root/'library.json').write_text(json.dumps(entries,indent=2),encoding='utf8')
base=Path('../layered/release')
if base.exists():
 tail=(base/'package/route.py').read_text(encoding='utf8').split('def hook(msg):')[1]
 Path('hook.in').write_text('def hook(msg):'+tail,encoding='utf8')
 shutil.copyfile(base/'install.py','release/install.py')
(root/'route.py').write_text(Path('router.in').read_text(encoding='utf-8-sig')+Path('hook.in').read_text(encoding='utf8'),encoding='utf8')
sys.path.insert(0,str(root))
import route
for k,c in cases.items():
 ids,body=route.select(prompt(c))
 if ids!=[k]:print(k,ids)
 assert k in ids,k
