from pathlib import Path
import sys
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'research-488'))
import press as trial
from press import *
key='show2-astra-prior'
origin=source(key)
def patch(s):
 start=s.index("  sendButton.addEventListener('pointerdown',()=>{pressed=revision});")
 end=s.index("\n }\n bind(accepted);",start)
 return s[:start]+'''  let keyPress=null;
  sendButton.addEventListener('pointerdown',e=>{
   if(e.button===0&&e.isPrimary)pressed={pointer:e.pointerId,rev:revision};
  });
  sendButton.addEventListener('pointercancel',()=>{pressed=null});
  sendButton.addEventListener('keydown',e=>{
   if(!e.repeat&&(e.key==='Enter'||e.key===' '))keyPress=revision;
  });
  sendButton.addEventListener('blur',()=>{keyPress=null});
  sendButton.addEventListener('click',e=>{
   const pending=pressed,keyboard=keyPress;
   pressed=null;keyPress=null;
   if(e.detail===0){send(keyboard??revision);return}
   if(!pending||e.pointerId!=null&&pending.pointer!==e.pointerId)return;
   send(pending.rev);
  });'''+s[end:]
def version(name):
 return base/name/origin.name
def point(name):
 trial.source=lambda k:version(name)
 trial.folder=base/(name+'-runs');trial.folder.mkdir(exist_ok=True)
if __name__=='__main__':
 for name in ['original','guard']:
  f=version(name);f.parent.mkdir(exist_ok=True)
  raw=origin.read_bytes() if name=='original' else patch(get(origin)).encode()
  meta=matches(origin);meta.update(parent=meta['output'],output=sha(raw),variant=name)
  f.write_bytes(raw);f.with_suffix('.json').write_text(json.dumps(meta))
  print(name,meta['output'])
