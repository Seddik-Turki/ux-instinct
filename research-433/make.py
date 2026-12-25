from pathlib import Path
import sys,json,hashlib
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'research-432'))
from common import matches,get,sha,out
name='show2-sol-nudge'
source=out/(name+'.html')
meta=matches(source)
raw=get(source)
s=raw.replace('function hit(point)',get(here/'depth.js')+'\nfunction hit(point)').replace('drawn.push({...f,normal,','drawn.push({...f,normal,poly:points,')
a=s.index('  drawn.sort(')
b=s.index('    path(f.screen);',a)
s=s[:a]+"""  for (const f of depthOrder(drawn)) {
    if(f.cut){ctx.save();path(f.cut);ctx.clip()}
"""+s[b:]
s=s.replace('      ctx.stroke();\n    }\n  }\n}\nfunction depthOrder','      ctx.stroke();\n    }\n    if(f.cut)ctx.restore();\n  }\n}\nfunction depthOrder')
if 'if(f.cut)ctx.restore()' not in s:
 a=s.index('ctx.stroke();',s.index('for (const f of depthOrder'))
 b=s.index('}',a)+1
 s=s[:b]+'\n    if(f.cut)ctx.restore();'+s[b:]
assert s.count('function depthOrder')==1 and s.count('if(f.cut)')==2 and 'poly:points' in s
for k,body in [('initial',raw),('split',s)]:
 f=here/'cases'/(k+'.html')
 data=source.read_bytes() if k=='initial' else body.encode()
 if f.exists():assert f.read_bytes()==data
 else:f.write_bytes(data)
 f.with_suffix('.json').write_text(json.dumps(dict(output=sha(data),original=meta['output'])))
