from pathlib import Path
import sys,hashlib,json
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'research-428'))
from check import matches,out,get,sha
name='show1-astra-nudge'
source=out/(name+'.html')
meta=matches(source)
raw=get(source)
a=raw.index('function commitPose(before)')
b=raw.index('$("undo").onclick=',a)
s=raw[:a]+get(here/'folds.js')+'\n'+raw[b:]
s=s.replace('return {w,p,angles:p.values[p.at].slice(),camera:',"""const folds=[0,1].map(i=>readFold(b,i));
 const angles=folds.map((entry,i)=>entry?.value??p.values[p.at][i]);
 return {w,p:{past:[],future:[],ids:folds.map(entry=>entry?.id)},angles,camera:""")
s=s.replace('s.p.at===0','!s.p.past.length').replace('s.p.at===s.p.values.length-1','!s.p.future.length')
assert 's.p.at' not in s and 's.p.values' not in s and 'const folds=' in s
for k,body in [('initial',raw),('split',s)]:
 f=here/'cases'/(k+'.html')
 data=source.read_bytes() if k=='initial' else body.encode()
 if f.exists():assert f.read_bytes()==data
 else:f.write_bytes(data)
 f.with_suffix('.json').write_text(json.dumps(dict(output=sha(data),original=meta['output'])))
