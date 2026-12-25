from pathlib import Path
import sys,base64
source=Path('../research-135').resolve()
sys.path.insert(0,str(source))
from preview import *
def samples(f):
 data={}
 for kind in ('words','code'):
  r=read(Path(f.stem+'.'+kind+'.json'))
  assert r['draft'] and r['title'] and r['sha']==sha(f.read_bytes()) and not r['errors']
  data[kind]=dict(image=base64.b64encode(Path(f.stem+'.'+kind+'.320.jpg').read_bytes()).decode(),title=r['accepted'],extra=r['320']['extra'])
  wide=read(Path(f.stem+'.'+kind+'.repeat'))
  assert wide['draft'] and wide['title'] and wide['accepted']==r['accepted'] and not wide['errors'] and wide['sha']==r['sha']
  data[kind+'Wide']=dict(image=base64.b64encode(Path(f.stem+'.'+kind+'.repeat.900.jpg').read_bytes()).decode(),title=wide['accepted'],extra=wide['900']['extra'])
 return data
s=get(source/'compare.py').replace('from samples import samples','').replace("get(root/'replay.","get(Path('.')/'replay.").replace('135-','138-').replace('Round 135','Round 138')
s=s[:s.index('   task=')]+"""   task='Type a chat draft. Switch offline and rename Tide Pool with the title below. Compare the captures and try it live. Can you tell the jobs apart and reach the connection switch?'
"""+s[s.index('   rows.append'):]
s=s.replace('Try Up and Down on the quantity. Check the Japanese input and Undo after Send recordings. Use the recorded tests to check undo and recovery.','The phone captures use original apps at 320 × 720. Choose a long name or an unbroken label.')
exec(s)

