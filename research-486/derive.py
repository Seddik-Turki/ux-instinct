from pathlib import Path
import sys
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'research-483'))
import press as trial
from press import *
key='show2-astra-nudge'
origin=source(key)
def patch(s):
 for a,b in [
  ('cancelGesture();cancelKey();cancelWheel();sendPress=null;', 'cancelGesture();cancelKey();cancelWheel();if(sendPress?.pointer==null)sendPress=null;'),
  ('if(e.button===0&&e.isPrimary)sendPress=captureSend();','if(e.button===0&&e.isPrimary)sendPress={...captureSend(),pointer:e.pointerId};'),
  ('const press=sendPress||(e.detail===0?captureSend():null);','const press=e.detail===0?(sendPress?.pointer==null&&sendPress||captureSend()):(sendPress?.pointer===e.pointerId?sendPress:null);')
 ]:
  assert s.count(a)==1,a
  s=s.replace(a,b)
 return s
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
