from pathlib import Path
import sys, json
def edit(f,x,y):
 p=Path(f)
 t=p.read_text()
 assert x in t
 p.write_text(t.replace(x,y))
edit('host.py','research-112/UX-Instinct-v2.17.14','research-113/UX-Instinct-v2.17.15')
edit('host.py','f2262c4b3941331566e6dd491843324480babe93ecb7bb7a5a83d383097c5318','2ac0aa0c2c4f8c554c24eda95b5746a42091a9bb3e3b5f7a9f53fbec6efbeeee')
edit('host.py',"model='gpt-6.1-sol'","model")
edit('fix/route.py',"{'manipulation','media'})","{'manipulation','media'},{'edits','manipulation','media'})")
from study import *
sys.path.insert(0,str(root/'fix'))
import route
h=route.guidance(prompt('stage1'),True)
assert h==get(root.parent/'research-113/revised.txt').strip(),h
Path('revised.txt').write_text(h)
Path('freeze.json').write_text(json.dumps(sign(),indent=2))
