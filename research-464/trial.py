from pathlib import Path
import sys
lab=Path(__file__).resolve().parent
sys.path.insert(0,str(lab.parent/'research-449'))
from check import *
stem='show1-sol-nudge'
cases=['original','adjusted']
source=out/(stem+'.html')
anchor='''    const point = canvasPoint(client);
    g.client = client;'''
replacement='''    const point = canvasPoint(client);
    const previous = canvasPoint(g.client);
    const shift = sub(previous,g.lastPoint);
    if (shift[0] || shift[1]) {
      if (g.kind === "wing") g.offset = sub(g.offset,shift);
      g.lastPoint = previous;
    }
    g.client = client;'''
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
modes={'cancel':(120,True),'partial':(45,False),'release':(120,False),'steady':(0,False)}
titles=dict(start='Start',drag='Grab and move',hold='Hold',pixel='Move one pixel',reverse='Reverse six',finish='Finish',reopen='Reopen')
def trial(b,case,mode,i):
 f=prepare(case);path=f.parent/f'{mode}{i}.json'
 if path.exists():return
 spec=grips[stem]['first'];x,y,dx,dy=spec
 delta,cancel=modes[mode];r=dict(source=sha(f.read_bytes()),mode=mode,run=i,spec=spec)
 with application(b,f,1280) as (tab,errors):
  p=tab();p.wait_for_timeout(830);ready(p,stem)
  p.evaluate("""()=>{window.moves464=[];for(const k of ['wheel','pointerdown','pointermove','pointerup','keydown'])addEventListener(k,e=>moves464.push([k,e.isTrusted,e.clientX,e.clientY,e.deltaY,e.buttons,e.key]),true)}""")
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
  r['events']=p.evaluate('moves464')
  p.close();p=tab();p.wait_for_timeout(740);ready(p,stem);snap('reopen')
  assert not errors,errors
 path.write_text(json.dumps(r))
 print(case,mode,i,r['hold']['scroll'],[r[k]['angles'][0] for k in titles],flush=True)
if __name__=='__main__':
 with browser() as b:
  for i in [1,2]:
   for mode in modes:
    for case in sys.argv[1:] or cases:trial(b,case,mode,i)
