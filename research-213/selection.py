from branch import *
def test(tab,name,r,mode):
 p=tab()
 p.set_default_timeout(5200)
 p.wait_for_timeout(730)
 pick(p,name,'bench')
 a=r['start']=coords(p,name)
 p.evaluate("""()=>{window.keys=[];for(const k of ['keydown','keyup','pointerdown','pointerup'])window.addEventListener(k,e=>{if(e.key==='ArrowRight'||k.startsWith('pointer'))keys.push([k,!!e.repeat,e.isTrusted])},true)}""")
 for _ in range(4):p.keyboard.down('ArrowRight')
 if mode=='fresh':p.keyboard.up('ArrowRight')
 h=r['held']=coords(p,name)
 pick(p,name,'sculpture')
 v=r['preview']=coords(p,name)
 p.keyboard.down('ArrowRight')
 r['extra']=coords(p,name)
 p.keyboard.up('ArrowRight')
 r['keyUp']=coords(p,name)
 r['beforeUp']=press(p,name,'ArrowRight')
 e=r['end']=coords(p,name)
 r['events']=p.evaluate('keys')
 r['picked']=change(a,h,0) and h==v
 r['quiet']=v==r['extra']==r['keyUp']
 r['clean']=r['picked'] and (r['quiet'] if mode=='retarget' else change(h,r['extra'],1)) and change(r['keyUp'],e,1)
 r['undo1']=press(p,name,'Control+z')
 r['undo2']=press(p,name,'Control+z')
 r['redo1']=press(p,name,'Control+Shift+z')
 r['redo2']=press(p,name,'Control+Shift+z')
 r['history']=r['undo1']==r['keyUp'] and r['undo2']==(a if mode=='retarget' else h) and r['redo1']==r['keyUp'] and r['redo2']==e
 r['pass']=r['clean'] and r['history']
 p.wait_for_timeout(600)
 p.reload()
 p.wait_for_timeout(800)
 r['opened']=coords(p,name)
 r['saved']=r['opened']==e
trial=test
modes=['retarget','fresh']
exec(get(base/'branch.py')[get(base/'branch.py').index('if __name__'):])
