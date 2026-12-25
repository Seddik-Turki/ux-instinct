from pathlib import Path
import sys,hashlib,json
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'research-428'))
from check import matches,out,get,sha
name='show1-astra-nudge'
source=here.parent/'research-429/cases/split.html'
meta=json.loads(source.with_suffix('.json').read_text())
assert sha(source.read_bytes())==meta['output']
raw=get(source)
a=raw.index('function saveWriting(i)')
b=raw.index('function writingEdit',a)
s=raw[:a]+get(here/'fields.js')+'\n'+raw[b:]
s=s.replace('w=initialWriting(b);','{w=initialWriting(b);w.nodes[0].id="start-"+b.id;w.list.forEach(v=>v.id=b.id+"-base-"+v.version)}\n for(const node of w.nodes)loadFields(b,node);')
s=s.replace('saveWriting(i);\n if(i===current)updateWordCount()', 'saveWriting(i,kind);\n if(i===current)updateWordCount()')
s=s.replace('saveWriting(i);\n}\nfunction updateWordCount','saveWriting(i,w.nodes[w.at]===n?kind:null);\n}\nfunction updateWordCount')
assert 'saveWriting(i,kind);' in s and '===n?kind' in s and 'loadFields(b,node)' in s
for k,body in [('initial',raw),('split',s)]:
 f=here/'cases'/(k+'.html')
 data=source.read_bytes() if k=='initial' else body.encode()
 if f.exists():assert f.read_bytes()==data
 else:f.write_bytes(data)
 f.with_suffix('.json').write_text(json.dumps(dict(output=sha(data),original=meta['output'])))


