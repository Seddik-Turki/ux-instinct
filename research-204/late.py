from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-203'))
from transfer import *
name='show1-astra-nudge'
f=out/(name+'.html')
source=matches(f)['output']
original=get(f)
anchor='post(f,{send:true,rev:info.rev});'
assert original.count(anchor)==1
late=original.replace(anchor,'const requested=info.rev;setTimeout(()=>post(f,{send:true,rev:requested}),400);')
f=lab/'late.html'
f.write_bytes(late.encode())
f.with_suffix('.json').write_text(json.dumps(dict(output=sha(f.read_bytes()),source=source)))
s=get(root/'observe.py')
s=s[s.index('records=[]'):].replace('range(4)','range(2)').replace('[0,120]','[0,600]').replace("Path('sendorder.json')","Path('late-order.json')")
exec(s)
