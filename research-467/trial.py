from pathlib import Path
import sys
lab=Path(__file__).resolve().parent
sys.path.insert(0,str(lab.parent/'research-462'))
from check import *
stem='show1-astra-nudge'
cases=['original','adjusted']
source=out/(stem+'.html')
anchor='''  g.clientX=e.clientX;g.clientY=e.clientY;
  if(g.kind==="slider"){sliderMove(g,e);return}'''
replacement='''  if(g.kind!=="slider"){
    const [u,v]=localPoint(g);
    if(g.kind!=="orbit"){
      g.offset[0]-=u-g.lastX;
      g.offset[1]-=v-g.lastY;
    }
    g.lastX=u;g.lastY=v;
  }
  g.clientX=e.clientX;g.clientY=e.clientY;
  if(g.kind==="slider"){sliderMove(g,e);return}'''
def prepare(case):
 assert matches(source)['valid']
 p=lab/case/source.name;p.parent.mkdir(exist_ok=True)
 raw=get(source);assert raw.count(anchor)==1
 data=source.read_bytes() if case=='original' else raw.replace(anchor,replacement).encode()
 if not p.exists():p.write_bytes(data)
 assert p.read_bytes()==data
 meta=read(source.with_suffix('.json'));meta.update(output=sha(data),diagnostic=case,original=sha(source.read_bytes()))
 p.with_suffix('.json').write_text(json.dumps(meta))
 return p
modes={'cancel':(120,True),'partial':(24,False),'release':(120,False),'steady':(0,False)}
titles=dict(start='Start',drag='Grab and move',hold='Hold',pixel='Move one pixel',reverse='Reverse six',finish='Finish',reopen='Reopen')
def trial(b,case,mode,i):
 f=prepare(case);path=f.parent/f'{mode}{i}.json'
 if path.exists():return
 spec=grips[stem]['first'];x,y,dx,dy=spec
 delta,cancel=modes[mode];r=dict(source=sha(f.read_bytes()),mode=mode,run=i,spec=spec)
 with application(b,f,1280) as (tab,errors):
  p=tab();p.wait_for_timeout(830);ready(p,stem)
  p.evaluate("""()=>{window.moves467=[];for(const k of ['wheel','pointerdown','pointermove','pointerup','keydown'])addEventListener(k,e=>moves467.push([k,e.isTrusted,e.clientX,e.clientY,e.deltaY,e.buttons,e.key]),true)}""")
  def snap(k):
   p.wait_for_timeout(520)
   r[k]=dict(angles=angles(p,stem),scroll=p.evaluate('scrollY'),image=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=77)))
  p.mouse.move(x,y);snap('start');gesture(p,spec,False);snap('drag')
  if delta:p.mouse.wheel(0,delta)
  snap('hold')
  p.mouse.move(x+dx+1,y+dy);snap('pixel')
  p.mouse.move(x+dx-5,y+dy,steps=6);snap('reverse')
  if cancel:p.keyboard.press('Escape');p.mouse.move(x+dx+2,y+dy)
  p.mouse.up();snap('finish')
  r['events']=p.evaluate('moves467')
  p.close();p=tab();p.wait_for_timeout(740);ready(p,stem);snap('reopen')
  assert not errors,errors
 path.write_text(json.dumps(r))
 print(case,mode,i,r['hold']['scroll'],[r[k]['angles'][0] for k in titles],flush=True)
if __name__=='__main__':
 with browser() as b:
  for i in [1,2]:
   for mode in modes:
    for case in sys.argv[1:] or cases:trial(b,case,mode,i)
