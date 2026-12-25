from sweep import *
from natural import browser
def grip(p,index=0):
 return p.evaluate("""i=>{const r=document.querySelector('#stage').getBoundingClientRect();
 for(let y=25;y<r.height-25;y+=6)for(let x=25;x<r.width-25;x+=6){
 if([[0,0],[-6,0],[6,0],[0,6],[0,-6]].every(([dx,dy])=>pickPanel({x:x+dx,y:y+dy})?.index===i))return [x+r.left,y+r.top]}
 throw Error('no panel')}""",index)
def test(b,k,g):
 with application(b,here/'cases'/(k+'.html'),1280) as (tab,errors):
  p=ready(tab);m=p.mouse;kb=p.keyboard;r={}
  def check(label,expected):
   v=r[label]=angles(p)
   assert v==expected,(label,v,expected)
  a=[-23,31];x,y=grips['left'][:2]
  m.move(x,y);m.down();m.move(x+3,y+2);start=angles(p)
  kb.down('Shift');check('enter',start)
  m.move(x+23,y+2,steps=6);adjust=[start[0]+round(20*g),31]
  check('mixed',adjust)
  kb.up('Shift');m.move(x+23,y+2);check('exit',adjust);m.up()
  kb.press('Control+z');check('undo',a)
  kb.press('Control+Shift+z');check('redo',adjust)
  kb.press('Control+z')
  for reason in ['escape','switch','capture']:
   m.move(x,y);kb.down('Shift');m.down();m.move(x+20,y)
   check(reason+'During',[-23+round(20*g),31])
   if reason=='escape':kb.press('Escape')
   if reason=='switch':
    q=p.context.new_page();q.bring_to_front();q.wait_for_timeout(250)
    assert p.evaluate('document.hidden&&!document.hasFocus()')
    p.bring_to_front();q.close()
   if reason=='capture':p.evaluate("canvas.releasePointerCapture(currentGesture.pointerId)")
   m.move(x+40,y);m.up();kb.up('Shift');check(reason+'Late',a)
   kb.press('Control+Shift+z');check(reason+'Redo',adjust);kb.press('Control+z')
  m.move(x,y);kb.down('Shift');m.down();m.move(x+860,y,steps=9);check('stop',[180,31])
  m.move(x+820,y);check('stillClamped',[180,31]);m.move(x,y,steps=5);check('return',a)
  p.set_viewport_size(dict(width=1110,height=860));p.wait_for_timeout(490)
  m.move(x+20,y);check('resize',[-23+round(20*g),31]);m.up();kb.up('Shift');kb.press('Control+z');check('undoResize',a)
  v=p.evaluate('({...cameraView})')
  pos=p.evaluate("""()=>{const r=canvas.getBoundingClientRect();return [r.left+45,r.top+80]}""")
  m.move(*pos);m.down();m.move(pos[0]+34,pos[1]+31,steps=5);m.up()
  assert v!=p.evaluate('({...cameraView})')
  check('orbit',a)
  x,y=grip(p,1);m.move(x,y);kb.down('Shift');m.down();m.move(x-20,y+18,steps=6);m.up();kb.up('Shift')
  check('tilted',[-23,31-round(20*g)])
  kb.press('Control+z');check('undoTilt',a)
  kb.press('ArrowRight');check('arrow',[-23,32]);kb.press('Control+z');check('undoArrow',a)
  p.click('#tab-chat');t=p.frame_locator('iframe[title*="Tidepool"][title*="chat"]').locator('textarea')
  t.click();kb.insert_text('Draft 74');kb.press('Shift+ArrowLeft');kb.press('Control+z');check('edit',a)
  assert not t.input_value() and not errors,errors
  (here/(k+'-interactions.json')).write_text(json.dumps(r))
  print(k,len(r),flush=True)
with browser() as b:
 for k,g in [('fine',.25),('quick',.75)]:test(b,k,g)
