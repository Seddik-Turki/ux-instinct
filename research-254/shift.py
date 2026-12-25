from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-253'))
from test import *
def exercise(p,f,r,mode):
 p.set_default_timeout(3900)
 p.wait_for_timeout(840)
 name=f.stem
 def snap(k):
  r[k]=coords(p,name)
  if k in ('selected','moved','preview','resized','tiny'):
   p.screenshot(path=lab/(name+'.'+mode+k+'.jpg'),quality=85)
 snap('start')
 pt=settings(name).get('point') or locate(p)
 r['point']=pt
 p.evaluate("""()=>{window.events253=[];for(const k of ['pointerdown','pointermove','pointerup','lostpointercapture','keydown','keyup','pointercancel']) window.addEventListener(k,e=>events253.push([k,e.isTrusted,e.target.tagName,e.key,e.clientX,e.clientY,e.buttons]),true)}""")
 if mode=='name':
  t=p.locator(settings(name).get('name','input:not([type]):visible,input[type=text]:visible,[contenteditable=true]:visible')).first
  t.click()
  t.press('Control+a')
  p.keyboard.insert_text('AB')
  p.keyboard.press('ArrowLeft')
  p.keyboard.insert_text('x')
  r['text']=t.evaluate("e=>e.value??e.textContent")
  snap('end')
  r['pass']=r['end']==r['start'] and r['text']=='AxB'
  return
 if mode in ('canvas','list'):
  if mode=='canvas':p.mouse.click(*pt[:2])
  else:pick(p,name,'pyramid')
  snap('selected')
  p.keyboard.press('ArrowRight')
  snap('moved')
  r['events']=p.evaluate('events253')
  r['trusted']=any(e[0]=='keydown' and e[1] and e[3]=='ArrowRight' for e in r['events'])
  r['picked']=r['selected']==r['start'] and change(r['selected'],r['moved'],1)
  final=r['moved']
 else:
  x,y=pt[:2]
  p.mouse.move(x,y)
  p.mouse.down()
  p.mouse.move(x+45,y+21,steps=11)
  snap('preview')
  canvas=p.locator('canvas:visible').first
  r['beforeBox']=canvas.bounding_box()
  if mode in ['shift','narrow']:
   p.add_style_tag(content='body{translate:0 52px!important;transition:none!important}html{background:#e6e9e6!important}')
  r['afterBox']=canvas.bounding_box()
  p.wait_for_timeout(540)
  snap('resized')
  if mode in ['fixed','narrow']:p.mouse.move(x+47,y+21)
  snap('tiny')
  p.mouse.up()
  snap('release')
  r['events']=p.evaluate('events253')
  r['trusted']=any(e[0]=='pointermove' and e[1] and abs(e[4]-x-47)<1 and abs(e[5]-y-21)<1 and e[6]==1 for e in r['events'])
  if mode in ['steady','shift']:
   r['trusted']=any(e[0]=='pointerup' and e[1] and abs(e[4]-x-45)<1 and abs(e[5]-y-21)<1 for e in r['events'])
  r['picked']=change(r['start'],r['preview'],1)
  final=r['release']
 r['undo']=press(p,name,'Control+z')
 r['redo']=press(p,name,'Control+Shift+z')
 r['pass']=r['trusted'] and r['picked'] and r['undo']==r['start'] and r['redo']==final and change(r['start'],final,1)
modes=['steady','shift','fixed','narrow']
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('show*.html')):
   if not f.with_suffix('.narrow').exists() or (len(sys.argv)>1 and sys.argv[1] not in f.stem):continue
   for mode in modes:
    dest=lab/(f.stem+'.'+mode)
    if dest.exists():continue
    with application(b,f,1280) as (tab,errors):
     r=dict(source=matches(f)['output'],errors=errors)
     try:exercise(tab(),f,r,mode)
     except Exception as e:r['issue']=repr(e)[:200]
     dest.write_text(json.dumps(r))
     print(f.stem,mode,r.get('picked'),r.get('pass'),r.get('issue'),flush=True)
  b.close()
