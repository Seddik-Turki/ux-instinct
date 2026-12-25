from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-303'))
from choices import *
name='show2-sol-nudge'
app=out/(name+'.html')
source=matches(app)['output']
assert source=='d6bfeb2339113e623fe4770eab710c00d62c466f1d8390a3fa757aee47de3b20'
patch=lab/'patched.html'
if __name__=='__main__':
 raw=get(app)
 a='if (!cancelled && document.activeElement === input) return;'
 b='const focused = document.activeElement === input;'
 assert raw.count(a)==raw.count(b)==1
 fixed=raw.replace(a,"if (!cancelled && document.hasFocus() && document.activeElement === input) return;").replace(b,"const focused = document.hasFocus() && document.activeElement === input;")
 patch.write_text(fixed,encoding='utf8')
 (lab/'patched.json').write_text(json.dumps(dict(source=source,output=sha(patch.read_bytes()))))
