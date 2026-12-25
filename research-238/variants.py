from pathlib import Path
import sys,json,hashlib
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-232'))
from preview import *
names=['show1-sol-nudge','show2-astra-nudge']
def variant(name,paragraphs=False):
 src=out/(name+'.html')
 code=get(src)
 changes=[('<textarea ', '<textarea dir="auto" ')]
 if 'sol' in name:changes.append(('bubble.textContent = message.text;', "bubble.dir = 'auto'; bubble.textContent = message.text;"))
 else:changes.append(("const b=el('div','bubble',body);","const b=el('div','bubble',body);b.dir='auto';"))
 if paragraphs:
  a,b=changes[1]
  obj='bubble' if 'sol' in name else 'b'
  changes[1]=a,b+obj+".style.unicodeBidi='plaintext';"
 for a,b in changes:
  assert code.count(a)==1,(a,code.count(a))
  code=code.replace(a,b)
 f=(lab/'paragraphs' if paragraphs else lab)/src.name
 f.parent.mkdir(exist_ok=True)
 f.write_bytes(code.encode())
 f.with_suffix('.json').write_text(json.dumps(dict(source=matches(src)['output'],output=sha(f.read_bytes()))))
 return src,f
if __name__=='__main__':
 for name in names:variant(name,True)

