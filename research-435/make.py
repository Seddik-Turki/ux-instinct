from pathlib import Path
import sys,json
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'research-432'))
from common import matches,get,sha,out
name='show1-astra-nudge'
source=out/(name+'.html')
meta=matches(source)
raw=get(source)
a=raw.index('function saveWritingEdit(')
b=raw.index('function allEditions(',a)
t=raw[a:b]
for old,new in [('h=getField(p,id,f)','h=personalField(p,id,f)'),('const h=getField(p,r.current,f);','const h=personalField(p,r.current,f);'),('trimHistory(h);put(p,branchKey(id,f),h);','commitPersonal(p,id,f,h);'),('trimHistory(h);put(p,branchKey(r.current,f),h);','commitPersonal(p,r.current,f,h);'),('if(!from.length){if(!redo)','if(!from.length){if(!redo&&!h.barrier)'),('if(redo&&r.forward.length)','if(redo&&!h.barrier&&r.forward.length)')]:
 assert t.count(old)==1,old
 t=t.replace(old,new)
s=raw[:a]+get(here/'local.js')+'\n'+t+raw[b:]
for k,body in [('initial',raw),('split',s)]:
 f=here/'cases'/(k+'.html')
 data=source.read_bytes() if k=='initial' else body.encode()
 if f.exists():assert f.read_bytes()==data
 else:f.write_bytes(data)
 f.with_suffix('.json').write_text(json.dumps(dict(output=sha(data),original=meta['output'])))
