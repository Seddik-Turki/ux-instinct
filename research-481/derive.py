from pathlib import Path
import sys
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'research-480'))
import trial
from trial import *
key='show1-astra-prior'
origin=source(key)
def patch(s):
 a="""$('send').addEventListener('click',()=>{
  const rec=ensureFrame(active,'draft');
  post(rec,{kind:'requestSend'});
});"""
 b="""const sendButton=$('send');
let pointerIntent=null,spaceIntent=null;
function sendIntent(){
 const d=project().draft;
 return {id:active,revision:d.r,value:d.v};
}
sendButton.addEventListener('pointerdown',e=>{
 if(e.isPrimary && e.button===0)pointerIntent={...sendIntent(),pointer:e.pointerId};
});
sendButton.addEventListener('pointercancel',()=>{pointerIntent=null});
sendButton.addEventListener('keydown',e=>{
 if(e.key===' '&&!e.repeat)spaceIntent=sendIntent();
});
sendButton.addEventListener('blur',()=>{spaceIntent=null});
sendButton.addEventListener('click',e=>{
 const now=sendIntent();
 const origin=e.detail===0?(spaceIntent||now):pointerIntent;
 pointerIntent=null;spaceIntent=null;
 if(!origin||origin.id!==now.id||origin.revision!==now.revision||origin.value!==now.value)return;
 if(e.detail>0 && e.pointerId!=null && e.pointerId!==origin.pointer)return;
 const rec=ensureFrame(active,'draft');
 post(rec,{kind:'requestSend',intent:origin});
});"""
 c="if(m.kind==='requestSend'){sendCurrent();return}"
 d="if(m.kind==='requestSend'){if(m.intent&&box&&revision===m.intent.revision&&box.value===m.intent.value)sendCurrent();return}"
 assert s.count(a)==s.count(c)==1
 return s.replace(a,b).replace(c,d)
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
