from pathlib import Path
import sys
lab=Path(__file__).resolve().parent
sys.path.insert(0,str(lab.parent/'research-462'))
from check import *
stem='show2-sol-control'
cases=['original','matched']
source=out/(stem+'.html')
def version(case):
 assert matches(source)['valid']
 p=lab/case/source.name;p.parent.mkdir(exist_ok=True)
 raw=source.read_bytes()
 assert raw.count(b'precision mediump float;')==1
 data=raw if case=='original' else raw.replace(b'precision mediump float;',b'precision highp float;')
 if not p.exists():p.write_bytes(data)
 assert p.read_bytes()==data
 meta=read(source.with_suffix('.json'));meta.update(output=sha(data),diagnostic=case,original=sha(raw))
 p.with_suffix('.json').write_text(json.dumps(meta))
 return p
def trial(b,case,i):
 f=version(case);path=f.parent/f'run{i}.json'
 if path.exists():return
 r=dict(source=sha(f.read_bytes()),run=i)
 with application(b,f,1280) as (tab,errors):
  p=tab();p.wait_for_timeout(980);ready(p,stem)
  def snap(k):
   p.wait_for_timeout(560)
   r[k]=dict(angles=angles(p,stem),error=p.locator('#view-error').is_visible(),image=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=79)))
  snap('start')
  r['support']=p.evaluate('!!document.createElement("canvas").getContext("webgl")')
  p.locator('#left-slide').focus();p.keyboard.press('ArrowRight');snap('step')
  p.mouse.move(564,498);p.mouse.down();p.mouse.move(632,511,steps=14);p.mouse.up();snap('orbit')
  p.close();p=tab();p.wait_for_timeout(800);ready(p,stem);snap('reopen')
  assert not errors,errors
 path.write_text(json.dumps(r))
 print(case,i,r['start']['error'],r['step']['angles'],r['reopen']['angles'],flush=True)
if __name__=='__main__':
 with browser() as b:
  for i in (1,2):
   for case in cases:trial(b,case,i)
