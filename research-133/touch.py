from pathlib import Path
s=Path('mixed.py').read_text()
s=s[:s.index(' move(p,x,y')]+""" c=p.context.new_cdp_session(p)
 def point(i,X,Y):return dict(x=X,y=Y,id=i)
 def touch(k,*pts):c.send('Input.dispatchTouchEvent',dict(type='touch'+k,touchPoints=list(pts)))
 touch('Start',point(1,x,y))
 for i in range(1,7):touch('Move',point(1,x-i*6,y+i*3))
 b=r['held']=coordinates(p)
 fixed=point(1,x-36,y+18)
 second=point(2,x-33,y+19)
 touch('Start',fixed,second)
 r['otherStart']=coordinates(p)
 for i in range(1,7):
  second=point(2,x-33+i*11,y+19-i*5)
  touch('Move',fixed,second)
 r['otherMove']=coordinates(p)
 for i in range(1,6):touch('Move',point(1,x-36-i*5,y+18+i*2),second)
 d=r['next']=coordinates(p)
 touch(mode)
"""+s[s.index(" e=r['drop']"):]
s=s[:s.index(" r['valid']=")]+""" ids=[i for k,t,i,trusted,el in ev if k=='pointerdown' and t=='touch' and el=='CANVAS' and trusted]
 r['valid']=isolated(a,b) and len(set(ids))==2 and all(any(e[2]==i and e[0]==kind and e[3] for e in ev) for i in ids for kind in ('pointermove','pointerup' if mode=='End' else 'pointercancel'))
 r['ignored']=r['valid'] and b==r['otherStart']==r['otherMove']
 r['owner']=r['ignored'] and d!=b and isolated(a,d) and (d==e if mode=='End' else a==e)
 r['history']=r['owner'] and r['undo']==a and r['redo']==e
"""+s[s.index(' c.detach()'):]
exec(s.replace("f.stem+'.'+mode","f.stem+'.touch'+mode"))

