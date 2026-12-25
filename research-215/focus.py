from pathlib import Path
import sys,re
parent=Path('../research-213').resolve()
sys.path.insert(0,str(parent))
from branch import *
def samples(f):
 result={}
 for mode in ['scopelist','scopecanvas','scopeclick']:
  t=read(f.with_suffix('.'+mode))
  assert t['source']==matches(f)['output'] and not t.get('issue') and not t['errors']
  result[mode]=[[', '.join(format(z,'.2f') for z in t[x][i]) for i in [1,0,2]] for x in ['start','selected','right','left']]
 return result
def images(f):return {}
tasks=['show1']
models=['gpt-6.2-sol']
s=get(parent/'compare.py')
s=s[s.index('def build'):].replace('213-','215-').replace('213 ·','215 ·').replace('round213','round215').replace('Held key during drag','Inventory or canvas').replace(' The next ten recordings vary the order of key release, selection, drag and cancellation.','')
s=s[:s.index("   task=")]+"""   task='Click Blue sculpture in the inventory. Tap Right and Left. Now click the blue piece in the gallery and try the same keys. Which felt more predictable?'
"""+s[s.index("   rows.append"):]
html=get(parent/'replay.html')
Path('replay.html').write_text(html[:html.index('<option value="dragretarget"')]+html[html.index('</select>'):],encoding='utf8')
Path('replay.js').write_text(get(parent/'replay.js'),encoding='utf8')
exec(s)
