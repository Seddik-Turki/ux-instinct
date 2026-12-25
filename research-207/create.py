from pathlib import Path
src=Path('../research-201')
s=(src/'branch.py').read_text()
a=s.index('modes=')
b=s.index("if __name__")
s=s[:a]+'''modes=['released','overlap','repeat','cancel','repeatcancel']
steps=['start','held','preview','extra','keyUp','beforeUp','end','undo1','undo2','redo1','redo2','opened']
def trial(tab,name,r,mode):
 p=tab()
 p.set_default_timeout(5500)
 p.wait_for_timeout(720)
 pick(p,name,'workbench')
 a=r['start']=coords(p,name)
 p.evaluate("""()=>{window.keys=[];for(const k of ['keydown','keyup','pointerdown','pointerup'])window.addEventListener(k,e=>{if(e.key==='ArrowRight'||k.startsWith('pointer'))keys.push([k,!!e.repeat,e.isTrusted])},true)}""")
 for _ in range(4):p.keyboard.down('ArrowRight')
 if mode=='released':p.keyboard.up('ArrowRight')
 h=r['held']=coords(p,name)
 x,y=(settings(name).get('point') or locate(p))[:2]
 p.mouse.move(x,y)
 p.mouse.down()
 p.mouse.move(x+45,y+21,steps=11)
 v=r['preview']=coords(p,name)
 if mode.startswith('repeat'):p.keyboard.down('ArrowRight')
 r['extra']=coords(p,name)
 if mode!='released':p.keyboard.up('ArrowRight')
 r['keyUp']=coords(p,name)
 cancel=mode.endswith('cancel')
 if cancel:p.keyboard.press('Escape')
 r['beforeUp']=coords(p,name)
 p.mouse.up()
 e=r['end']=coords(p,name)
 r['events']=p.evaluate('keys')
 r['picked']=change(a,h,0) and change(h,v,1)
 r['quiet']=v==r['extra']==r['keyUp']
 target=h if cancel else v
 r['clean']=r['picked'] and r['quiet'] and e==r['beforeUp']==target
 r['undo1']=press(p,name,'Control+z')
 r['undo2']=press(p,name,'Control+z')
 r['redo1']=press(p,name,'Control+Shift+z')
 r['redo2']=press(p,name,'Control+Shift+z')
 r['history']=r['undo1']==(a if cancel else h) and r['undo2']==a and r['redo1']==h and r['redo2']==target
 r['pass']=r['clean'] and r['history']
 p.wait_for_timeout(600)
 p.reload()
 p.wait_for_timeout(800)
 r['opened']=coords(p,name)
 r['saved']=r['opened']==target
'''+s[b:]
Path('branch.py').write_text(s.replace("'ready','picked','verified','stable'","'picked','quiet','clean','pass'"))

